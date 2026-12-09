import { NextResponse } from "next/server";
import { z } from "zod";
import { recordAuditEvent } from "@/lib/audit-log";
import { parseJsonBody } from "@/lib/validation/http";
import {
  resolveSyncFolderIds,
  runStudentDriveSync,
} from "@/lib/students/drive-sync";

export const runtime = "nodejs";
/** Optional on VPS (curl localhost). Primary schedule = crontab + CLI. */
export const maxDuration = 300;

const bodySchema = z
  .object({
    dryRun: z.boolean().optional(),
    folderIds: z.array(z.string().min(5).max(128)).max(20).optional(),
  })
  .strict();

function unauthorized() {
  return NextResponse.json(
    { code: "UNAUTHORIZED", error: "Invalid cron secret" },
    { status: 401 },
  );
}

function assertCronAuth(request: Request): boolean {
  const secret = process.env.CRON_SECRET?.trim();
  if (!secret || secret.length < 16) return false;
  const header = request.headers.get("authorization")?.trim() ?? "";
  return header === `Bearer ${secret}`;
}

async function handle(request: Request) {
  if (!assertCronAuth(request)) return unauthorized();

  const url = new URL(request.url);
  let dryRun = url.searchParams.get("dryRun") === "1";
  let folderIds: string[] | undefined;

  if (request.method === "POST") {
    const raw = await request.json().catch(() => null);
    if (raw != null) {
      const parsed = parseJsonBody(bodySchema, raw);
      if (!parsed.ok) return parsed.response;
      if (parsed.data.dryRun != null) dryRun = parsed.data.dryRun;
      if (parsed.data.folderIds?.length) folderIds = parsed.data.folderIds;
    }
  }

  try {
    const report = await runStudentDriveSync({
      folderIds: resolveSyncFolderIds(folderIds),
      dryRun,
      backupDir: dryRun ? undefined : "/tmp/wewin-data/db-backups",
    });

    await recordAuditEvent({
      actor: {
        id: "cron",
        username: "cron:student-drive-sync",
        fullName: null,
        role: "ADMIN",
      },
      action: "STUDENT_DRIVE_SYNC",
      request,
      metadata: {
        dryRun: report.dryRun,
        scannedFiles: report.scannedFiles,
        uniqueRoster: report.uniqueRoster,
        created: report.created,
        updated: report.updated,
        reactivated: report.reactivated,
        inactivated: report.inactivated,
        errors: report.errors.length,
        durationMs: report.durationMs,
      },
    }).catch(() => undefined);

    return NextResponse.json(report, {
      status: report.ok ? 200 : 207,
      headers: { "Cache-Control": "private, no-store" },
    });
  } catch (e) {
    console.error("[cron/sync-students-from-drive]", e);
    return NextResponse.json(
      {
        code: "SERVER_ERROR",
        error: e instanceof Error ? e.message : "Sync failed",
      },
      { status: 500 },
    );
  }
}

export async function GET(request: Request) {
  return handle(request);
}

export async function POST(request: Request) {
  return handle(request);
}
