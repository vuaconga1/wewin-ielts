/**
 * Comprehensive validation script for Cambridge IELTS 14 & 15 (test-47 .. test-54):
 * 1. Zod schema validation (ParsedTestDraftSchema)
 * 2. Map label layout normalization invariance check
 * 3. Server-rendered HTML Left-Right contract check via React.createElement
 *    (avoids scripts/tsconfig.render.json React-in-JSX issue without touching repo harness)
 * 4. Reading passage split + question group check
 * 5. Scoring sanity check for special answer variants (parentheses, slashes, choose_two, etc.)
 * 6. Local media file existence check under public/
 *
 * Run:
 *   npx tsx scripts/validate_c14_c15.ts
 */

import fs from "node:fs";
import path from "node:path";
import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { I18nProvider } from "../src/i18n/provider";
import vi from "../src/i18n/messages/vi.json";
import {
  listeningFigureAnswerLabel,
  ReadingOrNotesSplit,
  type Part,
} from "../src/components/practice/question-workspace";
import { toPublicQuestion } from "../src/lib/practice/public-question";
import { ParsedTestDraftSchema } from "../src/lib/import/schemas";
import { normalizeTestMapLabelLayouts } from "../src/lib/questions/map-label-layout";
import { gradeAnswers, isAnswerCorrect } from "../src/lib/scoring";
import {
  readingPassageTitle,
  splitReadingPassageAndTasks,
  parseReadingQuestionGroups,
} from "../src/lib/practice/reading-content";

const CHOICE_TYPES = new Set(["TRUE_FALSE_NG", "MULTIPLE_CHOICE", "MATCHING"]);
const isLetterKey = (key: unknown) => typeof key === "string" && /^[A-Z]$/.test(key.trim());
const isWordKey = (key: unknown) =>
  typeof key === "string" && /[a-z]{2,}/i.test(key) && !/^(true|false|not given|yes|no)$/i.test(key.trim());

type RawQuestion = {
  number: number;
  order: number;
  type: string;
  content?: unknown;
  mediaUrl?: string | null;
  correctAnswer?: unknown;
  acceptableAnswers?: unknown;
};

type RawPart = {
  title: string;
  order: number;
  content?: string | null;
  meta?: unknown;
  questions: RawQuestion[];
};

function toSessionPart(raw: RawPart): Part {
  return {
    title: raw.title,
    order: raw.order,
    content: raw.content ?? undefined,
    meta: (raw.meta ?? undefined) as Part["meta"],
    questions: raw.questions.map((q) => toPublicQuestion(q)),
  };
}

function renderWorkspace(part: Part, skill: "LISTENING" | "READING"): string {
  return renderToStaticMarkup(
    React.createElement(
      I18nProvider,
      { locale: "vi", messages: vi },
      React.createElement(ReadingOrNotesSplit, {
        part,
        isReading: skill === "READING",
        skill,
        answers: {},
        currentNumber: null,
        questionRefs: { current: new Map() },
        onFocusQuestion: () => undefined,
        onChange: () => undefined,
        onPatchAnswers: () => undefined,
      }),
    ),
  );
}

function promptPaneText(html: string): string {
  const marker = html.indexOf('data-pane="answers"');
  return html
    .slice(0, marker < 0 ? html.length : html.lastIndexOf("<", marker))
    .replace(/<(br|\/p|\/div|\/li|\/h\d|\/tr|\/td|\/th)\b[^>]*>/g, "\n")
    .replace(/<[^>]+>/g, "")
    .replace(/&amp;/g, "&")
    .replace(/&#x27;/g, "'")
    .replace(/&quot;/g, '"');
}

function checkPartContract(
  part: Part,
  skill: "LISTENING" | "READING",
  keys: Map<number, unknown>,
): string[] {
  const problems: string[] = [];
  const html = renderWorkspace(part, skill);
  const marker = html.indexOf('data-pane="answers"');
  if (marker < 0) return ["no ANSWERS pane"];

  const prompt = html.slice(0, html.lastIndexOf("<", marker));
  const answers = html.slice(marker);

  const promptControls = [...prompt.matchAll(/<(input|select|textarea)\b[^>]*>/g)];
  if (promptControls.length > 0) {
    const numbers = promptControls.map((m) => /data-q="(\d+)"/.exec(m[0])?.[1] ?? "?");
    problems.push(`prompt pane has ${promptControls.length} control(s): ${[...new Set(numbers)].join(",")}`);
  }

  const controls = new Map<number, string[]>();
  for (const m of answers.matchAll(/<(input|select|textarea)\b[^>]*>/g)) {
    const n = Number(/data-q="(\d+)"/.exec(m[0])?.[1]);
    if (!Number.isFinite(n)) {
      problems.push(`ANSWERS control without data-q: ${m[0].slice(0, 80)}`);
      continue;
    }
    controls.set(n, [...(controls.get(n) ?? []), m[1]!]);
  }

  for (const q of part.questions) {
    const found = controls.get(q.number) ?? [];
    if (found.length !== 1) {
      problems.push(`Q${q.number}: ${found.length} ANSWERS control(s)`);
      continue;
    }
    const key = keys.get(q.number);
    if ((CHOICE_TYPES.has(q.type) || isLetterKey(key)) && found[0] !== "select") {
      problems.push(`Q${q.number} ${q.type}: answers with <${found[0]}>, expected a dropdown (key ${JSON.stringify(key)})`);
    }
    if (found[0] === "select" && !CHOICE_TYPES.has(q.type) && isWordKey(key)) {
      problems.push(`Q${q.number} ${q.type}: word key ${JSON.stringify(key)} but answers with a dropdown`);
    }
  }

  const promptLines = promptPaneText(html).split("\n");
  for (const q of part.questions) {
    if ((q.content.options?.length ?? 0) >= 2 || q.content.pairedFrom != null) continue;
    if (listeningFigureAnswerLabel(q, skill)) continue;
    const shown = new RegExp(`(?:^|\\D)${q.number}(?!\\d)`);
    if (!promptLines.some((line) => shown.test(line))) {
      problems.push(`Q${q.number} ${q.type}: question number never shown in the prompt pane`);
    }
  }

  const expected = new Set(part.questions.map((q) => q.number));
  for (const n of controls.keys()) {
    if (!expected.has(n)) problems.push(`ANSWERS has unknown question ${n}`);
  }
  if (prompt.includes("...............")) {
    problems.push("prompt pane still contains raw '...............' blank placeholder");
  }
  if (/\d+\s+[£$]\s*<span/.test(prompt)) {
    problems.push("currency symbol placed between gap number and inline gap");
  }
  const mapImg = part.questions.find((q) => q.content.variant === "MAP_LABELING")?.content.imageUrl;
  if (mapImg && !prompt.includes(mapImg)) {
    problems.push(`prompt pane missing MAP_LABELING image ${mapImg}`);
  }
  return problems;
}

function assertMediaExists(url: unknown, sourceLabel: string, errors: string[]) {
  if (typeof url !== "string" || !url.trim()) return;
  if (!url.startsWith("/uploads/")) {
    errors.push(`${sourceLabel}: unexpected media path ${url}`);
    return;
  }
  const diskPath = path.join(process.cwd(), "public", url.replace(/^\//, ""));
  if (!fs.existsSync(diskPath)) {
    errors.push(`${sourceLabel}: missing disk media ${diskPath}`);
  }
}

function runScoringSanityChecks() {
  const cases: Array<[string, string, string[] | undefined, boolean]> = [
    ["250 sterling", "250 (sterling)", undefined, true],
    ["250", "250 (sterling)", undefined, true],
    ["10th September", "10(th) September", undefined, true],
    ["10 September", "10(th) September", undefined, true],
    ["blonde", "blond(e)", undefined, true],
    ["blond", "blond(e)", undefined, true],
    ["ten", "10/ten", undefined, true],
    ["10", "10/ten", undefined, true],
    ["car-sharing", "car (-) sharing", ["car-sharing", "car sharing", "carsharing"], true],
    ["car sharing", "car (-) sharing", ["car-sharing", "car sharing", "carsharing"], true],
    ["branches", "(its / huarango / the) branches", ["branches", "its branches", "huarango branches", "the branches"], true],
    ["its branches", "(its / huarango / the) branches", ["branches", "its branches", "huarango branches", "the branches"], true],
    ["bark leaves", "leaves (and) bark", ["leaves and bark", "bark and leaves", "leaves, bark", "bark, leaves", "leaves bark", "bark leaves"], true],
    ["leaves and bark", "leaves (and) bark", ["leaves and bark", "bark and leaves"], true],
    ["4", "four / 4", undefined, true],
    ["four", "four / 4", undefined, true],
    ["NOT GIVEN", "N/G", undefined, true],
  ];
  for (const [given, correct, acceptable, expected] of cases) {
    const got = isAnswerCorrect(given, correct, acceptable);
    if (got !== expected) {
      throw new Error(`Scoring mismatch for given=${JSON.stringify(given)} vs correct=${JSON.stringify(correct)} acceptable=${JSON.stringify(acceptable)}: got ${got}, expected ${expected}`);
    }
  }

  // Test choose_two grading (C14/C15 style paired leads)
  const pairQs = [
    { number: 11, type: "MULTIPLE_CHOICE", correctAnswer: "A/D", content: { covers: [11, 12], selectCount: 2 }, sectionTitle: "Part 2", sectionOrder: 1 },
    { number: 12, type: "MULTIPLE_CHOICE", correctAnswer: "A/D", content: { pairedFrom: 11 }, sectionTitle: "Part 2", sectionOrder: 1 },
  ];
  const g1 = gradeAnswers(pairQs, { 11: "A", 12: "D" });
  if (g1.correct !== 2) {
    throw new Error(`Expected choose_two A,D to score 2, got ${g1.correct}`);
  }
  const g2 = gradeAnswers(pairQs, { 11: "D", 12: "A" });
  if (g2.correct !== 2) {
    throw new Error(`Expected reversed choose_two D,A to score 2, got ${g2.correct}`);
  }
}

async function main() {
  runScoringSanityChecks();
  console.log("Scoring sanity checks passed.");

  const testNumbers = [47, 48, 49, 50, 51, 52, 53, 54];
  const skills = ["listening", "reading", "writing", "speaking"] as const;
  const failures: string[] = [];
  let validatedFiles = 0;

  for (const n of testNumbers) {
    for (const skill of skills) {
      const slug = `test-${n}-${skill}`;
      const filePath = path.join(process.cwd(), "data", "tests", `${slug}.json`);
      if (!fs.existsSync(filePath)) {
        failures.push(`${slug}: missing file ${filePath}`);
        continue;
      }
      const raw = JSON.parse(fs.readFileSync(filePath, "utf8"));
      const parsed = ParsedTestDraftSchema.safeParse(raw);
      if (!parsed.success) {
        failures.push(`${slug}: Zod schema error: ${JSON.stringify(parsed.error.issues.slice(0, 5))}`);
        continue;
      }

      if (skill === "listening" || skill === "reading") {
        // Check normalization invariance (all map labels already normalized in JSON)
        const clone = JSON.parse(JSON.stringify(raw));
        const { changed } = normalizeTestMapLabelLayouts(clone);
        if (changed > 0) {
          failures.push(`${slug}: normalizeTestMapLabelLayouts reported ${changed} unnormalized changes`);
        }

        // Check media files
        if (Array.isArray(raw.audioFiles)) {
          for (const af of raw.audioFiles) assertMediaExists(af, `${slug}.audioFiles`, failures);
        }
        for (const p of raw.parts as RawPart[]) {
          const meta = (p.meta ?? {}) as Record<string, unknown>;
          assertMediaExists(meta.audioUrl, `${slug} P${p.order}.meta.audioUrl`, failures);
          assertMediaExists(meta.imageUrl, `${slug} P${p.order}.meta.imageUrl`, failures);
          for (const q of p.questions) {
            assertMediaExists(q.mediaUrl, `${slug} Q${q.number}.mediaUrl`, failures);
            const qc = (q.content ?? {}) as Record<string, unknown>;
            assertMediaExists(qc.imageUrl, `${slug} Q${q.number}.content.imageUrl`, failures);
          }

          const sessionPart = toSessionPart(p);

          // Check Reading passage split
          if (skill === "reading") {
            const { passage, tasks } = splitReadingPassageAndTasks(p.content ?? "");
            if (!passage || passage.trim().length < 200) {
              failures.push(`${slug} P${p.order}: Reading passage split produced too short passage (${passage.trim().length} chars)`);
            }
            const groups = parseReadingQuestionGroups(tasks || (p.content ?? ""), sessionPart.questions);
            if (groups.length === 0) {
              failures.push(`${slug} P${p.order}: parseReadingQuestionGroups found 0 groups`);
            }
            const title = readingPassageTitle(passage, groups);
            if (slug === "test-50-reading" && p.order === 2) {
              // C14 T4 Reading Passage 3 genuinely opens on body text without a heading.
              console.log(`  ${slug} P${p.order + 1} title: (none - body opening per book)`);
            } else if (!title) {
              failures.push(`${slug} P${p.order}: readingPassageTitle returned null`);
            } else if (/passage\s+\d+\s+below/i.test(title)) {
              failures.push(`${slug} P${p.order}: chrome leaked into readingPassageTitle: ${title}`);
            } else {
              console.log(`  ${slug} P${p.order + 1} title: ${title}`);
            }
          }

          // Check HTML Left-Right contract
          const keys = new Map<number, unknown>(p.questions.map((q) => [q.number, q.correctAnswer]));
          const contractProblems = checkPartContract(
            sessionPart,
            skill === "listening" ? "LISTENING" : "READING",
            keys,
          );
          for (const prob of contractProblems) {
            failures.push(`${slug} P${p.order}: ${prob}`);
          }
        }
      } else if (skill === "writing") {
        if ((raw.parts?.length ?? 0) !== 2) {
          failures.push(`${slug}: expected 2 Writing tasks, got ${raw.parts?.length}`);
        }
        for (const p of raw.parts as RawPart[]) {
          const meta = (p.meta ?? {}) as Record<string, unknown>;
          assertMediaExists(meta.imageUrl, `${slug} P${p.order}.meta.imageUrl`, failures);
          for (const q of p.questions) {
            const qc = (q.content ?? {}) as Record<string, unknown>;
            assertMediaExists(qc.imageUrl, `${slug} Q${q.number}.content.imageUrl`, failures);
            assertMediaExists(q.mediaUrl, `${slug} Q${q.number}.mediaUrl`, failures);
          }
        }
      } else if (skill === "speaking") {
        if ((raw.parts?.length ?? 0) !== 3) {
          failures.push(`${slug}: expected 3 Speaking parts, got ${raw.parts?.length}`);
        }
      }
      validatedFiles++;
    }
  }

  console.log(`Validated ${validatedFiles}/32 test files.`);
  if (failures.length > 0) {
    console.error(`FAILURES (${failures.length}):`);
    for (const f of failures) console.error(`  - ${f}`);
    process.exit(1);
  }
  console.log("ALL 32 CAMBRIDGE 14 & 15 TESTS PASSED ALL SCHEMA, CONTRACT, MEDIA, AND SCORING CHECKS!");

  if (process.argv.includes("--remote")) {
    await verifyRemoteDbAndR2();
  }
}

async function verifyRemoteDbAndR2() {
  const { prisma } = await import("../src/lib/prisma");
  const baseUrl = (process.env.R2_PUBLIC_BASE_URL || "").replace(/\/$/, "");
  if (!baseUrl) {
    throw new Error("R2_PUBLIC_BASE_URL is missing in .env");
  }

  const expectedSlugs: string[] = [];
  for (const n of [47, 48, 49, 50, 51, 52, 53, 54]) {
    for (const s of ["listening", "reading", "writing", "speaking"]) {
      expectedSlugs.push(`test-${n}-${s}`);
    }
  }

  const dbTests = await prisma.test.findMany({
    where: { slug: { in: expectedSlugs } },
    orderBy: { slug: "asc" },
    include: {
      media: true,
      sections: {
        orderBy: { order: "asc" },
        include: {
          questions: {
            select: { number: true, answerKey: { select: { id: true } } },
          },
        },
      },
    },
  });

  if (dbTests.length !== 32) {
    throw new Error(`Expected 32 tests in Neon DB, found ${dbTests.length}`);
  }

  const mediaUrlsToCheck = new Set<string>();
  for (const t of dbTests) {
    if (t.status !== "PUBLISHED") throw new Error(`${t.slug}: status=${t.status}, expected PUBLISHED`);
    if (t.examType !== "ACADEMIC") throw new Error(`${t.slug}: examType=${t.examType}, expected ACADEMIC`);
    const qTotal = t.sections.reduce((acc, s) => acc + s.questions.length, 0);
    const keyTotal = t.sections.reduce(
      (acc, s) => acc + s.questions.filter((q) => Boolean(q.answerKey)).length,
      0,
    );
    if (t.skill === "LISTENING") {
      if (t.sections.length !== 4 || qTotal !== 40 || keyTotal !== 40) {
        throw new Error(`${t.slug}: expected 4 sections/40Q/40keys, got ${t.sections.length}/${qTotal}/${keyTotal}`);
      }
      const audioMedia = t.media.filter((m) => m.type === "AUDIO");
      if (audioMedia.length !== 4) {
        throw new Error(`${t.slug}: expected 4 AUDIO MediaAsset rows, got ${audioMedia.length}`);
      }
      for (const m of audioMedia) mediaUrlsToCheck.add(m.path);
    } else if (t.skill === "READING") {
      if (t.sections.length !== 3 || qTotal !== 40 || keyTotal !== 40) {
        throw new Error(`${t.slug}: expected 3 sections/40Q/40keys, got ${t.sections.length}/${qTotal}/${keyTotal}`);
      }
    } else if (t.skill === "WRITING") {
      if (t.sections.length !== 2 || qTotal !== 2) {
        throw new Error(`${t.slug}: expected 2 sections/2Q, got ${t.sections.length}/${qTotal}`);
      }
    } else if (t.skill === "SPEAKING") {
      if (t.sections.length !== 3 || qTotal < 3) {
        throw new Error(`${t.slug}: expected 3 sections/>=3Q, got ${t.sections.length}/${qTotal}`);
      }
    }
  }

  for (const mapN of [48, 52, 54]) mediaUrlsToCheck.add(`/uploads/images/test-${mapN}-map.png`);
  for (let n = 47; n <= 54; n++) mediaUrlsToCheck.add(`/uploads/writing/test-${n}-writing-task1.png`);

  console.log(`Verifying ${mediaUrlsToCheck.size} R2 media URLs via HTTP HEAD (${baseUrl})...`);
  for (const relPath of [...mediaUrlsToCheck].sort()) {
    const url = `${baseUrl}${relPath}`;
    const res = await fetch(url, { method: "HEAD" });
    if (res.status !== 200 && res.status !== 206) {
      throw new Error(`R2 HEAD failed (${res.status}) for ${url}`);
    }
  }

  console.log(`REMOTE VERIFICATION PASSED: ${dbTests.length}/32 DB tests PUBLISHED + ${mediaUrlsToCheck.size}/${mediaUrlsToCheck.size} R2 media URLs HTTP 200.`);
  await prisma.$disconnect();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
