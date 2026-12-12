/**
 * Fix Listening map/plan tasks that only embed the figure as markdown in
 * part.content (`![...](/uploads/...)`). The practice UI reads meta.imageUrl /
 * question.content.imageUrl only — so those maps never render.
 *
 * Converts the map-range questions to MAP_LABELING and wires imageUrl (test-16 pattern).
 *
 * Usage: npx tsx scripts/fix-listening-map-markdown-images.ts
 */
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import path from "node:path";

const ROOT = path.resolve("data/tests");

type Question = {
  number: number;
  type: string;
  mediaUrl?: string;
  content: Record<string, unknown>;
  correctAnswer?: string;
};

type Part = {
  title?: string;
  order: number;
  content: string;
  meta?: Record<string, unknown>;
  questions: Question[];
};

type Draft = { parts: Part[] };

const TARGETS: Array<{
  file: string;
  start: number;
  end: number;
  image: string;
  titleLine?: string;
  variant?: "MAP_LABELING" | "PLAN_LABELING" | "DIAGRAM_LABELING";
}> = [
  {
    file: "test-19-listening.json",
    start: 16,
    end: 20,
    image: "/uploads/images/test-19-map.png",
    titleLine: "Farley House",
  },
  {
    file: "test-25-listening.json",
    start: 17,
    end: 20,
    image: "/uploads/images/test-25-map.png",
    titleLine: "Bidcaster Archaeological Dig",
  },
  {
    file: "test-32-listening.json",
    start: 15,
    end: 20,
    image: "/uploads/images/test-32-map.png",
    titleLine: "Housing development map",
  },
  {
    file: "test-35-listening.json",
    start: 15,
    end: 20,
    image: "/uploads/images/test-35-map.png",
    titleLine: "Plan of Stevenson's site",
    variant: "PLAN_LABELING",
  },
  {
    file: "test-38-listening.json",
    start: 15,
    end: 20,
    image: "/uploads/images/test-38-map.png",
    titleLine: "Recreation ground after proposed changes",
  },
];

function writeJson(file: string, data: unknown) {
  writeFileSync(file, `${JSON.stringify(data, null, 2)}\n`, "utf8");
}

function stripMarkdownImages(content: string): string {
  return content
    .replace(/!\[[^\]]*\]\([^)]+\)\s*/g, "")
    .replace(/\n{3,}/g, "\n\n")
    .trimEnd();
}

function stripMapLabelLines(
  content: string,
  start: number,
  end: number,
): string {
  const lines = content.split("\n");
  const next = lines.filter((raw) => {
    const line = raw.trim();
    const m = line.match(/^(\d{1,2})[.)]?\s+(.+)$/);
    if (!m) return true;
    const n = Number(m[1]);
    return n < start || n > end;
  });
  return next.join("\n").replace(/\n{3,}/g, "\n\n").trimEnd();
}

function ensureTitleLine(
  content: string,
  titleLine: string | undefined,
  start: number,
  end: number,
  lettersHint?: string,
): string {
  if (!titleLine) return content;
  if (content.includes(titleLine)) return content;

  const writeRe =
    /Label the (?:map|plan|diagram) below\.\nWrite the correct letter[^\n]*\n/i;
  if (writeRe.test(content)) {
    return content.replace(writeRe, (m) => `${m}\n${titleLine}\n`);
  }

  // Rebuild a canonical header when the Write-line is missing or reordered.
  const headerRe = new RegExp(
    `Questions\\s+${start}\\s*[–-]\\s*${end}\\nLabel the (map|plan|diagram) below\\.?\\n(?:Write the correct letter[^\\n]*\\n)?`,
    "i",
  );
  const letters = lettersHint ?? "A–I";
  return content.replace(headerRe, (_m, kind: string) =>
    [
      `Questions ${start}–${end}`,
      `Label the ${String(kind).toLowerCase()} below.`,
      `Write the correct letter, ${letters}, next to Questions ${start}–${end}.`,
      "",
      titleLine,
      "",
    ].join("\n"),
  );
}

function fixPart(
  part: Part,
  start: number,
  end: number,
  image: string,
  titleLine: string | undefined,
  variant: "MAP_LABELING" | "PLAN_LABELING" | "DIAGRAM_LABELING",
) {
  if (!existsSync(path.join("public", image.replace(/^\//, "")))) {
    throw new Error(`Missing image file: public${image}`);
  }

  let content = stripMarkdownImages(part.content);
  content = stripMapLabelLines(content, start, end);
  content = ensureTitleLine(content, titleLine, start, end);
  part.content = content;

  part.meta = {
    ...(part.meta ?? {}),
    imageUrl: image,
    mediaUrl: image,
  };

  for (const q of part.questions) {
    if (q.number < start || q.number > end) continue;
    const stem = String(q.content.stem ?? "")
      .replace(/\s*(?:_{2,}|\.{2,}|…+)\s*$/u, "")
      .trim();
    const options = Array.isArray(q.content.options) ? q.content.options : [];
    q.type = "MAP_LABELING";
    q.mediaUrl = image;
    q.content = {
      stem: stem ? `${stem} _____` : stem,
      options,
      imageUrl: image,
      blank: true,
      variant,
    };
  }
}

function findMapPart(draft: Draft, start: number, end: number): Part {
  const hit = draft.parts.find((p) =>
    p.questions.some((q) => q.number >= start && q.number <= end),
  );
  if (!hit) throw new Error(`No part covering Q${start}–${end}`);
  return hit;
}

let fixed = 0;
for (const target of TARGETS) {
  const file = path.join(ROOT, target.file);
  const draft = JSON.parse(readFileSync(file, "utf8")) as Draft;
  const part = findMapPart(draft, target.start, target.end);
  fixPart(
    part,
    target.start,
    target.end,
    target.image,
    target.titleLine,
    target.variant ?? "MAP_LABELING",
  );
  writeJson(file, draft);
  fixed += 1;
  console.log(
    `fixed ${target.file} ${part.title ?? part.order} Q${target.start}–${target.end} → ${target.image}`,
  );
}

console.log(`done: ${fixed} files`);
