/**
 * Backup User (+ ClassEnrollment lean) from Neon to timestamped JSON.
 * Usage: npx tsx scripts/backup-users.ts
 */
import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { prisma } from "../src/lib/prisma";

async function main() {
  const stamp = new Date()
    .toISOString()
    .replace(/[:.]/g, "-")
    .replace("T", "_")
    .slice(0, 19);
  const outDir = path.join(process.cwd(), "tmp", "db-backups");
  mkdirSync(outDir, { recursive: true });

  const users = await prisma.user.findMany({
    orderBy: { createdAt: "asc" },
    select: {
      id: true,
      email: true,
      username: true,
      fullName: true,
      classCode: true,
      role: true,
      accessPlan: true,
      accessStartsAt: true,
      accessExpiresAt: true,
      accountStatus: true,
      createdAt: true,
      updatedAt: true,
      // never dump passwordHash plaintext path — keep hash for restore only
      passwordHash: true,
    },
  });

  let enrollments: Array<{
    id: string;
    userId: string;
    classroomId: string;
    createdAt: Date;
  }> = [];
  try {
    enrollments = await prisma.classEnrollment.findMany({
      select: {
        id: true,
        userId: true,
        classroomId: true,
        createdAt: true,
      },
    });
  } catch {
    // model name may differ — optional
  }

  const payload = {
    exportedAt: new Date().toISOString(),
    source: "neon",
    counts: {
      users: users.length,
      enrollments: enrollments.length,
      byRole: users.reduce(
        (acc, u) => {
          acc[u.role] = (acc[u.role] ?? 0) + 1;
          return acc;
        },
        {} as Record<string, number>,
      ),
    },
    users,
    enrollments,
  };

  const outPath = path.join(outDir, `users-backup_${stamp}.json`);
  writeFileSync(outPath, JSON.stringify(payload, null, 2), "utf8");

  // Also write a stable "latest" pointer (overwrite)
  writeFileSync(
    path.join(outDir, "users-backup_latest.json"),
    JSON.stringify(payload, null, 2),
    "utf8",
  );

  console.log(`Backup OK: ${outPath}`);
  console.log(`Users: ${users.length}; enrollments: ${enrollments.length}`);
  console.log(`byRole: ${JSON.stringify(payload.counts.byRole)}`);
  await prisma.$disconnect();
}

main().catch(async (e) => {
  console.error(e);
  try {
    await prisma.$disconnect();
  } catch {
    /* ignore */
  }
  process.exit(1);
});
