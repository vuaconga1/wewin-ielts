import { checkImportQuality } from "@/lib/import/quality";
import { mkdir, readdir, readFile, unlink, writeFile } from "node:fs/promises";
import path from "node:path";
import type { ParsedTestDraft } from "@/lib/import/schemas";
import { normalizeTestMapLabelLayouts } from "@/lib/questions/map-label-layout";
import type { PassageHighlight } from "@/lib/practice/passage-highlights";
import type { StoredAiScore } from "@/lib/ai/types";
import type { GradeResult } from "@/lib/scoring";
import { withPublicMediaUrls } from "@/lib/media/rewrite-test";
import { BUNDLED_DATA_DIR, DATA_DIR, isVercel } from "@/lib/paths";
import { revalidatePath, revalidateTag } from "next/cache";
import { canUsePrisma, isDbConfigured } from "@/lib/db";
import { prisma } from "@/lib/prisma";
import type { Prisma } from "@/generated/prisma/client";
import {
  collectQuestionTypesFromParts,
  parseQuestionTypesJson,
  sortQuestionTypes,
} from "@/lib/tests/question-types";
import type { QuestionTypeValue } from "@/lib/ui/question-type-label";

const TESTS_DIR = path.join(DATA_DIR, "tests");
const ATTEMPTS_DIR = path.join(DATA_DIR, "attempts");
const BUNDLED_TESTS_DIR = path.join(BUNDLED_DATA_DIR, "tests");

export type StoredTest = ParsedTestDraft & {
  savedAt: string;
  /** Distinct question types for catalog filters (denormalized / lean). */
  questionTypes?: QuestionTypeValue[];
};

export type StoredAttempt = {
  id: string;
  testSlug: string;
  userId?: string | null;
  mode: "PRACTICE" | "FULL";
  sectionOrders: number[];
  /** When set, only these question numbers are shown / graded (e.g. redo wrong). */
  questionNumbers?: number[];
  /** Speaking: IELTS Part 1/2/3 selection (not imported JSON part.order). */
  speakingPartKinds?: number[];
  timeLimitMinutes: number | null;
  startedAt: string;
  updatedAt?: string;
  finishedAt: string | null;
  answers: Record<string, string>;
  /** Reading passage highlights and short notes, keyed by visible-text offsets. */
  highlights?: PassageHighlight[];
  score?: {
    correct: number;
    total: number;
    percent: number;
  };
  /** Full grade breakdown persisted on submit — result page avoids re-grading. */
  grade?: GradeResult;
  /** Speaking / Writing AI examiner result (Whisper + gpt-audio + gpt-4o-mini). */
  aiScore?: StoredAiScore;
  /**
   * One-time token issued only on submit (or auto-submit at timeout).
   * Required to call AI scoring — prevents scoring on abandon / refresh / replay.
   */
  aiScoreNonce?: string | null;
};

export type ListAttemptsOptions = {
  userId?: string;
  /**
   * Metadata + score/aiScore only (no answers/highlights/grade).
   * Use for dashboards, ranking fallback, admin reports.
   */
  lean?: boolean;
  take?: number;
};

/** In-memory TTL for catalog/home list pages (invalidated on draft save). */
const TESTS_CACHE_TTL_MS = 300_000;

let testsCache: { data: StoredTest[]; expiresAt: number } | null = null;
let testsInflight: Promise<StoredTest[]> | null = null;

const PRODUCTION_HIDDEN_LISTENING_SERIES = new Set(["11", "12", "18"]);

function isProductionHiddenTest(test: StoredTest): boolean {
  if (test.skill !== "LISTENING") return false;
  const match = test.slug.match(
    /^cambridge-ielts-(\d+)-general-test-\d+-listening$/,
  );
  return Boolean(match?.[1] && PRODUCTION_HIDDEN_LISTENING_SERIES.has(match[1]));
}

function isProductionDeployment(): boolean {
  return process.env.VERCEL_ENV
    ? process.env.VERCEL_ENV === "production"
    : process.env.NODE_ENV === "production";
}

export function invalidateTestCatalogCache() {
  testsCache = null;
  try {
    revalidateTag("tests-catalog");
    revalidatePath("/tests");
    revalidatePath("/tests/general");
    revalidatePath("/tests/academic");
    revalidatePath("/tests/placement");
  } catch {
    /* outside request scope */
  }
}

async function ensureDirs() {
  await mkdir(TESTS_DIR, { recursive: true });
  await mkdir(ATTEMPTS_DIR, { recursive: true });
}

type PrismaTestFull = Prisma.TestGetPayload<{
  include: {
    sections: {
      include: {
        questions: { include: { answerKey: true } };
      };
    };
    media: true;
  };
}>;

/** Full test payload (practice / scoring) — includes answer keys. */
const testInclude = {
  sections: {
    include: {
      questions: { include: { answerKey: true as const } },
    },
  },
  media: true,
} satisfies Prisma.TestInclude;

/**
 * Catalog / home list — section metadata + `questionCount` only.
 * Do not hydrate Question rows (~9k) or passage/stem content; callers that
 * need counts use `questions.length` (stubbed from questionCount).
 * Speaking/practice detail uses `getTestBySlug`.
 */
const testListSelect = {
  id: true,
  title: true,
  slug: true,
  skill: true,
  examType: true,
  timeLimitMinutes: true,
  tags: true,
  questionTypes: true,
  sourceFolder: true,
  updatedAt: true,
  sections: {
    select: {
      title: true,
      order: true,
      questionCount: true,
      _count: { select: { questions: true } },
    },
  },
  media: {
    select: { type: true, path: true },
  },
} satisfies Prisma.TestSelect;

type PrismaTestList = Prisma.TestGetPayload<{ select: typeof testListSelect }>;

function tagsToStrings(tags: Prisma.JsonValue | null): string[] | undefined {
  if (!Array.isArray(tags)) return undefined;
  const out = tags.filter((t): t is string => typeof t === "string");
  return out.length ? out : undefined;
}

function metaRecord(
  meta: Prisma.JsonValue | null,
): Record<string, unknown> | undefined {
  if (!meta || typeof meta !== "object" || Array.isArray(meta)) return undefined;
  return meta as Record<string, unknown>;
}

function contentRecord(content: Prisma.JsonValue): Record<string, unknown> {
  if (content && typeof content === "object" && !Array.isArray(content)) {
    return content as Record<string, unknown>;
  }
  return {};
}

function acceptableList(
  value: Prisma.JsonValue | null | undefined,
): string[] | undefined {
  if (!Array.isArray(value)) return undefined;
  const out = value.filter((v): v is string => typeof v === "string");
  return out.length ? out : undefined;
}

/** Catalog-only stubs so `part.questions.length` stays valid without Neon Question rows. */
function stubQuestionsFromCount(count: number): StoredTest["parts"][number]["questions"] {
  const n = Number.isFinite(count) && count > 0 ? Math.floor(count) : 0;
  return Array.from({ length: n }, (_, i) => ({
    number: i + 1,
    order: i + 1,
    type: "SHORT_ANSWER" as const,
    content: {},
  }));
}

function prismaTestToStored(
  test: PrismaTestFull | PrismaTestList,
  questionTypesOverride?: QuestionTypeValue[],
): StoredTest {
  const audioFiles = test.media
    .filter((m) => m.type === "AUDIO")
    .map((m) => m.path);
  const description =
    "description" in test && typeof test.description === "string"
      ? test.description
      : undefined;

  const parts = [...test.sections]
    .sort((a, b) => a.order - b.order)
    .map((section) => {
      const fullSection =
        "content" in section && "meta" in section && "questions" in section
          ? (section as PrismaTestFull["sections"][number])
          : null;
      if (fullSection) {
        return {
          title: section.title,
          order: section.order,
          content: fullSection.content ?? undefined,
          meta: metaRecord(fullSection.meta),
          questions: [...fullSection.questions]
            .sort((a, b) => a.order - b.order)
            .map((q) => ({
              number: q.number,
              order: q.order,
              type: q.type,
              content: contentRecord(q.content as Prisma.JsonValue),
              mediaUrl: q.mediaUrl ?? undefined,
              correctAnswer: q.answerKey?.correctAnswer ?? undefined,
              acceptableAnswers: acceptableList(q.answerKey?.acceptableAnswers),
              explanation: q.answerKey?.explanation ?? undefined,
            })),
        };
      }
      const listSection = section as PrismaTestList["sections"][number];
      const count =
        listSection.questionCount > 0
          ? listSection.questionCount
          : listSection._count.questions;
      return {
        title: section.title,
        order: section.order,
        questions: stubQuestionsFromCount(count),
      };
    });

  const fromColumn =
    "questionTypes" in test
      ? parseQuestionTypesJson(test.questionTypes)
      : null;
  const questionTypes =
    questionTypesOverride ??
    fromColumn ??
    (fullDetailHasRealTypes(test)
      ? collectQuestionTypesFromParts(parts)
      : undefined);

  return {
    title: test.title,
    slug: test.slug,
    skill: test.skill,
    examType: test.examType,
    timeLimitMinutes: test.timeLimitMinutes ?? undefined,
    tags: tagsToStrings(test.tags),
    sourceFolder: test.sourceFolder ?? undefined,
    description,
    parts,
    audioFiles: audioFiles.length ? audioFiles : undefined,
    savedAt: test.updatedAt.toISOString(),
    questionTypes: questionTypes?.length ? questionTypes : undefined,
  };
}

function fullDetailHasRealTypes(
  test: PrismaTestFull | PrismaTestList,
): boolean {
  const section = test.sections[0];
  return Boolean(
    section && "questions" in section && Array.isArray(section.questions),
  );
}

/**
 * Lean type map for catalog rows missing denormalized `questionTypes`.
 * Selects only enum + testId — never Question.content.
 */
async function loadQuestionTypesByTestId(
  testIds: string[],
): Promise<Map<string, QuestionTypeValue[]>> {
  const out = new Map<string, QuestionTypeValue[]>();
  if (!testIds.length) return out;

  const rows = await prisma.question.findMany({
    where: { section: { testId: { in: testIds } } },
    select: {
      type: true,
      section: { select: { testId: true } },
    },
  });

  const sets = new Map<string, Set<string>>();
  for (const row of rows) {
    const testId = row.section.testId;
    let set = sets.get(testId);
    if (!set) {
      set = new Set();
      sets.set(testId, set);
    }
    set.add(row.type);
  }

  for (const [testId, set] of sets) {
    out.set(testId, sortQuestionTypes(set));
  }
  return out;
}

function backfillQuestionTypes(updates: Array<{ id: string; types: QuestionTypeValue[] }>) {
  if (!updates.length) return;
  void Promise.all(
    updates.map(({ id, types }) =>
      prisma.test.update({
        where: { id },
        data: { questionTypes: types },
      }),
    ),
  ).catch((error) => {
    console.warn("[tests-catalog] questionTypes backfill failed", error);
  });
}

const CATALOG_DB_ATTEMPTS = 3;

/**
 * Throws when the DB stays unreachable, so a Neon cold start never gets
 * cached as the (much smaller) bundled JSON catalog.
 */
async function listTestsFromPrisma(): Promise<StoredTest[]> {
  let lastError: unknown;
  for (let attempt = 1; attempt <= CATALOG_DB_ATTEMPTS; attempt += 1) {
    try {
      const rows = await prisma.test.findMany({
        where: { status: { in: ["PUBLISHED", "DRAFT"] } },
        select: testListSelect,
        orderBy: { updatedAt: "desc" },
      });

      const missingIds = rows
        .filter((row) => {
          const parsed = parseQuestionTypesJson(row.questionTypes);
          return parsed === null;
        })
        .map((row) => row.id);

      const leanTypes = await loadQuestionTypesByTestId(missingIds);
      const backfill: Array<{ id: string; types: QuestionTypeValue[] }> = [];

      const stored = rows.map((row) => {
        const fromLean = leanTypes.get(row.id);
        if (fromLean) {
          backfill.push({ id: row.id, types: fromLean });
          return prismaTestToStored(row, fromLean);
        }
        return prismaTestToStored(row);
      });

      backfillQuestionTypes(backfill);
      return stored;
    } catch (error) {
      lastError = error;
      if (attempt < CATALOG_DB_ATTEMPTS) {
        await new Promise((resolve) => setTimeout(resolve, attempt * 1_000));
      }
    }
  }
  throw lastError;
}
async function getTestFromPrisma(slug: string): Promise<StoredTest | null> {
  if (!(await canUsePrisma())) return null;
  try {
    const row = await prisma.test.findFirst({
      where: {
        slug,
        status: { in: ["PUBLISHED", "DRAFT"] },
      },
      include: testInclude,
    });
    return row ? prismaTestToStored(row) : null;
  } catch {
    return null;
  }
}

function withDerivedQuestionTypes(test: StoredTest): StoredTest {
  if (test.questionTypes?.length) {
    return { ...test, questionTypes: sortQuestionTypes(test.questionTypes) };
  }
  const derived = collectQuestionTypesFromParts(test.parts ?? []);
  return {
    ...test,
    questionTypes: derived.length ? derived : undefined,
  };
}

async function readTestsFromDir(dir: string): Promise<StoredTest[]> {
  try {
    const files = (await readdir(dir)).filter((f) => f.endsWith(".json"));
    return await Promise.all(
      files.map(async (f) => {
        const raw = await readFile(path.join(dir, f), "utf8");
        return withDerivedQuestionTypes(JSON.parse(raw) as StoredTest);
      }),
    );
  } catch {
    return [];
  }
}

/** Writable DATA_DIR first; on Vercel also merge bundled deploy artifact tests. */
async function listTestsFromFs(): Promise<StoredTest[]> {
  await ensureDirs();
  const bySlug = new Map<string, StoredTest>();

  const bundledSame =
    path.resolve(BUNDLED_TESTS_DIR) === path.resolve(TESTS_DIR);
  if (!bundledSame) {
    for (const t of await readTestsFromDir(BUNDLED_TESTS_DIR)) {
      bySlug.set(t.slug, t);
    }
  }
  for (const t of await readTestsFromDir(TESTS_DIR)) {
    bySlug.set(t.slug, t);
  }

  return [...bySlug.values()].sort((a, b) =>
    a.savedAt < b.savedAt ? 1 : -1,
  );
}

async function getTestFromFs(slug: string): Promise<StoredTest | null> {
  await ensureDirs();
  const candidates = [path.join(TESTS_DIR, `${slug}.json`)];
  if (path.resolve(BUNDLED_TESTS_DIR) !== path.resolve(TESTS_DIR)) {
    candidates.push(path.join(BUNDLED_TESTS_DIR, `${slug}.json`));
  }
  for (const file of candidates) {
    try {
      const raw = await readFile(file, "utf8");
      return JSON.parse(raw) as StoredTest;
    } catch {
      /* try next */
    }
  }
  return null;
}

export async function saveTestDraft(draft: ParsedTestDraft): Promise<StoredTest> {
  await ensureDirs();
  const normalized = normalizeTestMapLabelLayouts(draft);
  const failures = checkImportQuality(normalized);
  if (failures.length) throw new Error(failures.map(i => i.message).join("\n"));
  const questionTypes = collectQuestionTypesFromParts(normalized.parts);
  const stored: StoredTest = {
    ...normalized,
    savedAt: new Date().toISOString(),
    questionTypes: questionTypes.length ? questionTypes : undefined,
  };
  const file = path.join(TESTS_DIR, `${draft.slug}.json`);
  await writeFile(file, JSON.stringify(stored, null, 2), "utf8");
  invalidateTestCatalogCache();
  return stored;
}

async function loadTestCatalog(): Promise<StoredTest[]> {
  if (!(await isDbConfigured())) return listTestsFromFs();
  const fromDb = await listTestsFromPrisma();
  return fromDb.length ? fromDb : listTestsFromFs();
}

/**
 * Catalog lives in process memory (Next data-cache 2 MB limit). Returned arrays
 * are a shallow copy; treat StoredTest trees as immutable — do not mutate.
 */
export async function listTests(): Promise<StoredTest[]> {
  if (testsCache && Date.now() < testsCache.expiresAt) {
    return testsCache.data.slice();
  }

  if (!testsInflight) {
    testsInflight = loadTestCatalog()
      .then((tests) => {
        testsCache = { data: tests, expiresAt: Date.now() + TESTS_CACHE_TTL_MS };
        return tests;
      })
      .finally(() => {
        testsInflight = null;
      });
  }

  try {
    return (await testsInflight).slice();
  } catch (error) {
    if (testsCache) return testsCache.data.slice();
    if (process.env.NEXT_PHASE === "phase-production-build") {
      return listTestsFromFs();
    }
    throw error;
  }
}

/** Public catalog tests; keeps unfinished papers available to admins and old attempts. */
export async function listPublicTests(): Promise<StoredTest[]> {
  const tests = await listTests();
  if (!isProductionDeployment()) return tests;
  return tests.filter((test) => !isProductionHiddenTest(test));
}

export async function getTestBySlug(slug: string): Promise<StoredTest | null> {
  const fromDb = await getTestFromPrisma(slug);
  const test = fromDb ?? (await getTestFromFs(slug));
  return test ? withPublicMediaUrls(test) : null;
}

function asStoredAttempt(value: Prisma.JsonValue | null | undefined): StoredAttempt | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  const obj = value as Record<string, unknown>;
  if (typeof obj.id !== "string" || typeof obj.testSlug !== "string") return null;
  if (obj.mode !== "PRACTICE" && obj.mode !== "FULL") return null;
  if (!Array.isArray(obj.sectionOrders)) return null;
  if (typeof obj.startedAt !== "string") return null;
  if (typeof obj.answers !== "object" || obj.answers === null || Array.isArray(obj.answers)) {
    return null;
  }
  return value as unknown as StoredAttempt;
}

function attemptScoreFields(attempt: StoredAttempt): {
  scoreRaw: number | null;
  scoreBand: number | null;
} {
  return {
    scoreRaw:
      attempt.score && typeof attempt.score.correct === "number"
        ? attempt.score.correct
        : null,
    scoreBand:
      attempt.aiScore && typeof attempt.aiScore.overallBand === "number"
        ? attempt.aiScore.overallBand
        : null,
  };
}

/** Prefer a real User FK; keep guest / unknown ids only inside payload JSON. */
async function resolvePrismaUserId(
  userId: string | null | undefined,
): Promise<string | null> {
  if (!userId) return null;
  try {
    const row = await prisma.user.findUnique({
      where: { id: userId },
      select: { id: true },
    });
    return row?.id ?? null;
  } catch {
    return null;
  }
}

async function createAttemptInPrisma(
  attempt: StoredAttempt,
): Promise<boolean> {
  if (!(await canUsePrisma())) return false;
  try {
    const test = await prisma.test.findFirst({
      where: { slug: attempt.testSlug },
      select: { id: true },
    });
    if (!test) return false;

    const userId = await resolvePrismaUserId(attempt.userId);
    const { scoreRaw, scoreBand } = attemptScoreFields(attempt);

    await prisma.attempt.create({
      data: {
        id: attempt.id,
        userId,
        testId: test.id,
        mode: attempt.mode,
        sectionIds: attempt.sectionOrders,
        timeLimitMinutes: attempt.timeLimitMinutes,
        startedAt: new Date(attempt.startedAt),
        finishedAt: attempt.finishedAt ? new Date(attempt.finishedAt) : null,
        scoreRaw,
        scoreBand,
        payload: attempt as unknown as Prisma.InputJsonValue,
      },
    });
    return true;
  } catch {
    return false;
  }
}

async function getAttemptFromPrisma(id: string): Promise<StoredAttempt | null> {
  if (!(await canUsePrisma())) return null;
  try {
    const row = await prisma.attempt.findUnique({
      where: { id },
      include: { test: { select: { slug: true } } },
    });
    if (!row) return null;

    const fromPayload = asStoredAttempt(row.payload);
    if (fromPayload) {
      return {
        ...fromPayload,
        id: row.id,
        testSlug: fromPayload.testSlug || row.test.slug,
        finishedAt:
          fromPayload.finishedAt ??
          (row.finishedAt ? row.finishedAt.toISOString() : null),
      };
    }

    // Legacy Prisma rows without practice payload
    const sectionOrders = Array.isArray(row.sectionIds)
      ? row.sectionIds.filter((n): n is number => typeof n === "number")
      : [];
    return {
      id: row.id,
      testSlug: row.test.slug,
      userId: row.userId,
      mode: row.mode,
      sectionOrders,
      timeLimitMinutes: row.timeLimitMinutes,
      startedAt: row.startedAt.toISOString(),
      finishedAt: row.finishedAt ? row.finishedAt.toISOString() : null,
      answers: {},
      score:
        row.scoreRaw != null
          ? { correct: row.scoreRaw, total: row.scoreRaw, percent: 0 }
          : undefined,
    };
  } catch {
    return null;
  }
}

async function saveAttemptInPrisma(attempt: StoredAttempt): Promise<boolean> {
  if (!(await canUsePrisma())) return false;
  try {
    const existing = await prisma.attempt.findUnique({
      where: { id: attempt.id },
      select: { id: true },
    });
    if (!existing) {
      return createAttemptInPrisma(attempt);
    }

    const userId = await resolvePrismaUserId(attempt.userId);
    const { scoreRaw, scoreBand } = attemptScoreFields(attempt);

    await prisma.attempt.update({
      where: { id: attempt.id },
      data: {
        userId,
        mode: attempt.mode,
        sectionIds: attempt.sectionOrders,
        timeLimitMinutes: attempt.timeLimitMinutes,
        finishedAt: attempt.finishedAt ? new Date(attempt.finishedAt) : null,
        scoreRaw,
        scoreBand,
        payload: attempt as unknown as Prisma.InputJsonValue,
      },
    });
    return true;
  } catch {
    return false;
  }
}

async function deleteAttemptFromPrisma(id: string): Promise<boolean> {
  if (!(await canUsePrisma())) return false;
  try {
    await prisma.attempt.delete({ where: { id } });
    return true;
  } catch {
    return false;
  }
}

function asNumberArray(value: unknown): number[] {
  if (!Array.isArray(value)) return [];
  return value.filter((n): n is number => typeof n === "number");
}

function leanScoreFromJson(
  score: unknown,
  scoreRaw: number | null,
): StoredAttempt["score"] {
  if (score && typeof score === "object" && !Array.isArray(score)) {
    const s = score as Record<string, unknown>;
    if (typeof s.correct === "number" && typeof s.total === "number") {
      return {
        correct: s.correct,
        total: s.total,
        percent: typeof s.percent === "number" ? s.percent : 0,
      };
    }
  }
  if (scoreRaw != null) {
    return { correct: scoreRaw, total: scoreRaw, percent: 0 };
  }
  return undefined;
}

function leanAiScoreFromBand(band: unknown): StoredAiScore | undefined {
  if (typeof band !== "number" || !Number.isFinite(band)) return undefined;
  return {
    skill: "SPEAKING",
    status: "ready",
    overallBand: band,
    summary: null,
    tasks: [],
    updatedAt: "",
  };
}

async function listAttemptsLeanFromPrisma(
  options?: ListAttemptsOptions,
): Promise<StoredAttempt[] | null> {
  if (!(await canUsePrisma())) return null;
  try {
    const userId = options?.userId ?? null;
    const take = options?.take ?? 5000;
    const rows = await prisma.$queryRaw<
      Array<{
        id: string;
        userId: string | null;
        mode: "PRACTICE" | "FULL";
        startedAt: Date;
        finishedAt: Date | null;
        scoreRaw: number | null;
        scoreBand: number | null;
        timeLimitMinutes: number | null;
        testSlug: string;
        sectionOrders: unknown;
        speakingPartKinds: unknown;
        questionNumbers: unknown;
        score: unknown;
        aiScoreBand: unknown;
        updatedAt: string | null;
      }>
    >`
      SELECT
        a.id,
        a."userId",
        a.mode,
        a."startedAt",
        a."finishedAt",
        a."scoreRaw",
        a."scoreBand",
        a."timeLimitMinutes",
        t.slug AS "testSlug",
        COALESCE(a.payload->'sectionOrders', a."sectionIds") AS "sectionOrders",
        a.payload->'speakingPartKinds' AS "speakingPartKinds",
        a.payload->'questionNumbers' AS "questionNumbers",
        a.payload->'score' AS score,
        (a.payload #>> '{aiScore,overallBand}')::double precision AS "aiScoreBand",
        a.payload->>'updatedAt' AS "updatedAt"
      FROM "Attempt" a
      INNER JOIN "Test" t ON t.id = a."testId"
      WHERE (${userId}::text IS NULL OR a."userId" = ${userId})
      ORDER BY a."startedAt" DESC
      LIMIT ${take}
    `;

    return rows.map((row) => ({
      id: row.id,
      testSlug: row.testSlug,
      userId: row.userId,
      mode: row.mode,
      sectionOrders: asNumberArray(row.sectionOrders),
      speakingPartKinds: (() => {
        const kinds = asNumberArray(row.speakingPartKinds);
        return kinds.length ? kinds : undefined;
      })(),
      questionNumbers: (() => {
        const nums = asNumberArray(row.questionNumbers);
        return nums.length ? nums : undefined;
      })(),
      timeLimitMinutes: row.timeLimitMinutes,
      startedAt: row.startedAt.toISOString(),
      updatedAt: row.updatedAt ?? undefined,
      finishedAt: row.finishedAt ? row.finishedAt.toISOString() : null,
      answers: {},
      score: leanScoreFromJson(row.score, row.scoreRaw),
      aiScore: leanAiScoreFromBand(row.aiScoreBand),
    }));
  } catch {
    return null;
  }
}

async function listAttemptsFromPrisma(
  options?: ListAttemptsOptions,
): Promise<StoredAttempt[] | null> {
  if (!(await canUsePrisma())) return null;
  if (options?.lean) return listAttemptsLeanFromPrisma(options);
  try {
    const rows = await prisma.attempt.findMany({
      where: options?.userId ? { userId: options.userId } : undefined,
      include: { test: { select: { slug: true } } },
      orderBy: { startedAt: "desc" },
      take: options?.take,
    });

    const attempts: StoredAttempt[] = [];
    for (const row of rows) {
      const fromPayload = asStoredAttempt(row.payload);
      if (fromPayload) {
        attempts.push({
          ...fromPayload,
          id: row.id,
          testSlug: fromPayload.testSlug || row.test.slug,
        });
        continue;
      }
      const sectionOrders = Array.isArray(row.sectionIds)
        ? row.sectionIds.filter((n): n is number => typeof n === "number")
        : [];
      attempts.push({
        id: row.id,
        testSlug: row.test.slug,
        userId: row.userId,
        mode: row.mode,
        sectionOrders,
        timeLimitMinutes: row.timeLimitMinutes,
        startedAt: row.startedAt.toISOString(),
        finishedAt: row.finishedAt ? row.finishedAt.toISOString() : null,
        answers: {},
        score:
          row.scoreRaw != null
            ? { correct: row.scoreRaw, total: row.scoreRaw, percent: 0 }
            : undefined,
      });
    }
    return attempts;
  } catch {
    return null;
  }
}

async function createAttemptOnFs(attempt: StoredAttempt): Promise<void> {
  await ensureDirs();
  await writeFile(
    path.join(ATTEMPTS_DIR, `${attempt.id}.json`),
    JSON.stringify(attempt, null, 2),
    "utf8",
  );
}

async function getAttemptFromFs(id: string): Promise<StoredAttempt | null> {
  await ensureDirs();
  try {
    const raw = await readFile(path.join(ATTEMPTS_DIR, `${id}.json`), "utf8");
    return JSON.parse(raw) as StoredAttempt;
  } catch {
    return null;
  }
}

async function saveAttemptOnFs(attempt: StoredAttempt): Promise<void> {
  await ensureDirs();
  await writeFile(
    path.join(ATTEMPTS_DIR, `${attempt.id}.json`),
    JSON.stringify(attempt, null, 2),
    "utf8",
  );
}

async function deleteAttemptFromFs(id: string): Promise<boolean> {
  await ensureDirs();
  try {
    await unlink(path.join(ATTEMPTS_DIR, `${id}.json`));
    return true;
  } catch {
    return false;
  }
}

async function listAttemptsFromFs(options?: {
  userId?: string;
}): Promise<StoredAttempt[]> {
  await ensureDirs();
  const files = await readdir(ATTEMPTS_DIR);
  const attempts: StoredAttempt[] = [];
  for (const f of files) {
    if (!f.endsWith(".json")) continue;
    const raw = await readFile(path.join(ATTEMPTS_DIR, f), "utf8");
    attempts.push(JSON.parse(raw) as StoredAttempt);
  }
  let list = attempts.sort((a, b) => (a.startedAt < b.startedAt ? 1 : -1));
  if (options?.userId) {
    list = list.filter((a) => a.userId === options.userId);
  }
  return list;
}

export async function createAttempt(input: {
  testSlug: string;
  mode: "PRACTICE" | "FULL";
  sectionOrders: number[];
  questionNumbers?: number[];
  speakingPartKinds?: number[];
  timeLimitMinutes: number | null;
  userId?: string | null;
}): Promise<StoredAttempt> {
  const id = `att_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 8)}`;
  const now = new Date().toISOString();
  const attempt: StoredAttempt = {
    id,
    testSlug: input.testSlug,
    userId: input.userId ?? null,
    mode: input.mode,
    sectionOrders: input.sectionOrders,
    questionNumbers: input.questionNumbers?.length
      ? [...input.questionNumbers]
      : undefined,
    speakingPartKinds: input.speakingPartKinds?.length
      ? [...input.speakingPartKinds]
      : undefined,
    timeLimitMinutes: input.timeLimitMinutes,
    startedAt: now,
    updatedAt: now,
    finishedAt: null,
    answers: {},
  };

  // Durable path on Vercel/Neon; FS remains local/dev fallback (+ dual-write when DB works).
  const wroteDb = await createAttemptInPrisma(attempt);
  if (wroteDb) {
    // Best-effort local mirror for same-instance continuity in long-lived Node.
    try {
      await createAttemptOnFs(attempt);
    } catch {
      /* ignore — DB is source of truth */
    }
    return attempt;
  }

  // On Vercel, /tmp is not shared across serverless instances — never return an
  // att_* that only exists on this instance's disk.
  if (isVercel) {
    throw new Error(
      "Không lưu được bài làm vào database. Kiểm tra Neon (DATABASE_URL) và thử lại.",
    );
  }

  await createAttemptOnFs(attempt);
  return attempt;
}

export async function getAttempt(id: string): Promise<StoredAttempt | null> {
  const fromDb = await getAttemptFromPrisma(id);
  if (fromDb) return fromDb;
  return getAttemptFromFs(id);
}

/** Ownership / finished check without pulling Attempt.payload (autosave hot path). */
export async function getAttemptAccessMeta(
  id: string,
): Promise<{ id: string; userId: string | null; finishedAt: string | null } | null> {
  if (await canUsePrisma()) {
    try {
      const row = await prisma.attempt.findUnique({
        where: { id },
        select: { id: true, userId: true, finishedAt: true },
      });
      if (row) {
        return {
          id: row.id,
          userId: row.userId,
          finishedAt: row.finishedAt ? row.finishedAt.toISOString() : null,
        };
      }
    } catch {
      /* fall through to FS */
    }
  }
  const fromFs = await getAttemptFromFs(id);
  if (!fromFs) return null;
  return {
    id: fromFs.id,
    userId: fromFs.userId ?? null,
    finishedAt: fromFs.finishedAt,
  };
}

/**
 * Autosave answers/highlights via jsonb_set — no full payload read/write.
 * Falls back to get+save on FS / when Prisma is unavailable.
 */
export async function patchAttemptDraft(
  id: string,
  input: {
    answers?: Record<string, string>;
    highlights?: PassageHighlight[];
    claimUserId?: string | null;
  },
): Promise<{ updatedAt: string } | null> {
  const updatedAt = new Date().toISOString();

  if (await canUsePrisma()) {
    try {
      const meta = await prisma.attempt.findUnique({
        where: { id },
        select: { id: true, finishedAt: true, userId: true },
      });
      if (!meta) return null;
      if (meta.finishedAt) return null;

      const claimUserId =
        input.claimUserId && !meta.userId ? input.claimUserId : null;
      const answersJson =
        input.answers !== undefined ? JSON.stringify(input.answers) : null;
      const highlightsJson =
        input.highlights !== undefined
          ? JSON.stringify(input.highlights)
          : null;

      const result = await prisma.$executeRaw`
        UPDATE "Attempt"
        SET
          "userId" = CASE
            WHEN ${claimUserId}::text IS NOT NULL AND "userId" IS NULL
              THEN ${claimUserId}
            ELSE "userId"
          END,
          payload = jsonb_set(
            CASE
              WHEN ${highlightsJson}::text IS NOT NULL THEN
                jsonb_set(
                  CASE
                    WHEN ${answersJson}::text IS NOT NULL THEN
                      jsonb_set(
                        COALESCE(payload, '{}'::jsonb),
                        '{answers}',
                        ${answersJson}::jsonb
                      )
                    ELSE COALESCE(payload, '{}'::jsonb)
                  END,
                  '{highlights}',
                  ${highlightsJson}::jsonb
                )
              WHEN ${answersJson}::text IS NOT NULL THEN
                jsonb_set(
                  COALESCE(payload, '{}'::jsonb),
                  '{answers}',
                  ${answersJson}::jsonb
                )
              ELSE COALESCE(payload, '{}'::jsonb)
            END,
            '{updatedAt}',
            to_jsonb(${updatedAt}::text)
          )
        WHERE id = ${id} AND "finishedAt" IS NULL
      `;
      if (typeof result === "number" && result < 1) return null;
      return { updatedAt };
    } catch {
      /* fall through */
    }
  }

  const attempt = await getAttempt(id);
  if (!attempt || attempt.finishedAt) return null;
  if (input.claimUserId && !attempt.userId) {
    attempt.userId = input.claimUserId;
  }
  if (input.answers !== undefined) attempt.answers = input.answers;
  if (input.highlights !== undefined) attempt.highlights = input.highlights;
  await saveAttempt(attempt);
  return { updatedAt: attempt.updatedAt ?? updatedAt };
}

export async function saveAttempt(attempt: StoredAttempt): Promise<void> {
  attempt.updatedAt = new Date().toISOString();
  const wroteDb = await saveAttemptInPrisma(attempt);
  if (!wroteDb) {
    await saveAttemptOnFs(attempt);
    return;
  }
  try {
    await saveAttemptOnFs(attempt);
  } catch {
    /* ignore — DB is source of truth */
  }
}

/** Remove an open attempt so it does not appear in history. */
export async function deleteAttempt(id: string): Promise<boolean> {
  const deletedDb = await deleteAttemptFromPrisma(id);
  const deletedFs = await deleteAttemptFromFs(id);
  return deletedDb || deletedFs;
}

function sameNumberSet(a: number[] | undefined, b: number[] | undefined): boolean {
  const left = [...(a ?? [])].sort((x, y) => x - y);
  const right = [...(b ?? [])].sort((x, y) => x - y);
  if (left.length !== right.length) return false;
  return left.every((v, i) => v === right[i]);
}

function attemptMatchesOpen(
  a: StoredAttempt,
  input: {
    testSlug: string;
    userId: string;
    mode: "PRACTICE" | "FULL";
    sectionOrders: number[];
    questionNumbers?: number[];
    speakingPartKinds?: number[];
  },
): boolean {
  return (
    !a.finishedAt &&
    a.testSlug === input.testSlug &&
    a.mode === input.mode &&
    a.userId === input.userId &&
    sameNumberSet(a.sectionOrders, input.sectionOrders) &&
    sameNumberSet(a.questionNumbers, input.questionNumbers) &&
    sameNumberSet(a.speakingPartKinds, input.speakingPartKinds)
  );
}

export async function findOpenAttempt(input: {
  testSlug: string;
  userId: string;
  mode: "PRACTICE" | "FULL";
  sectionOrders: number[];
  questionNumbers?: number[];
  speakingPartKinds?: number[];
}): Promise<StoredAttempt | null> {
  if (await canUsePrisma()) {
    try {
      const rows = await prisma.$queryRaw<
        Array<{
          id: string;
          userId: string | null;
          mode: "PRACTICE" | "FULL";
          startedAt: Date;
          timeLimitMinutes: number | null;
          testSlug: string;
          sectionOrders: unknown;
          speakingPartKinds: unknown;
          questionNumbers: unknown;
        }>
      >`
        SELECT
          a.id,
          a."userId",
          a.mode,
          a."startedAt",
          a."timeLimitMinutes",
          t.slug AS "testSlug",
          COALESCE(a.payload->'sectionOrders', a."sectionIds") AS "sectionOrders",
          a.payload->'speakingPartKinds' AS "speakingPartKinds",
          a.payload->'questionNumbers' AS "questionNumbers"
        FROM "Attempt" a
        INNER JOIN "Test" t ON t.id = a."testId"
        WHERE a."userId" = ${input.userId}
          AND a."finishedAt" IS NULL
          AND a.mode = ${input.mode}::"AttemptMode"
          AND t.slug = ${input.testSlug}
        ORDER BY a."startedAt" DESC
        LIMIT 40
      `;
      for (const row of rows) {
        const attempt: StoredAttempt = {
          id: row.id,
          testSlug: row.testSlug,
          userId: row.userId,
          mode: row.mode,
          sectionOrders: asNumberArray(row.sectionOrders),
          speakingPartKinds: (() => {
            const kinds = asNumberArray(row.speakingPartKinds);
            return kinds.length ? kinds : undefined;
          })(),
          questionNumbers: (() => {
            const nums = asNumberArray(row.questionNumbers);
            return nums.length ? nums : undefined;
          })(),
          timeLimitMinutes: row.timeLimitMinutes,
          startedAt: row.startedAt.toISOString(),
          finishedAt: null,
          answers: {},
        };
        if (attemptMatchesOpen(attempt, input)) return attempt;
      }
      return null;
    } catch {
      /* fall through */
    }
  }

  const list = await listAttempts({ userId: input.userId, lean: true, take: 200 });
  return list.find((a) => attemptMatchesOpen(a, input)) ?? null;
}
export async function listAttempts(
  options?: ListAttemptsOptions,
): Promise<StoredAttempt[]> {
  const fromDb = await listAttemptsFromPrisma(options);

  // Prisma OK → skip scanning local attempt JSON (expensive; double work on Neon).
  // On Vercel FS is ephemeral anyway; locally dual-write is best-effort only.
  if (fromDb) {
    if (isVercel) return fromDb;
    // Dev: still merge FS for any pre-DB local attempts, but do not block on empty FS.
    try {
      const fromFs = await listAttemptsFromFs(options);
      if (!fromFs.length) return fromDb;
      const byId = new Map<string, StoredAttempt>();
      for (const a of fromFs) byId.set(a.id, a);
      for (const a of fromDb) byId.set(a.id, a); // Prisma wins
      return [...byId.values()].sort((a, b) =>
        a.startedAt < b.startedAt ? 1 : -1,
      );
    } catch {
      return fromDb;
    }
  }

  return listAttemptsFromFs(options);
}
