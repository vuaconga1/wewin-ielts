import { hashPassword } from "@/lib/auth";
import { splitClassCodes, syncUserClassEnrollments } from "@/lib/classroom/enrollment";
import { prisma } from "@/lib/prisma";
import { joinClassCodes } from "./cohort";
import type { DriveRosterStudent, SyncDiff } from "./types";

export type ApplyResult = {
  created: number;
  updated: number;
  reactivated: number;
  inactivated: number;
  errors: string[];
};

async function syncEnrollmentsForCodes(userId: string, classCode: string | null) {
  const codes = splitClassCodes(classCode);
  const classrooms = codes.length
    ? await prisma.classroom.findMany({
        where: {
          OR: codes.map((code) => ({
            code: { equals: code, mode: "insensitive" as const },
          })),
        },
        select: { id: true, code: true },
      })
    : [];

  const desiredIds = new Set(classrooms.map((c) => c.id));

  // Remove enrollments for classrooms whose code we manage but user left
  const existing = await prisma.classEnrollment.findMany({
    where: { userId },
    select: {
      id: true,
      classroomId: true,
      classroom: { select: { code: true } },
    },
  });

  const toDelete = existing
    .filter((e) => {
      const code = e.classroom.code.trim().toUpperCase();
      if (!/^WW\d{5}$/i.test(code)) return false; // don't touch non-WW rooms
      return !desiredIds.has(e.classroomId);
    })
    .map((e) => e.id);

  if (toDelete.length) {
    await prisma.classEnrollment.deleteMany({
      where: { id: { in: toDelete } },
    });
  }

  await syncUserClassEnrollments({
    id: userId,
    role: "STUDENT",
    classCode,
  });
}

export async function applySyncDiff(input: {
  diff: SyncDiff;
  defaultPassword: string;
}): Promise<ApplyResult> {
  const passwordHash = await hashPassword(input.defaultPassword);
  const errors: string[] = [];
  let created = 0;
  let updated = 0;
  let reactivated = 0;
  let inactivated = 0;

  for (const s of input.diff.create) {
    try {
      const classCode = joinClassCodes(s.classCodes) || null;
      const user = await prisma.user.create({
        data: {
          username: s.maHv.trim().slice(0, 64),
          fullName: s.fullName.trim().slice(0, 120) || null,
          classCode,
          passwordHash,
          role: "STUDENT",
          accountStatus: "ACTIVE",
          email: null,
        },
        select: { id: true },
      });
      await syncEnrollmentsForCodes(user.id, classCode);
      created += 1;
    } catch (e) {
      errors.push(
        `create ${s.maHv}: ${e instanceof Error ? e.message : String(e)}`,
      );
    }
  }

  for (const s of input.diff.update) {
    try {
      const classCode = joinClassCodes(s.classCodes) || null;
      await prisma.user.update({
        where: { id: s.userId },
        data: {
          fullName: s.fullName.trim().slice(0, 120) || null,
          classCode,
          role: "STUDENT",
          accountStatus: "ACTIVE",
        },
      });
      await syncEnrollmentsForCodes(s.userId, classCode);
      updated += 1;
      if (s.reactivate) reactivated += 1;
    } catch (e) {
      errors.push(
        `update ${s.maHv}: ${e instanceof Error ? e.message : String(e)}`,
      );
    }
  }

  for (const s of input.diff.inactivate) {
    try {
      await prisma.$transaction([
        prisma.classEnrollment.deleteMany({ where: { userId: s.userId } }),
        prisma.user.update({
          where: { id: s.userId },
          data: {
            classCode: null,
            accountStatus: "INACTIVE",
          },
        }),
      ]);
      inactivated += 1;
    } catch (e) {
      errors.push(
        `inactive ${s.username}: ${e instanceof Error ? e.message : String(e)}`,
      );
    }
  }

  return { created, updated, reactivated, inactivated, errors };
}

export function rosterToJoined(
  s: DriveRosterStudent,
): { username: string; fullName: string; classCode: string } {
  return {
    username: s.maHv,
    fullName: s.fullName,
    classCode: joinClassCodes(s.classCodes),
  };
}
