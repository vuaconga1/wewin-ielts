import { letterRangeOptions } from "@/lib/practice/letter-range";
import { parseReadingQuestionGroups, recoverReadingQuestions, splitReadingPassageAndTasks } from "@/lib/practice/reading-content";
import { isAnswerCorrect, normalizeForCompare } from "@/lib/scoring";
import { validateQuestionLayouts } from "@/lib/questions/layout-variants";
import { QuestionContentSchema } from "./schemas";
import type { ImportIssue, ParsedTestDraft } from "./schemas";

const clean = (value: unknown) => String(value ?? "").trim();
const pairStem = (value: unknown) => clean(value).replace(/\d+/g, "#").toLowerCase();

/** Recheck the final draft, including scripts that bypass the upload parser. */
export function checkImportQuality(draft: ParsedTestDraft): ImportIssue[] {
  return inspectImport(draft).filter(i => i.level === "error");
}

export function inspectImport(draft: ParsedTestDraft): ImportIssue[] {
  const invalid: ImportIssue[] = [];
  for (const part of draft.parts) {
    for (const q of part.questions) {
      const parsed = QuestionContentSchema.safeParse(q.content);
      if (!parsed.success) invalid.push({
        code: "QUESTION_CONTENT_INVALID", level: "error", partOrder: part.order,
        questionNumber: q.number, message: "Q" + q.number + " · " + parsed.error.issues[0]!.message,
      });
    }
  }
  if (invalid.length) return invalid;
  const rendered = draft.skill === "READING" ? {
    ...draft,
    parts: draft.parts.map(part => ({
      ...part,
      questions: recoverReadingQuestions(part.questions, splitReadingPassageAndTasks(part.content ?? "").tasks),
    })),
  } : draft.skill === "LISTENING" ? {
    ...draft,
    parts: draft.parts.map(part => ({
      ...part,
      questions: part.questions.map(q => {
        if (q.content.options || q.content.pairedFrom) return q;
        const options = letterRangeOptions(part.content ?? "", q.number);
        return options ? { ...q, content: { ...q.content, options } } : q;
      }),
    })),
  } : draft;
  const issues = validateQuestionLayouts(rendered);
  const scored = draft.skill === "READING" || draft.skill === "LISTENING";
  let last: number | undefined;
  for (const part of rendered.parts) {
    const fail = (code: string, message: string, questionNumber?: number) => {
      issues.push({ level: "error", code, partOrder: part.order, questionNumber,
        message: [part.title, questionNumber && "Q" + questionNumber, message].filter(Boolean).join(" · ") });
    };
    if (!part.questions.length) fail("EMPTY_PART", "Phần không có câu hỏi.");
    const byNumber = new Map(part.questions.map(q => [q.number, q]));
    const reading = draft.skill === "READING" ? splitReadingPassageAndTasks(part.content ?? "") : null;
    const oneWord = reading ? parseReadingQuestionGroups(reading.tasks, part.questions)
      .filter(g => /\bone word only from the (?:reading )?passage\b/i.test(g.instructions.join(" "))) : [];
    const words = new Set((reading?.passage.match(/[a-z]+/gi) ?? []).map(normalizeForCompare));
    const raw = /={4,}\s*PAGE\b|\u0007|!\[[^\]]*\]\([^)]+\)/i;
    const text = (part.content ?? "").replace(/!\[[^\]]*\]\(([^)]+)\)/g, (tag, path) =>
      part.meta?.imageUrl === path || part.questions.some(q => q.mediaUrl === path || q.content.imageUrl === path) ? "" : tag);
    if (raw.test(text)) fail("RAW_IMPORT", "Còn dấu trang OCR, ký tự điều khiển hoặc ảnh Markdown.");
    for (const [index, q] of part.questions.entries()) {
      const c = q.content;
      const n = q.number;
      if (raw.test(clean(c.stem))) fail("RAW_IMPORT", "Kiểm tra văn bản OCR.", n);
      if (!scored) {
        if (!clean(c.stem)) fail("EMPTY_PROMPT", "Thiếu đề bài.", n);
        continue;
      }
      if (last !== undefined && n !== last + 1) fail("NUMBER_GAP", "Kiểm tra thứ tự sau câu " + last, n);
      last = n;
      if (!clean(q.correctAnswer)) fail("NO_KEY", "Thiếu đáp án.", n);
      if (q.type === "MATCHING" && /\s(?:A B C(?: D)?(?:\s|$)|List of [A-Z],)/.test(clean(c.stem)))
        fail("BANK_IN_STEM", "Danh sách lựa chọn bị nhập vào cuối câu hỏi.", n);
      if (Array.isArray(c.options) && c.options.some(o => /\b[a-z]+\s+_[a-z]\b|\b[a-z]{3,}\)[a-z]{3,}/i.test(clean(o.text))))
        fail("OCR_OPTION", "Kiểm tra chữ bị vỡ trong lựa chọn.", n);
      if (q.type === "MULTIPLE_CHOICE" && Array.isArray(c.options) && c.options.some(o => /\s(?:the|an|their|its)$/i.test(clean(o.text))))
        fail("CUT_OPTION", "Lựa chọn có vẻ bị cắt ở cuối. Đối chiếu với bản gốc.", n);
      if (oneWord.some(g => n >= g.start && n <= g.end) && !c.options) {
        const keys = [q.correctAnswer, ...(q.acceptableAnswers ?? [])].flatMap(k => clean(k).split(/\s*\/\s*/));
        if (keys.every(k => /^[a-z]{2,}$/i.test(k) && !words.has(normalizeForCompare(k))))
          issues.push({ level: "warning", code: "CHECK_PASSAGE_WORD", partOrder: part.order, questionNumber: n,
            message: part.title + " · Q" + n + " · Không thấy từ trong bài đọc. So lại đoạn nguồn và khóa." });
      }
      if (c.pairedFrom != null) {
        const lead = byNumber.get(Number(c.pairedFrom))?.content;
        if (!Array.isArray(lead?.covers) || !lead.covers.slice(1).includes(n))
          fail("ORPHAN_SLOT", "Câu phụ không thuộc nhóm.", n);
        continue;
      }
      if (!clean(c.stem) && !c.imageUrl && !q.mediaUrl && !new RegExp("\\b" + n + "\\b").test(part.content ?? ""))
        fail("EMPTY_PROMPT", "Không tìm thấy nội dung câu hỏi.", n);
      if (c.selectCount != null || c.covers != null) {
        const slots = Array.isArray(c.covers) ? c.covers : [];
        const keys = slots.map(k => clean(byNumber.get(k)?.correctAnswer).toUpperCase());
        const labels = Array.isArray(c.options) ? c.options.map(o => clean(o.label).toUpperCase()) : [];
        if (slots.length < 2 || slots.length !== c.selectCount || new Set(keys).size !== slots.length ||
            slots.some((k, i) => k !== n + i || (i > 0 && byNumber.get(k)?.content.pairedFrom !== n) || !labels.includes(keys[i]!)))
          fail("BAD_PAIR", "Kiểm tra covers, pairedFrom và các khóa riêng biệt trong ngân hàng lựa chọn.", n);
      }
      const prev = part.questions[index - 1];
      if (prev && Array.isArray(c.options) && c.options.length && !prev.content.covers &&
          pairStem(c.stem) === pairStem(prev.content.stem) &&
          JSON.stringify(c.options) === JSON.stringify(prev.content.options) &&
          (/\b(TWO|THREE|Option 1|1 of 2|either order)\b/i.test(clean(prev.content.stem)) ||
            isAnswerCorrect(prev.correctAnswer, q.correctAnswer, q.acceptableAnswers)))
        fail("SPLIT_PAIR", "Kiểm tra câu chọn nhiều đang bị tách thành hai câu độc lập.", n);
    }
  }
  return issues;
}

export function mergeQualityIssues(draft: ParsedTestDraft, issues: ImportIssue[]) {
  const checks = checkImportQuality(draft);
  for (const check of checks) {
    if (!issues.some(i => i.code === check.code && i.partOrder === check.partOrder &&
        i.questionNumber === check.questionNumber && i.level === "error")) issues.push(check);
  }
  return checks.length > 0;
}
