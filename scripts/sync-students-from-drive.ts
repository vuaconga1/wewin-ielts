/**
 * Sync classes and student accounts from Drive DiemDanh (Active + XVNT).
 *
 *   npx tsx scripts/sync-students-from-drive.ts --dry-run
 *   npx tsx scripts/sync-students-from-drive.ts --apply
 *   npx tsx scripts/sync-students-from-drive.ts --apply --classes-only
 *   npx tsx scripts/sync-students-from-drive.ts --apply --allow-mass-change
 */
import path from "node:path";
import { runStudentDriveSync } from "../src/lib/students/drive-sync";
import { prisma } from "../src/lib/prisma";

async function main() {
  const dryRun = !process.argv.includes("--apply");
  const report = await runStudentDriveSync({
    folderIds: [],
    dryRun,
    classesOnly: process.argv.includes("--classes-only"),
    allowMassChange: process.argv.includes("--allow-mass-change"),
    backupDir: path.join(process.cwd(), "tmp", "db-backups"),
  });
  console.log(JSON.stringify(report, null, 2));
  if (!report.ok) process.exitCode = 1;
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
