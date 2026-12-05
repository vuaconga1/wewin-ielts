import { z } from "zod";

/** Writing essays / speaking text answers routinely exceed short-gap limits. */
const PRACTICE_ANSWER_MAX_CHARS = 20_000;
const PRACTICE_ANSWER_KEYS_MAX = 200;

export const practiceStartBodySchema = z.object({
  slug: z.string().trim().min(1).max(200),
  mode: z.enum(["PRACTICE", "FULL"]).optional(),
  sectionOrders: z.array(z.number().int().min(0).max(50)).max(50).optional(),
  questionNumbers: z.array(z.number().int().positive().max(200)).max(200).optional(),
  speakingPartKinds: z.array(z.number().int().min(1).max(3)).max(3).optional(),
  timeLimitMinutes: z
    .union([z.number().int().min(1).max(600), z.null()])
    .optional(),
});

export const practiceSaveBodySchema = z.object({
  answers: z
    .record(
      z.string().max(32),
      z.string().max(PRACTICE_ANSWER_MAX_CHARS, { message: "ANSWER_TOO_LONG" }),
    )
    .refine((obj) => Object.keys(obj).length <= PRACTICE_ANSWER_KEYS_MAX, {
      message: "TOO_MANY_ANSWERS",
    })
    .optional(),
  highlights: z.array(z.unknown()).max(500).optional(),
});

export const learnProgressBodySchema = z.discriminatedUnion("action", [
  z.object({
    action: z.literal("video"),
    lessonId: z.string().trim().min(1).max(120),
    maxWatchedSec: z.number().min(0).max(86_400),
    videoCompleted: z.boolean().optional(),
  }),
  z.object({
    action: z.literal("exercises"),
    lessonId: z.string().trim().min(1).max(120),
    answers: z.record(z.string(), z.string().max(2000)).refine(
      (obj) => Object.keys(obj).length <= 200,
      { message: "TOO_MANY_ANSWERS" },
    ),
  }),
  z.object({
    action: z.literal("complete"),
    lessonId: z.string().trim().min(1).max(120),
  }),
]);
