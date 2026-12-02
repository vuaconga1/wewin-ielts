// Build src/lib/learn/data/ielts-band-vocab-topics.json from the YourHomework export.
// Input:  data/yourhomework_vocab_raw.json (run scripts/fetch-yourhomework-vocab.mjs first)
// Output: three "essentials" topic sets (topics tab) + 22 Band 7.0-8.0 sets (band tab).
import { readFileSync, writeFileSync } from "node:fs";
import { IPA_FIX, POS } from "./yourhomework-vocab-extras.mjs";

const raw = JSON.parse(readFileSync("data/yourhomework_vocab_raw.json", "utf8"));
const OUT = "src/lib/learn/data/ielts-band-vocab-topics.json";

/** Sets 1-3 are the by-topic sets; they join the existing "topics" tab. */
const ESSENTIALS = {
  1: { slug: "essentials-01-technology", en: "Technology – Essentials", vi: "Công nghệ" },
  2: { slug: "essentials-02-environment", en: "Environment – Essentials", vi: "Môi trường" },
  3: { slug: "essentials-03-science", en: "Science – Essentials", vi: "Khoa học" },
};

/** Sets that are not plain word lists get a descriptive theme in the card summary. */
const SET_THEME_VI = {
  9: "Từ nối và cụm liên kết",
  10: "Cụm diễn đạt học thuật",
  12: "Tính từ miêu tả",
  13: "Tính cách và phẩm chất",
  14: "Từ học thuật thông dụng",
  15: "Từ học thuật thông dụng",
};

function isIpa(s) {
  return typeof s === "string" && s.startsWith("/");
}

/** The source swaps `meaning` and `phonetic` in some sets; detect by the leading slash. */
function readItem(it) {
  const ipa = isIpa(it.meaning) ? it.meaning : isIpa(it.phonetic) ? it.phonetic : "";
  const vi = !isIpa(it.meaning) && it.meaning ? it.meaning : !isIpa(it.phonetic) ? it.phonetic ?? "" : "";
  return { ipa, vi: String(vi).trim() };
}

/** "Alleviate" -> "alleviate"; keeps acronyms and mixed-case terms untouched. */
function normalizeWord(w) {
  const word = w.trim().replace(/\s+/g, " ");
  return /^[A-Z][a-z'’\- ]*$/.test(word) ? word[0].toLowerCase() + word.slice(1) : word;
}

const POS_SHORT = {
  noun: "n",
  verb: "v",
  adjective: "adj",
  adverb: "adv",
  preposition: "prep",
};

/** "verb / noun" -> "v, n"; any phrase kind -> "phrase". */
function shortPos(label) {
  if (!label) return undefined;
  if (label.includes("phrase")) return "phrase";
  const parts = label
    .split("/")
    .map((p) => POS_SHORT[p.trim()])
    .filter(Boolean);
  return parts.length ? parts.join(", ") : undefined;
}

function buildWords(set) {
  const seen = new Set();
  const words = [];
  for (const it of set.data.items) {
    const word = normalizeWord(it.word);
    const key = word.toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    const { ipa, vi } = readItem(it);
    const finalIpa = ipa || IPA_FIX[key];
    if (!finalIpa) throw new Error(`Missing IPA: ${word} (set ${set.n})`);
    if (!vi) throw new Error(`Missing meaning: ${word} (set ${set.n})`);
    const pos = shortPos(POS[key]);
    if (!pos) throw new Error(`Missing POS: ${word} (set ${set.n})`);
    words.push({ word, pos, ipa: finalIpa, meaningVi: vi });
  }
  return words;
}

function sampleWords(words, n = 3) {
  return words
    .slice(0, n)
    .map((w) => w.word)
    .join(", ");
}

const essentials = [];
const bands = [];
let bandOrder = 0;

for (const set of raw) {
  const words = buildWords(set);
  if (ESSENTIALS[set.n]) {
    const meta = ESSENTIALS[set.n];
    essentials.push({
      slug: meta.slug,
      order: 133 + set.n,
      title: { vi: meta.en, en: meta.en },
      summary: { vi: `${meta.vi} · từ vựng cốt lõi`, en: `${meta.en.split(" – ")[0]} · core words` },
      sourceId: set.id,
      words,
    });
    continue;
  }

  bandOrder += 1;
  const is70 = set.n <= 15;
  const bandLabel = is70 ? "7.0" : "8.0";
  const num = is70 ? set.n - 3 : set.n - 15;
  const label = is70
    ? `IELTS Band 7.0 – Vocab ${String(num).padStart(2, "0")}`
    : `IELTS Band 8.0 – Set ${String(num).padStart(2, "0")}`;
  const theme = SET_THEME_VI[set.n];
  const samples = sampleWords(words);
  bands.push({
    slug: `band-${is70 ? "70" : "80"}-${String(num).padStart(2, "0")}`,
    order: 200 + bandOrder,
    title: { vi: label, en: label },
    summary: {
      vi: theme ? `${theme}: ${samples}…` : `Từ vựng Band ${bandLabel}: ${samples}…`,
      en: theme ? `${theme}: ${samples}…` : `Band ${bandLabel} vocabulary: ${samples}…`,
    },
    sourceId: set.id,
    words,
  });
}

writeFileSync(
  OUT,
  JSON.stringify(
    {
      source: "YourHomework — IELTS VOCABULARY BAND 7.0 +",
      sourceUrl: "https://yourhomework.net/series/873064133",
      essentials,
      bands,
    },
    null,
    1,
  ) + "\n",
  "utf8",
);

const total = [...essentials, ...bands].reduce((a, s) => a + s.words.length, 0);
console.log(`essentials=${essentials.length} bands=${bands.length} words=${total} -> ${OUT}`);
