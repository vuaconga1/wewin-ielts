import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { overallBand, roundIeltsBand } from "../src/lib/ai/band";
import { normalizeGeneralWritingTask } from "../src/lib/import/normalize-writing-speaking";
import { splitWritingPrompt } from "../src/lib/practice/writing-prompt";
import {
  decorateReadingPassage,
  splitReadingPassageAndTasks,
} from "../src/lib/practice/reading-content";

function part(test: number, passage: number) {
  return JSON.parse(readFileSync("data/tests/test-" + test + "-reading.json", "utf8"))
    .parts[passage - 1];
}

function passageText(test: number, passage: number) {
  return decorateReadingPassage(splitReadingPassageAndTasks(part(test, passage).content).passage);
}

for (const text of [
  passageText(5, 2),
  passageText(7, 1),
  decorateReadingPassage("I  There is cause for optimism.\n\nJ  Action at a national level often means investing in public education."),
]) {
  assert.match(text, /\[\[plabel\]\]J\.?\[\[\/plabel\]\]/);
}
assert.match(passageText(5, 3), /^i\) The closed nose yawn/m);
const chart = part(6, 3);
assert.ok(!chart.meta?.imageUrl);
for (const q of chart.questions.slice(-4)) {
  assert.ok(!q.content.imageUrl && !q.mediaUrl);
}
assert.match(part(8, 1).content, /i[-–]x, in boxes 1[-–]8/);
assert.doesNotMatch(part(10, 1).content, /^\s*•\s*$/m);

const prompt = "You should spend about 40 minutes on this task.\r\n\r\nWrite about the following topic:\r\n\r\nDiscuss both views.\r\nWrite at least 250 words.";
for (const input of [prompt, normalizeGeneralWritingTask(prompt)]) {
  const blocks = splitWritingPrompt(input);
  assert.deepEqual(blocks.promptLines, ["Discuss both views."]);
  assert.equal(blocks.wordLine, "Write at least 250 words.");
  assert.ok(blocks.timeLine);
}
assert.deepEqual([6.2, 6.25, 6.74, 6.75, 6.8, 7.3].map(roundIeltsBand), [6, 6.5, 6.5, 7, 7, 7.5]);
const tasks = [{ number: 1, band: 7.5 }, { number: 2, band: 7 }];
assert.equal(overallBand("WRITING", tasks), 7);
assert.equal(overallBand("WRITING", tasks.reverse()), 7);
console.log("Teacher review checks passed.");
