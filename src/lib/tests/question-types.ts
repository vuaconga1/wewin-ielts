import {
  QUESTION_TYPE_VALUES,
  type QuestionTypeValue,
} from "@/lib/ui/question-type-label";

const TYPE_SET = new Set<string>(QUESTION_TYPE_VALUES);

/** Stable catalog order (matches QUESTION_TYPE_VALUES). */
export function sortQuestionTypes(types: Iterable<string>): QuestionTypeValue[] {
  const set = new Set<string>();
  for (const raw of types) {
    const t = String(raw).trim().toUpperCase();
    if (TYPE_SET.has(t)) set.add(t);
  }
  return QUESTION_TYPE_VALUES.filter((t) => set.has(t));
}

export function collectQuestionTypesFromParts(
  parts: Array<{ questions?: Array<{ type?: string }> }>,
): QuestionTypeValue[] {
  const set = new Set<string>();
  for (const part of parts) {
    for (const q of part.questions ?? []) {
      if (q.type) set.add(String(q.type));
    }
  }
  return sortQuestionTypes(set);
}

/** Parse denormalized Test.questionTypes Json. */
export function parseQuestionTypesJson(value: unknown): QuestionTypeValue[] | null {
  if (!Array.isArray(value)) return null;
  const parsed = sortQuestionTypes(
    value.filter((t): t is string => typeof t === "string"),
  );
  return parsed.length ? parsed : [];
}
