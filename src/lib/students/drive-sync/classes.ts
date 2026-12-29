import type { ClassSyncPlan } from "./types";

export type DbClassroomLean = {
  id: string;
  code: string;
  status: "ACTIVE" | "ARCHIVED";
  /** Last time the class file was seen in a managed Drive folder. Null = never managed by Drive. */
  driveSyncedAt: Date | null;
  /** Set only when this job archived the class (a manual archive leaves it null). */
  driveArchivedAt: Date | null;
};

/** Above this share of managed classes vanishing at once, assume Drive is at fault. */
export const MAX_VANISHED_CLASS_RATIO = 0.35;
export const MIN_VANISHED_CLASS_LIMIT = 5;
/** Same idea for learners locked in a single run. */
export const MAX_INACTIVATE_RATIO = 0.15;
export const MIN_INACTIVATE_LIMIT = 30;

const normalize = (code: string) => code.trim().toUpperCase();

/**
 * Decide which classrooms to create / reopen / archive so the web matches Drive.
 * Classes never seen in the managed folders (NTL, TEST, hand-made rooms) are left alone.
 */
export function planClassSync(input: {
  classrooms: DbClassroomLean[];
  scannedCodes: Set<string>;
  /** Classes with a scheduled/live session still ahead: do not archive under them. */
  upcomingCodes: Set<string>;
}): ClassSyncPlan {
  const { classrooms, scannedCodes, upcomingCodes } = input;
  const existing = new Map(classrooms.map((c) => [normalize(c.code), c]));

  const plan: ClassSyncPlan = {
    create: [],
    seen: [],
    reopen: [],
    archive: [],
    held: [],
    gone: [],
    managedActive: 0,
  };

  for (const code of [...scannedCodes].map(normalize).sort()) {
    const room = existing.get(code);
    if (!room) {
      plan.create.push(code);
      continue;
    }
    plan.seen.push({ id: room.id, code });
    // Reopen only what this job archived; a manual archive is the admin's call.
    if (room.status === "ARCHIVED" && room.driveArchivedAt) {
      plan.reopen.push({ id: room.id, code });
    }
  }

  for (const room of classrooms) {
    if (!room.driveSyncedAt) continue;
    const code = normalize(room.code);
    const active = room.status === "ACTIVE";
    // Active + driveArchivedAt = an admin reopened it by hand after we archived it.
    const keptByAdmin = active && room.driveArchivedAt !== null;
    if (active && !keptByAdmin) plan.managedActive += 1;
    if (scannedCodes.has(code)) continue;
    if (keptByAdmin) {
      plan.held.push(code);
    } else if (active && upcomingCodes.has(code)) {
      plan.held.push(code);
    } else {
      if (active) plan.archive.push({ id: room.id, code });
      plan.gone.push(code);
    }
  }
  return plan;
}

export function tooManyVanished(plan: ClassSyncPlan): boolean {
  const limit = Math.max(
    MIN_VANISHED_CLASS_LIMIT,
    Math.floor(plan.managedActive * MAX_VANISHED_CLASS_RATIO),
  );
  return plan.archive.length > limit;
}

export function tooManyInactivated(inactivate: number, rosterSize: number): boolean {
  const limit = Math.max(
    MIN_INACTIVATE_LIMIT,
    Math.floor(rosterSize * MAX_INACTIVATE_RATIO),
  );
  return inactivate > limit;
}

/**
 * A sheet that yields nobody while the class still has learners is more likely
 * broken (renamed tab, #REF!) than empty, so its learners must not be locked.
 * Exception: a valid empty sheet whose learners mostly sit in other classes was
 * emptied on purpose (the class was merged into, or replaced by, another one).
 */
export function isSuspiciousEmptySheet(input: {
  seats: number;
  structureOk: boolean;
  brokenRows: number;
  activeStudentsInDb: number;
  /** How many of those learners are listed in another class this run. */
  foundElsewhere: number;
}): boolean {
  const { activeStudentsInDb, foundElsewhere } = input;
  if (input.seats > 0 || activeStudentsInDb === 0) return false;
  if (!input.structureOk || input.brokenRows > 0) return true;
  return (
    activeStudentsInDb - foundElsewhere >= 3 &&
    foundElsewhere < activeStudentsInDb / 2
  );
}
