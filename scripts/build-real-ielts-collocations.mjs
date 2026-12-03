/**
 * Build src/lib/learn/data/real-ielts-collocations.json from the hand-transcribed
 * source files in data/real-ielts-collocations/batch-*.txt ("The Real IELTS – 703 collocations").
 *
 * Source line formats:
 *   ## NN|Topic title|Tiêu đề tiếng Việt
 *   N|Collocation|Nghĩa tiếng Việt|/ipa/|Example sentence.
 *
 * Usage: node scripts/build-real-ielts-collocations.mjs
 */
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcDir = path.join(root, "data", "real-ielts-collocations");
const outFile = path.join(root, "src", "lib", "learn", "data", "real-ielts-collocations.json");

const EXPECTED_TOPICS = 45;
const EXPECTED_WORDS = 703;
const ORDER_BASE = 600;

function slugify(text) {
  return text
    .toLowerCase()
    .replace(/&/g, " ")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

const files = readdirSync(srcDir)
  .filter((f) => /^batch-\d+\.txt$/.test(f))
  .sort();

const topics = [];
let current = null;
let expectedNo = 1;
const errors = [];

for (const file of files) {
  const lines = readFileSync(path.join(srcDir, file), "utf8").split(/\r?\n/);
  lines.forEach((raw, idx) => {
    const line = raw.trim();
    if (!line) return;
    const where = `${file}:${idx + 1}`;

    if (line.startsWith("## ")) {
      const [num, titleEn, titleVi] = line.slice(3).split("|").map((s) => s.trim());
      if (!num || !titleEn || !titleVi) {
        errors.push(`${where}: bad topic header`);
        return;
      }
      const n = Number(num);
      if (n !== topics.length + 1) errors.push(`${where}: topic number ${n}, expected ${topics.length + 1}`);
      current = {
        slug: `collocations-${String(n).padStart(2, "0")}-${slugify(titleEn)}`,
        order: ORDER_BASE + n,
        title: { vi: titleEn, en: titleEn },
        summary: { vi: titleVi, en: `IELTS collocations · Topic ${String(n).padStart(2, "0")}` },
        words: [],
      };
      topics.push(current);
      return;
    }

    const parts = line.split("|").map((s) => s.trim());
    if (parts.length !== 5 || parts.some((p) => !p)) {
      errors.push(`${where}: expected 5 non-empty fields, got ${parts.length}`);
      return;
    }
    const [no, word, meaningVi, ipa, exampleEn] = parts;
    if (!current) {
      errors.push(`${where}: word before any topic header`);
      return;
    }
    if (Number(no) !== expectedNo) errors.push(`${where}: item number ${no}, expected ${expectedNo}`);
    expectedNo += 1;
    if (!/^\/.+\/$/.test(ipa)) errors.push(`${where}: IPA must be wrapped in slashes`);
    current.words.push({ word, ipa, meaningVi, exampleEn });
  });
}

const totalWords = topics.reduce((sum, t) => sum + t.words.length, 0);
if (topics.length !== EXPECTED_TOPICS) errors.push(`expected ${EXPECTED_TOPICS} topics, got ${topics.length}`);
if (totalWords !== EXPECTED_WORDS) errors.push(`expected ${EXPECTED_WORDS} words, got ${totalWords}`);
const slugs = new Set(topics.map((t) => t.slug));
if (slugs.size !== topics.length) errors.push("duplicate topic slugs");

if (errors.length > 0) {
  console.error(errors.join("\n"));
  process.exit(1);
}

writeFileSync(
  outFile,
  `${JSON.stringify({ source: "The Real IELTS — 703 Collocations", topics }, null, 2)}\n`,
  "utf8",
);
console.log(`Wrote ${topics.length} topics / ${totalWords} collocations → ${path.relative(root, outFile)}`);
