import { splitClassCodes } from "@/lib/classroom/enrollment";
import {
  intersectsSyncedClasses,
  isDriveSyncCohortUsername,
  joinClassCodes,
} from "./cohort";
import type { DriveRosterStudent, SyncDiff } from "./types";

export type DbUserLean = {
  id: string;
  username: string;
  fullName: string | null;
  classCode: string | null;
  role: string;
  accountStatus: "ACTIVE" | "INACTIVE";
};

export function mergeRosterSeats(
  seats: Array<{ maHv: string; fullName: string; classCode: string }>,
): DriveRosterStudent[] {
  const by = new Map<string, DriveRosterStudent>();
  for (const s of seats) {
    const key = s.maHv.trim().toUpperCase();
    if (!key) continue;
    const existing = by.get(key);
    if (!existing) {
      by.set(key, {
        maHv: s.maHv.trim(),
        fullName: s.fullName.trim(),
        classCodes: [s.classCode],
      });
    } else {
      if (!existing.classCodes.includes(s.classCode)) {
        existing.classCodes.push(s.classCode);
      }
      if (s.fullName.trim().length > existing.fullName.length) {
        existing.fullName = s.fullName.trim();
      }
    }
  }
  for (const s of by.values()) {
    s.classCodes = [...new Set(s.classCodes.map((c) => c.toUpperCase()))].sort();
  }
  return [...by.values()];
}

export function buildSyncDiff(input: {
  roster: DriveRosterStudent[];
  users: DbUserLean[];
  syncedClassCodes: Set<string>;
}): SyncDiff {
  const { roster, users, syncedClassCodes } = input;
  const byUsername = new Map(
    users.map((u) => [u.username.trim().toUpperCase(), u]),
  );

  const create: SyncDiff["create"] = [];
  const update: SyncDiff["update"] = [];
  let unchanged = 0;
  const rosterKeys = new Set<string>();

  for (const s of roster) {
    const key = s.maHv.trim().toUpperCase();
    rosterKeys.add(key);
    const joined = joinClassCodes(s.classCodes);
    const existing = byUsername.get(key);
    if (!existing) {
      create.push(s);
      continue;
    }
    if (existing.role === "ADMIN" || existing.role === "TEACHER") {
      unchanged += 1;
      continue;
    }
    const sameName = (existing.fullName ?? "").trim() === s.fullName.trim();
    const sameClass =
      joinClassCodes(splitClassCodes(existing.classCode)) === joined;
    const needsReactivate = existing.accountStatus === "INACTIVE";
    if (sameName && sameClass && !needsReactivate) {
      unchanged += 1;
      continue;
    }
    update.push({
      ...s,
      userId: existing.id,
      reactivate: needsReactivate,
    });
  }

  const inactivate: SyncDiff["inactivate"] = [];
  for (const u of users) {
    if (u.role === "ADMIN" || u.role === "TEACHER") continue;
    if (!isDriveSyncCohortUsername(u.username)) continue;
    if (u.accountStatus === "INACTIVE") continue;
    if (u.role !== "STUDENT") continue;
    const key = u.username.trim().toUpperCase();
    if (rosterKeys.has(key)) continue;
    // Only offboard learners tied to classes we scanned this run (protects NTL-only, etc.)
    if (!intersectsSyncedClasses(u.classCode, syncedClassCodes)) continue;
    inactivate.push({
      userId: u.id,
      username: u.username,
      fullName: u.fullName,
    });
  }

  return { create, update, inactivate, unchanged };
}
