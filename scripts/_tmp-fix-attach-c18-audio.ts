/**
 * Attach Listening audio for Cambridge C18 (test-31..34) — MediaAsset rows + audioFiles.
 *
 * Local files + R2 already contain all 16 section files (byte-identical to
 * _LOCAL_cambridge_packs_DO_NOT_DEPLOY/.../Cambridge 18 pack); section
 * meta.audioUrl is already correct. This only backfills MediaAsset AUDIO
 * rows and the top-level audioFiles field so catalog hasAudio is correct.
 *
 * Usage:
 *   npx tsx scripts/_tmp-fix-attach-c18-audio.ts            # dry-run
 *   npx tsx scripts/_tmp-fix-attach-c18-audio.ts --persist  # write DB + JSON
 */
import { config } from "dotenv";
config({ path: ".env" });
config({ path: ".env.local" });
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const TEST_IDS = [31, 32, 33, 34] as const;
const ROOT = process.cwd();

function hasFlag(name: string): boolean {
  return process.argv.includes(`--${name}`);
}

function hostOf(url: string): string {
  try {
    return new URL(url).host;
  } catch {
    return "(invalid)";
  }
}

function audioPaths(testId: number): string[] {
  return [1, 2, 3, 4].map((s) => `/uploads/audio/test-${testId}-section-${s}.mp3`);
}

async function patchJson(slug: string, files: string[]): Promise<boolean> {
  const filePath = path.join(ROOT, "data", "tests", `${slug}.json`);
  const raw = await readFile(filePath, "utf8");
  const draft = JSON.parse(raw) as {
    audioFiles?: string[];
    parts?: Array<{ order?: number; meta?: Record<string, unknown> }>;
  };
  let changed = false;
  const prev = JSON.stringify(draft.audioFiles ?? null);
  draft.audioFiles = files;
  if (prev !== JSON.stringify(files)) changed = true;

  if (Array.isArray(draft.parts)) {
    draft.parts = draft.parts.map((part, index) => {
      const order =
        typeof part.order === "number" && Number.isFinite(part.order)
          ? part.order
          : index;
      const url = files[order] ?? files[index];
      if (!url) return part;
      const meta = { ...(part.meta ?? {}) };
      if (meta.audioUrl !== url) {
        meta.audioUrl = url;
        changed = true;
      }
      delete meta.audio;
      return { ...part, meta };
    });
  }

  if (changed) {
    await writeFile(filePath, `${JSON.stringify(draft, null, 2)}\n`, "utf8");
  }
  return changed;
}

async function main() {
  const persist = hasFlag("persist");
  const dbUrl = process.env.DATABASE_URL?.trim() ?? "";
  console.log(`mode: ${persist ? "persist" : "dry-run"}`);
  console.log(`DB host: ${hostOf(dbUrl)}`);

  const { prisma } = await import("../src/lib/prisma");

  for (const id of TEST_IDS) {
    const slug = `test-${id}-listening`;
    const files = audioPaths(id);
    const test = await prisma.test.findUnique({
      where: { slug },
      select: {
        id: true,
        status: true,
        media: { where: { type: "AUDIO" }, select: { path: true } },
        sections: { orderBy: { order: "asc" }, select: { id: true, order: true, meta: true } },
      },
    });
    console.log(`\n${slug} status=${test?.status} existing AUDIO media=${test?.media.length ?? 0}`);
    console.log(`  audio: ${files.join(", ")}`);
    if (!test) throw new Error(`Missing test ${slug}`);
    if (!persist) continue;

    const jsonChanged = await patchJson(slug, files);
    console.log(`  json: ${jsonChanged ? "updated" : "unchanged"}`);

    await prisma.$transaction(async (tx) => {
      await tx.mediaAsset.deleteMany({
        where: { testId: test.id, type: "AUDIO" },
      });
      await tx.mediaAsset.createMany({
        data: files.map((filePath) => ({
          testId: test.id,
          type: "AUDIO" as const,
          path: filePath,
          label: filePath.split("/").pop() ?? filePath,
        })),
      });

      for (const section of test.sections) {
        const url = files[section.order] ?? files[0];
        if (!url) continue;
        const prev =
          section.meta && typeof section.meta === "object" && !Array.isArray(section.meta)
            ? (section.meta as Record<string, unknown>)
            : {};
        const meta = { ...prev, audioUrl: url };
        delete meta.audio;
        await tx.testSection.update({
          where: { id: section.id },
          data: { meta },
        });
      }
    });
    console.log("  db: media + section meta attached");
  }

  if (!persist) {
    console.log("\nDry-run only. Re-run with --persist to write DB + JSON.");
  }
  await prisma.$disconnect();
}

main().catch(async (e) => {
  console.error(e);
  try {
    const { prisma } = await import("../src/lib/prisma");
    await prisma.$disconnect();
  } catch {
    /* ignore */
  }
  process.exit(1);
});
