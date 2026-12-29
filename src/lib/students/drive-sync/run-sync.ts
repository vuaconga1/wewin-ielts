import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { splitClassCodes } from "@/lib/classroom/enrollment";
import { prisma } from "@/lib/prisma";
import { applySyncDiff } from "./apply";
import { archiveClasses, fillScannedClasses, openClasses } from "./apply-classes";
import {
  isSuspiciousEmptySheet,
  planClassSync,
  tooManyInactivated,
  tooManyVanished,
} from "./classes";
import { buildSyncDiff, mergeRosterSeats } from "./diff";
import {
  downloadClassWorkbookXlsx,
  listClassFilesFromFolders,
} from "./list-class-files";
import { acquireSyncLock } from "./lock";
import { parseDiemDanhXlsx } from "./parse-diemdanh";
import type { RunSyncOptions, SyncReport } from "./types";

const DEFAULT_FOLDERS = [
  "1OrcBkqX9NsCe4fEOZhnDiLvMqsx9XMAK", // Active
  "1-LvH6W3__YXUdmQ3bystay1hvwJ09WIf", // XVNT
];

export function resolveSyncFolderIds(override?: string[]): string[] {
  if (override?.length) return override.map((s) => s.trim()).filter(Boolean);
  const env = process.env.STUDENT_SYNC_DRIVE_FOLDER_IDS?.trim();
  if (env) {
    return env
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);
  }
  return [...DEFAULT_FOLDERS];
}

async function mapPool<T, R>(
  items: T[],
  concurrency: number,
  fn: (item: T, index: number) => Promise<R>,
): Promise<R[]> {
  const results: R[] = new Array(items.length);
  let next = 0;
  async function worker() {
    while (true) {
      const i = next++;
      if (i >= items.length) return;
      results[i] = await fn(items[i]!, i);
    }
  }
  const n = Math.min(concurrency, Math.max(1, items.length));
  await Promise.all(Array.from({ length: n }, () => worker()));
  return results;
}

export async function runStudentDriveSync(
  options: RunSyncOptions,
): Promise<SyncReport> {
  if (options.dryRun) return runSync(options);
  const release = acquireSyncLock();
  if (!release) throw new Error("Another student sync is already running.");
  try {
    const report = await runSync(options);
    await recordSyncAudit(report);
    return report;
  } finally {
    release();
  }
}

async function runSync(options: RunSyncOptions): Promise<SyncReport> {
  const started = Date.now();
  const now = new Date(started);
  const dryRun = Boolean(options.dryRun);
  const folderIds = resolveSyncFolderIds(options.folderIds);
  const defaultPassword =
    options.defaultPassword?.trim() ||
    process.env.STUDENT_SYNC_DEFAULT_PASSWORD?.trim() ||
    "123";

  const report: SyncReport = {
    ok: true,
    dryRun,
    classesOnly: Boolean(options.classesOnly),
    folderIds,
    scannedFiles: 0,
    syncedClassCodes: [],
    uniqueRoster: 0,
    classesCreated: [],
    classesReopened: [],
    classesArchived: [],
    created: 0,
    updated: 0,
    moved: [],
    reactivated: 0,
    inactivated: 0,
    inactivatedUsernames: [],
    enrollmentsFilled: 0,
    unchanged: 0,
    skipped: 0,
    warnings: [],
    errors: [],
    durationMs: 0,
  };
  const { errors, warnings } = report;
  const finish = () => {
    report.ok = errors.length === 0;
    report.durationMs = Date.now() - started;
    return report;
  };

  const { files, emptyFolderIds, complete } =
    await listClassFilesFromFolders(folderIds);
  report.scannedFiles = files.length;
  if (!options.allowMassChange) {
    for (const id of emptyFolderIds) {
      errors.push(`Drive folder ${id} returned no class files (lost access?).`);
    }
  }

  const parsed = await mapPool(files, 3, async (file) => {
    try {
      const sheet = parseDiemDanhXlsx(await downloadClassWorkbookXlsx(file));
      return { classCode: file.classCode, ...sheet };
    } catch (e) {
      errors.push(
        `${file.classCode}: ${e instanceof Error ? e.message : String(e)}`,
      );
      return null;
    }
  });
  const sheets = parsed.filter((s) => s !== null);
  const scannedCodes = new Set(sheets.map((s) => s.classCode));
  const roster = mergeRosterSeats(
    sheets.flatMap((s) =>
      s.seats.map((seat) => ({ ...seat, classCode: s.classCode })),
    ),
  );
  report.syncedClassCodes = [...scannedCodes].sort();
  report.uniqueRoster = roster.length;

  // Never change data from a partial read (avoids mass false INACTIVE).
  if (errors.length && !dryRun) {
    errors.push("Aborted apply: Drive could not be read completely.");
    return finish();
  }

  const [users, classrooms] = await Promise.all([
    prisma.user.findMany({
      select: {
        id: true,
        username: true,
        fullName: true,
        classCode: true,
        role: true,
        accountStatus: true,
      },
    }),
    prisma.classroom.findMany({
      select: {
        id: true,
        code: true,
        name: true,
        status: true,
        driveSyncedAt: true,
        driveArchivedAt: true,
      },
    }),
  ]);

  const leftDrive = classrooms.filter(
    (c) => c.driveSyncedAt && !scannedCodes.has(c.code.trim().toUpperCase()),
  );
  const upcoming = leftDrive.length
    ? await prisma.liveSession.findMany({
        where: {
          classroomId: { in: leftDrive.map((c) => c.id) },
          status: { in: ["SCHEDULED", "LIVE"] },
          scheduledStart: { gte: now },
        },
        select: { classroom: { select: { code: true } } },
      })
    : [];
  const plan = planClassSync({
    classrooms,
    scannedCodes,
    upcomingCodes: new Set(
      upcoming.map((s) => s.classroom.code.trim().toUpperCase()),
    ),
  });
  if (!complete) {
    // The fallback list cannot tell "left Drive" from "not in the list".
    plan.held.push(...plan.gone);
    plan.gone = [];
    plan.archive = [];
    warnings.push("No Drive credentials: using the built-in class list.");
  }
  if (plan.held.length) {
    warnings.push(
      `File left Drive but class kept open (upcoming session or reopened by admin): ${plan.held.join(", ")}`,
    );
  }

  const rosterKeys = new Set(roster.map((s) => s.maHv.trim().toUpperCase()));
  const activeByCode = new Map<string, number>();
  const elsewhereByCode = new Map<string, number>();
  for (const u of users) {
    if (u.role !== "STUDENT" || u.accountStatus !== "ACTIVE") continue;
    for (const code of splitClassCodes(u.classCode)) {
      activeByCode.set(code, (activeByCode.get(code) ?? 0) + 1);
      if (rosterKeys.has(u.username.trim().toUpperCase())) {
        elsewhereByCode.set(code, (elsewhereByCode.get(code) ?? 0) + 1);
      }
    }
  }
  const seatsByCode = new Map<string, number>();
  for (const s of sheets) {
    seatsByCode.set(s.classCode, (seatsByCode.get(s.classCode) ?? 0) + s.seats.length);
  }
  const protectedCodes = new Set(plan.held);
  for (const s of sheets) {
    if (
      isSuspiciousEmptySheet({
        seats: seatsByCode.get(s.classCode) ?? 0,
        structureOk: s.structureOk,
        brokenRows: s.brokenRows,
        activeStudentsInDb: activeByCode.get(s.classCode) ?? 0,
        foundElsewhere: elsewhereByCode.get(s.classCode) ?? 0,
      })
    ) {
      protectedCodes.add(s.classCode);
      warnings.push(
        `${s.classCode}: DiemDanh is empty or broken but the class has learners; kept them unchanged.`,
      );
    }
  }

  const diff = options.classesOnly
    ? { create: [], update: [], inactivate: [], moved: [], unchanged: 0 }
    : buildSyncDiff({
        roster,
        users,
        syncedClassCodes: new Set([...scannedCodes, ...plan.gone]),
        protectedClassCodes: protectedCodes,
      });
  if (options.classesOnly) plan.archive = [];

  report.classesCreated = plan.create;
  report.classesReopened = plan.reopen.map((c) => c.code);
  report.classesArchived = plan.archive.map((c) => c.code);
  report.created = diff.create.length;
  report.updated = diff.update.length;
  report.moved = diff.moved;
  report.reactivated = diff.update.filter((u) => u.reactivate).length;
  report.inactivated = diff.inactivate.length;
  report.inactivatedUsernames = diff.inactivate.map((u) => u.username);
  report.unchanged = diff.unchanged;

  if (!options.allowMassChange) {
    if (tooManyVanished(plan)) {
      errors.push(
        `Safety stop: ${plan.archive.length} of ${plan.managedActive} classes left Drive at once. Check the folders, then rerun with --allow-mass-change if this is intended.`,
      );
    }
    if (tooManyInactivated(diff.inactivate.length, roster.length)) {
      errors.push(
        `Safety stop: ${diff.inactivate.length} learners would be locked. Check the sheets, then rerun with --allow-mass-change if this is intended.`,
      );
    }
  }
  if (dryRun) return finish();
  if (errors.length) {
    resetApplied(report);
    return finish();
  }

  if (options.backupDir) {
    try {
      const enrollments = await prisma.classEnrollment.findMany({
        select: { id: true, classroomId: true, userId: true, status: true },
      });
      mkdirSync(options.backupDir, { recursive: true });
      const stamp = now.toISOString().replace(/[:.]/g, "-").slice(0, 19);
      writeFileSync(
        path.join(options.backupDir, `users-backup_pre-sync_${stamp}.json`),
        JSON.stringify({
          exportedAt: now.toISOString(),
          users,
          classrooms,
          enrollments,
        }),
        "utf8",
      );
    } catch (e) {
      errors.push(
        `Aborted apply: backup failed: ${e instanceof Error ? e.message : String(e)}`,
      );
      resetApplied(report);
      return finish();
    }
  }

  // Classes first, so new and moved learners can be enrolled into them.
  await openClasses(plan, now);
  const applied = await applySyncDiff({ diff, defaultPassword });
  report.created = applied.created;
  report.updated = applied.updated;
  report.reactivated = applied.reactivated;
  report.inactivated = applied.inactivated;
  errors.push(...applied.errors);
  report.enrollmentsFilled = await fillScannedClasses(report.syncedClassCodes);
  await archiveClasses(plan, now);
  return finish();
}

/** Nothing was written: the report must not claim planned changes as done. */
function resetApplied(report: SyncReport): void {
  report.classesCreated = [];
  report.classesReopened = [];
  report.classesArchived = [];
  report.moved = [];
  report.inactivatedUsernames = [];
  report.created = 0;
  report.updated = 0;
  report.reactivated = 0;
  report.inactivated = 0;
}

async function recordSyncAudit(report: SyncReport): Promise<void> {
  try {
    await prisma.auditLog.create({
      data: {
        // No userId: it references a real user and the job has none.
        username: "cron:student-drive-sync",
        role: "ADMIN",
        action: "STUDENT_DRIVE_SYNC",
        metadata: {
          ok: report.ok,
          scannedFiles: report.scannedFiles,
          uniqueRoster: report.uniqueRoster,
          classesCreated: report.classesCreated.length,
          classesReopened: report.classesReopened.length,
          classesArchived: report.classesArchived.length,
          created: report.created,
          updated: report.updated,
          moved: report.moved.length,
          reactivated: report.reactivated,
          inactivated: report.inactivated,
          warnings: report.warnings.length,
          errors: report.errors.length,
          durationMs: report.durationMs,
        },
      },
    });
  } catch (e) {
    console.error("[student-drive-sync] audit failed", e);
  }
}
