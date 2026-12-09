import "server-only";

import { splitClassCodes } from "@/lib/classroom/enrollment";
import type { HubRosterQuery } from "@/lib/hub/roster-query";
import { prisma } from "@/lib/prisma";
import { isDriveSyncCohortUsername } from "@/lib/students/drive-sync/cohort";

export type HubRosterStudent = {
  username: string;
  fullName: string | null;
  classCodes: string[];
  accountStatus: "ACTIVE" | "INACTIVE";
  updatedAt: string;
};

export type HubRosterResult = {
  students: HubRosterStudent[];
  nextCursor: string | null;
  count: number;
};

function parseSince(raw?: string): Date | null {
  if (!raw?.trim()) return null;
  const d = new Date(raw);
  return Number.isNaN(d.getTime()) ? null : d;
}

/**
 * Lean campus roster for sibling products (elearning / gameslib).
 * No password hashes. Keyed by username = mã HV.
 */
export async function listHubRoster(
  query: HubRosterQuery,
): Promise<HubRosterResult> {
  const take = query.take ?? 500;
  const since = parseSince(query.since);
  const classFilter = query.classCode?.trim().toUpperCase();

  const where: Record<string, unknown> = {
    role: "STUDENT",
  };

  if (query.status === "ACTIVE" || query.status === "INACTIVE") {
    where.accountStatus = query.status;
  }

  if (query.username?.trim()) {
    where.username = {
      equals: query.username.trim(),
      mode: "insensitive",
    };
  } else if (query.cursor?.trim()) {
    where.username = { gt: query.cursor.trim() };
  }

  if (since) {
    where.updatedAt = { gte: since };
  }

  if (classFilter) {
    where.classCode = { contains: classFilter, mode: "insensitive" };
  }

  // Over-fetch then filter cohort / exact class in memory
  const fetchTake = Math.min(Math.max(take * 4, take), 2000);

  const rows = await prisma.user.findMany({
    where,
    select: {
      username: true,
      fullName: true,
      classCode: true,
      accountStatus: true,
      updatedAt: true,
    },
    orderBy: { username: "asc" },
    take: fetchTake + 1,
  });

  const dbHasMore = rows.length > fetchTake;
  const scan = dbHasMore ? rows.slice(0, fetchTake) : rows;

  const students: HubRosterStudent[] = [];
  for (const row of scan) {
    if (!isDriveSyncCohortUsername(row.username)) continue;
    const allCodes = splitClassCodes(row.classCode);
    if (classFilter && !allCodes.includes(classFilter)) continue;
    students.push({
      username: row.username,
      fullName: row.fullName,
      classCodes: allCodes,
      accountStatus: row.accountStatus,
      updatedAt: row.updatedAt.toISOString(),
    });
    if (students.length > take) break;
  }

  const page = students.slice(0, take);
  const hasMore = students.length > take || dbHasMore;

  return {
    students: page,
    nextCursor: hasMore ? (page[page.length - 1]?.username ?? null) : null,
    count: page.length,
  };
}
