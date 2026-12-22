import assert from "node:assert/strict";
import fs from "node:fs";
import { checkImportQuality, inspectImport, mergeQualityIssues } from "@/lib/import/quality";
import { ParsedTestDraftSchema, type ImportIssue } from "@/lib/import/schemas";
import { repairImportedText, parseReadingQuestionGroups, splitReadingPassageAndTasks } from "@/lib/practice/reading-content";
import { toPublicQuestion } from "@/lib/practice/public-question";
import { gradeAnswers, isAnswerCorrect } from "@/lib/scoring";

const load = (slug: string) => ParsedTestDraftSchema.parse(JSON.parse(fs.readFileSync("data/tests/" + slug + ".json", "utf8")));
const test = load("test-54-listening");
const part = test.parts[1]!;
const q = part.questions[6]!;
const satellite = part.questions[7]!;
assert.equal(q.number, 17);
assert.deepEqual(checkImportQuality(test), []);
const score = (a: string, b: string) => gradeAnswers(
  part.questions.map(v => ({ ...v, sectionTitle: part.title, sectionOrder: part.order })),
  { 17: a, 18: b }).correct;
assert.equal(score("D", "A"), 2);
assert.equal(score("B", "D"), 1);
assert.equal(score("A", "A"), 1);
satellite.correctAnswer = "A";
assert(checkImportQuality(test).some(i => i.code === "BAD_PAIR"));
satellite.correctAnswer = "D";
q.content = { stem: "Which TWO changes?", options: q.content.options };
satellite.content = { ...q.content };
assert(checkImportQuality(test).some(i => i.code === "SPLIT_PAIR"));
const issues: ImportIssue[] = [];
assert(mergeQualityIssues(test, issues));
assert(mergeQualityIssues(test, issues));
assert.equal(issues.filter(i => i.code === "SPLIT_PAIR").length, 1);

const reading = load("test-38-reading");
const first = reading.parts[0]!;
const { tasks } = splitReadingPassageAndTasks(first.content!);
const groups = parseReadingQuestionGroups(tasks, first.questions.map(toPublicQuestion));
assert.match(groups[0]!.instructions.join(" "), /boxes 1-6/);
assert.doesNotMatch(groups[1]!.instructions.join(" "), /boxes 1-6/);
first.questions.splice(1, 1);
first.content += "\n===== PAGE page_12 =====";
first.questions[0]!.correctAnswer = "";
const codes = checkImportQuality(reading).map(i => i.code);
for (const code of ["NUMBER_GAP", "NO_KEY", "RAW_IMPORT"]) assert(codes.includes(code));
const prompt = toPublicQuestion({ number: 1, type: "SPEAKING_PROMPT", correctAnswer: "private",
  content: { stem: "Where?", speakingPart: 1, topic: "Home" } });
assert.equal(prompt.content.topic, "Home");
assert.equal(prompt.content.speakingPart, 1);
assert(!("correctAnswer" in prompt));
assert.equal(repairImportedText("Aardvark\nreading part\nP A R T"), "Aardvark\nreading part\nPART");
// Cambridge 12, printed pp. 80–82 and keys for Tests 7 and 8.
const glass = load("test-30-reading").parts[0]!;
const glassText = splitReadingPassageAndTasks(glass.content!).passage;
assert.match(glassText, /melting sand .*tips for spears/);
assert.match(glassText, /attempted to counter the effect of clouding/);
assert.match(glassText, /glass became part of the scientific sector/);
assert.match(glassText, /glass bottles and jars are becoming ever more popular/);
for (const gap of glass.questions.slice(0, 8)) {
  assert.match(glassText, new RegExp("\\b" + gap.correctAnswer + "\\b", "i"), "Missing evidence for Q" + gap.number);
}
const mosquito = load("test-29-reading").parts[1]!.questions.find(item => item.number === 22)!;
for (const value of ["mosquitos", "mosquitoes", "mosquito"]) {
  assert.equal(isAnswerCorrect(value, mosquito.correctAnswer, mosquito.acceptableAnswers), value !== "mosquito");
}
assert(isAnswerCorrect("internalization", "Internalisation"));
const missingWord = load("test-30-reading");
missingWord.parts[0]!.content = glass.content!.replace("tips for spears", "tools and weapons");
assert(inspectImport(missingWord).some(i => i.code === "CHECK_PASSAGE_WORD" && i.questionNumber === 2));
missingWord.parts[0]!.questions[1]!.acceptableAnswers = ["weapons"];
assert(!inspectImport(missingWord).some(i => i.code === "CHECK_PASSAGE_WORD" && i.questionNumber === 2));
const choice = load("test-54-listening");
const single = choice.parts.flatMap(p => p.questions).find(q => q.type === "MULTIPLE_CHOICE" && q.content.options?.length)!;
single.content.options![1]!.text = "keeping to the";
assert(checkImportQuality(choice).some(i => i.code === "CUT_OPTION" && i.questionNumber === single.number));
single.content.options![1]!.text = "keeping to the word limit";
assert(!checkImportQuality(choice).some(i => i.code === "CUT_OPTION"));
const companies = load("test-44-reading");
assert.match(companies.parts[1]!.content!, /and the list of researchers below/);
const lastCompany = companies.parts[2]!.questions.find(q => q.number === 37)!;
assert.match(lastCompany.content.stem!, /core products\.$/);
assert.match(companies.parts[2]!.questions.at(-1)!.content.stem!, /you should$/);
for (const tail of [" A B C", " A B C D employ", " List of C, Coac"]) {
  const broken = structuredClone(companies);
  broken.parts[2]!.questions.find(q => q.number === 37)!.content.stem += tail;
  assert(checkImportQuality(broken).some(i => i.code === "BANK_IN_STEM" && i.questionNumber === 37));
}
const babies = load("test-45-reading");
assert.match(babies.parts[1]!.questions[3]!.content.stem!, /themselves$/);
assert.match(babies.parts[2]!.content!, /C Yama Dixit\nD David Hodell/);
const bentham = load("test-46-reading");
const review = bentham.parts[2]!;
assert.match(review.questions[2]!.content.stem!, /price of goods/);
assert.match(review.content!, /between work and psychology/);
assert.deepEqual([...review.content!.matchAll(/\b(3[0-4]) \.{5,}/g)].map(m => m[1]), ["30","31","32","33","34"]);
assert.match(review.content!, /population\.$/);
for (const bad of ["assesS _h pine", "example dft)sych resear"]) {
  review.questions[2]!.content.options![0]!.text = bad;
  assert(checkImportQuality(bentham).some(i => i.code === "OCR_OPTION" && i.questionNumber === 29));
}
console.log("Import quality checks passed.");
