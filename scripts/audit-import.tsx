/** Read-only. npm run audit:import -- [data/tests/example.json ... | --db] [--media] */
import "dotenv/config";
import fs from "node:fs";
import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { I18nProvider } from "@/i18n/provider";
import vi from "@/i18n/messages/vi.json";
import { ReadingOrNotesSplit } from "@/components/practice/question-workspace";
import { toPublicQuestion } from "@/lib/practice/public-question";
import { buildSpeakingExamQueue } from "@/lib/practice/speaking-exam";
import { inspectImport } from "@/lib/import/quality";
import { ParsedTestDraftSchema, type ParsedTestDraft } from "@/lib/import/schemas";
import { getR2PublicBaseUrl, mediaUrl } from "@/lib/media/url";
import { gradeAnswers, isAnswerCorrect } from "@/lib/scoring";

Object.assign(globalThis, { React });
const args = process.argv.slice(2);
const media = new Map<string, Set<string>>();
let errors = 0, sections = 0, controls = 0, pairs = 0;
function fail(where: string, message: string) {
  errors++;
  console.error(where, message);
}

function audit(draft: ParsedTestDraft) {
  const { slug, skill } = draft;
  for (const issue of inspectImport(draft)) {
    if (issue.level === "error") fail(slug, issue.code + " " + issue.message);
    else if (issue.code === "CHECK_PASSAGE_WORD") console.warn(slug, issue.code, issue.message);
  }
  const parts = draft.parts.map(p => ({ ...p, questions: p.questions.map(toPublicQuestion) }));
  const queue = skill === "SPEAKING" ? buildSpeakingExamQueue(parts) : [];
  for (const [idx, part] of parts.entries()) {
    sections++;
    const where = slug + " / " + part.title;
    const questions = draft.parts[idx]!.questions;
    function track(path: unknown) {
      if (typeof path !== "string" || !path) return;
      const url = mediaUrl(path);
      if (!media.has(url)) media.set(url, new Set());
      media.get(url)!.add(where);
    }
    if (skill === "LISTENING") track(part.meta?.audioUrl || draft.audioFiles?.[idx] || draft.audioFiles?.[0]);
    track(part.meta?.imageUrl);
    for (const q of part.questions) track(q.mediaUrl);
    if (skill === "SPEAKING") {
      const items = queue.filter(item => item.packIndex === idx);
      if (!items.length || items.some(item => !item.stem.trim())) fail(where, "Thiếu câu Speaking");
      for (const q of questions) {
        if (q.content.topic && !items.some(item => item.topic === q.content.topic))
          fail(where, "Thiếu chủ đề Q" + q.number);
      }
      continue;
    }
    if (skill === "WRITING") continue;
    const html = renderToStaticMarkup(<I18nProvider locale="vi" messages={vi}>
      <ReadingOrNotesSplit part={part} skill={skill} isReading={skill === "READING"}
        answers={{}} currentNumber={null} questionRefs={{current: new Map()}}
        onChange={() => {}} onFocusQuestion={() => {}} onPatchAnswers={() => {}} />
    </I18nProvider>);
    const answers = html.split('data-pane="answers"')[1] ?? "";
    const fields = [...answers.matchAll(/<select\b[^>]*>[\s\S]*?<\/select>|<input\b[^>]*>/g)].map(m => m[0]);
    controls += fields.length;
    if (fields.length !== questions.length) fail(where, "Sai số ô trả lời");
    if (/\[\[|\]\]|==== PAGE|!\[/.test(html.replace(/<[^>]*>/g, ""))) fail(where, "Lộ mã định dạng");
    if ((part.meta?.imageUrl || part.questions.some(q => q.mediaUrl)) && !html.includes("<img"))
      fail(where, "Thiếu hình trong giao diện");
    const graded = questions.map(q => ({ ...q, sectionOrder: part.order, sectionTitle: part.title }));
    for (const q of questions) {
      const field = fields.find(f => f.includes('data-q="' + q.number + '"'));
      const labels = [...(field ?? "").matchAll(/<option[^>]*value="([^"]+)"/g)].map(m => m[1]);
      if (!field || (field.startsWith("<select") && !labels.some(o => isAnswerCorrect(o, q.correctAnswer))))
        fail(where, "Không nhập hoặc chọn được đáp án Q" + q.number);
      const slots = q.content.covers;
      if (!Array.isArray(slots) || slots.length !== 2) continue;
      const [a,b] = slots;
      const x = String(q.correctAnswer);
      const y = String(questions.find(v => v.number === b)?.correctAnswer);
      const score = (p: string, r: string) => gradeAnswers(graded, { [a]: p, [b]: r }).correct;
      pairs++;
      if (score(x,x) !== 1 || score(y,x) !== 2) fail(where, "Chấm sai cặp Q" + a);
    }
  }
}

async function checkMedia() {
  const base = getR2PublicBaseUrl();
  if (!base) throw new Error("Cần R2_PUBLIC_BASE_URL để kiểm tra CDN.");
  const entries = [...media];
  async function worker() {
    for (let entry; (entry = entries.pop());) {
      const [url, refs] = entry;
      const where = [...refs].join(", ");
      if (!url.startsWith(base + "/uploads/") || new URL(url).origin !== new URL(base).origin) {
        fail(where, "Cần kiểm tra thủ công URL ngoài CDN");
        continue;
      }
      for (let attempt = 1; attempt <= 3; attempt++) {
        try {
          const res = await fetch(url, { redirect: "error", headers: { Range: "bytes=0-31" }, signal: AbortSignal.timeout(12000) });
          const reader = res.body?.getReader();
          const chunk = await reader?.read();
          await reader?.cancel();
          if (!res.ok || !chunk?.value.length || res.headers.get("content-type")?.includes("text/html"))
            throw new Error("HTTP " + res.status);
          break;
        } catch (error) {
          if (attempt === 3) fail(where, "Media " + String(error));
        }
      }
    }
  }
  await Promise.all(Array.from({length: 6}, worker));
}

async function main() {
  let count = 0;
  if (args.includes("--db")) {
    const { prisma } = await import("@/lib/prisma");
    try {
      const tests = await prisma.test.findMany({ include: { media: true, sections: {
        orderBy: {order:"asc"}, include: { questions: {orderBy: {order:"asc"}, include: {answerKey:true}} }
      } } });
      for (const t of tests) {
        audit({ ...t, audioFiles: t.media.filter(m => m.type === "AUDIO").map(m => m.path),
          parts: t.sections.map(s => ({...s, questions: s.questions.map(q => ({...q, ...q.answerKey}))}))
        } as unknown as ParsedTestDraft);
        count++;
      }
    } finally { await prisma.$disconnect(); }
  } else {
    const paths = args.filter(a => !a.startsWith("--"));
    for (const path of paths.length ? paths : fs.readdirSync("data/tests").filter(p => p.endsWith(".json")).map(p => "data/tests/" + p)) {
      const parsed = ParsedTestDraftSchema.safeParse(JSON.parse(fs.readFileSync(path, "utf8").replace(/^\uFEFF/, "")));
      if (!parsed.success) fail(path, parsed.error.issues[0]!.message);
      else audit(parsed.data);
      count++;
    }
  }
  if (args.includes("--media")) await checkMedia();
  console.log({ count, sections, controls, pairs, errors });
  if (errors || !count) process.exitCode = 1;
}
main().catch(e => { console.error(e); process.exitCode = 1; });
