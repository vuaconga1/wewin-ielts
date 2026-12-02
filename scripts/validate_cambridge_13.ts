import { readFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import path from "node:path";
import {
  ParsedTestDraftSchema,
  QuestionContentSchema,
} from "../src/lib/import/schemas";
import {
  splitReadingPassageAndTasks,
  parseReadingQuestionGroups,
} from "../src/lib/practice/reading-content";

const slugs = [
  "test-43-listening",
  "test-43-reading",
  "test-44-listening",
  "test-44-reading",
  "test-45-listening",
  "test-45-reading",
  "test-46-listening",
  "test-46-reading",
];

async function main() {
  console.log("=== Validating Cambridge 13 Tests (43..46) ===\n");
  let totalErrors = 0;

  for (const slug of slugs) {
    const filePath = path.join("data", "tests", `${slug}.json`);
    console.log(`Checking ${filePath}...`);

    if (!existsSync(filePath)) {
      console.error(`  [ERROR] File not found: ${filePath}`);
      totalErrors++;
      continue;
    }

    const raw = JSON.parse(await readFile(filePath, "utf8"));
    const parseResult = ParsedTestDraftSchema.safeParse(raw);
    if (!parseResult.success) {
      console.error(`  [ERROR] ParsedTestDraftSchema failed:`);
      for (const issue of parseResult.error.issues) {
        console.error(`    - Path ${issue.path.join(".")}: ${issue.message}`);
      }
      totalErrors += parseResult.error.issues.length;
      continue;
    }

    const draft = parseResult.data;
    const expectedParts = draft.skill === "LISTENING" ? 4 : 3;
    if (draft.parts.length !== expectedParts) {
      console.error(`  [ERROR] Expected ${expectedParts} parts for ${draft.skill}, got ${draft.parts.length}`);
      totalErrors++;
    }

    const allQuestions = draft.parts.flatMap((p) => p.questions);
    if (allQuestions.length !== 40) {
      console.error(`  [ERROR] Expected 40 questions, got ${allQuestions.length}`);
      totalErrors++;
    }

    const numbers = allQuestions.map((q) => q.number);
    const expectedNumbers = Array.from({ length: 40 }, (_, i) => i + 1);
    if (JSON.stringify(numbers) !== JSON.stringify(expectedNumbers)) {
      console.error(`  [ERROR] Question numbers mismatch: ${numbers.join(",")}`);
      totalErrors++;
    }

    const orders = allQuestions.map((q) => q.order);
    const expectedOrders = Array.from({ length: 40 }, (_, i) => i);
    if (JSON.stringify(orders) !== JSON.stringify(expectedOrders)) {
      console.error(`  [ERROR] Question orders mismatch: ${orders.join(",")}`);
      totalErrors++;
    }

    for (const q of allQuestions) {
      const qcResult = QuestionContentSchema.safeParse(q.content);
      if (!qcResult.success) {
        console.error(`  [ERROR] Q${q.number}: QuestionContentSchema invalid: ${qcResult.error.message}`);
        totalErrors++;
      }
      if (!q.correctAnswer || String(q.correctAnswer).trim() === "") {
        console.error(`  [ERROR] Q${q.number}: Missing correctAnswer!`);
        totalErrors++;
      }
      const content = q.content as { options?: Array<{ label: string; text: string }> };
      if (["MULTIPLE_CHOICE", "TRUE_FALSE_NG", "MATCHING"].includes(q.type)) {
        if (!content.options || content.options.length === 0) {
          console.error(`  [ERROR] Q${q.number} (${q.type}): Missing options!`);
          totalErrors++;
        } else {
          const labels = content.options.map((o) => o.label);
          const ans = String(q.correctAnswer).trim();
          if (!labels.includes(ans)) {
            console.error(`  [ERROR] Q${q.number} (${q.type}): Answer '${ans}' not in [${labels.join(", ")}]`);
            totalErrors++;
          }
        }
      }
    }

    for (const part of draft.parts) {
      if (part.meta && typeof part.meta.audioUrl === "string") {
        const localAudio = path.join("public", part.meta.audioUrl.replace(/^\//, ""));
        if (!existsSync(localAudio)) {
          console.error(`  [ERROR] Audio file missing: ${localAudio}`);
          totalErrors++;
        }
      }
      if (part.meta && typeof part.meta.imageUrl === "string") {
        const localImg = path.join("public", part.meta.imageUrl.replace(/^\//, ""));
        if (!existsSync(localImg)) {
          console.error(`  [ERROR] Image file missing: ${localImg}`);
          totalErrors++;
        }
      }
      if (part.content) {
        for (const m of part.content.matchAll(/!\[.*?\]\((.*?)\)/g)) {
          const localImg = path.join("public", m[1].replace(/^\//, ""));
          if (!existsSync(localImg)) {
            console.error(`  [ERROR] Markdown image missing: ${localImg}`);
            totalErrors++;
          }
        }
      }
    }

    // Check Reading UI parser split
    if (draft.skill === "READING") {
      for (const part of draft.parts) {
        const { passage, tasks } = splitReadingPassageAndTasks(part.content ?? "");
        const groups = parseReadingQuestionGroups(tasks, part.questions as never);
        if (passage.length < 1500 || groups.length === 0) {
          console.error(
            `  [ERROR] ${part.title}: Suspicious UI split (passage=${passage.length}c, groups=${groups.length})`
          );
          totalErrors++;
        }
      }
    }

    console.log(`  ✓ ${slug}: OK (40 questions, answers valid, media valid)`);
  }

  console.log(`\nValidation finished with ${totalErrors} errors.`);
  if (totalErrors > 0) process.exit(1);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
