import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { prisma } from "@/lib/prisma";
import { applySyncDiff } from "./apply";
import { buildSyncDiff, mergeRosterSeats } from "./diff";
import {
  downloadClassWorkbookXlsx,
  listClassFilesFromFolders,
} from "./list-class-files";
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
  const started = Date.now();
  const dryRun = Boolean(options.dryRun);
  const folderIds = resolveSyncFolderIds(options.folderIds);
  const defaultPassword =
    options.defaultPassword?.trim() ||
    process.env.STUDENT_SYNC_DEFAULT_PASSWORD?.trim() ||
    "123";
  const errors: string[] = [];

  const files = await listClassFilesFromFolders(folderIds);
  const syncedClassCodes = new Set<string>();

  const seatRows: Array<{ maHv: string; fullName: string; classCode: string }> =
    [];

  const parsed = await mapPool(files, 3, async (file) => {
    try {
      const buf = await downloadClassWorkbookXlsx(file);
      const seats = parseDiemDanhXlsx(buf);
      syncedClassCodes.add(file.classCode);
      return seats.map((s) => ({
        maHv: s.maHv,
        fullName: s.fullName,
        classCode: file.classCode,
      }));
    } catch (e) {
      errors.push(
        `${file.classCode}: ${e instanceof Error ? e.message : String(e)}`,
      );
      return [] as Array<{ maHv: string; fullName: string; classCode: string }>;
    }
  });
  for (const rows of parsed) seatRows.push(...rows);

  // Never offboard against classes we failed to download (avoids mass false INACTIVE).
  if (errors.length && !dryRun) {
    return {
      ok: false,
      dryRun,
      folderIds,
      scannedFiles: files.length,
      syncedClassCodes: [...syncedClassCodes].sort(),
      uniqueRoster: mergeRosterSeats(seatRows).length,
      created: 0,
      updated: 0,
      reactivated: 0,
      inactivated: 0,
      unchanged: 0,
      skipped: 0,
      errors: [
        ...errors,
        "Aborted apply: one or more class workbooks failed to download.",
      ],
      durationMs: Date.now() - started,
    };
  }

  const roster = mergeRosterSeats(seatRows);

  const users = await prisma.user.findMany({
    select: {
      id: true,
      username: true,
      fullName: true,
      classCode: true,
      role: true,
      accountStatus: true,
    },
  });

  const diff = buildSyncDiff({
    roster,
    users,
    syncedClassCodes,
  });

  if (!dryRun && options.backupDir) {
    try {
      mkdirSync(options.backupDir, { recursive: true });
      const stamp = new Date().toISOString().replace(/[:.]/g, "-").slice(0, 19);
      writeFileSync(
        path.join(options.backupDir, `users-backup_pre-sync_${stamp}.json`),
        JSON.stringify(
          {
            exportedAt: new Date().toISOString(),
            users: users.map((u) => ({
              id: u.id,
              username: u.username,
              fullName: u.fullName,
              classCode: u.classCode,
              role: u.role,
              accountStatus: u.accountStatus,
            })),
          },
          null,
          2,
        ),
        "utf8",
      );
    } catch (e) {
      errors.push(
        `backup: ${e instanceof Error ? e.message : String(e)}`,
      );
    }
  }

  let created = 0;
  let updated = 0;
  let reactivated = 0;
  let inactivated = 0;

  if (dryRun) {
    created = diff.create.length;
    updated = diff.update.length;
    reactivated = diff.update.filter((u) => u.reactivate).length;
    inactivated = diff.inactivate.length;
  } else {
    const applied = await applySyncDiff({ diff, defaultPassword });
    created = applied.created;
    updated = applied.updated;
    reactivated = applied.reactivated;
    inactivated = applied.inactivated;
    errors.push(...applied.errors);
  }

  return {
    ok: errors.length === 0,
    dryRun,
    folderIds,
    scannedFiles: files.length,
    syncedClassCodes: [...syncedClassCodes].sort(),
    uniqueRoster: roster.length,
    created,
    updated,
    reactivated,
    inactivated,
    unchanged: diff.unchanged,
    skipped: 0,
    errors,
    durationMs: Date.now() - started,
  };
}
