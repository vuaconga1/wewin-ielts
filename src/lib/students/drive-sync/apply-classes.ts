import { syncClassroomFromClassCodes } from "@/lib/classroom/enrollment";
import { prisma } from "@/lib/prisma";
import type { ClassSyncPlan } from "./types";

/** Runs before the student diff so learners can be enrolled into brand-new classes. */
export async function openClasses(plan: ClassSyncPlan, now: Date): Promise<void> {
  await prisma.$transaction([
    prisma.classroom.createMany({
      data: plan.create.map((code) => ({ code, name: code, driveSyncedAt: now })),
      skipDuplicates: true,
    }),
    prisma.classroom.updateMany({
      where: { id: { in: plan.seen.map((c) => c.id) } },
      data: { driveSyncedAt: now },
    }),
    prisma.classroom.updateMany({
      where: { id: { in: plan.reopen.map((c) => c.id) } },
      data: { status: "ACTIVE", driveArchivedAt: null },
    }),
  ]);
}

/**
 * Runs after the student diff. "Unchanged" learners are skipped by that diff, so
 * this is what puts them into a class created in this run (or missed by a failed one).
 */
export async function fillScannedClasses(codes: string[]): Promise<number> {
  const rooms = await prisma.classroom.findMany({
    where: { code: { in: codes }, status: "ACTIVE" },
    select: { id: true },
  });
  let added = 0;
  for (const room of rooms) {
    added += (await syncClassroomFromClassCodes(room.id)).students;
  }
  return added;
}

/** Reversible: history stays, and the class reopens if its file comes back. */
export async function archiveClasses(plan: ClassSyncPlan, now: Date): Promise<void> {
  if (!plan.archive.length) return;
  await prisma.classroom.updateMany({
    where: { id: { in: plan.archive.map((c) => c.id) }, status: "ACTIVE" },
    data: { status: "ARCHIVED", driveArchivedAt: now },
  });
}
