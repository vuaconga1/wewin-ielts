import type { drive_v3 } from "googleapis";
import {
  getDriveClient,
  getDriveCredentialsStatus,
  listDriveChildren,
  type DriveListedFile,
} from "@/lib/google-drive/client";
import { classCodeFromFileName } from "./cohort";
import { knownClassFilesAsDriveClassFiles } from "./known-class-files";
import type { DriveClassFile } from "./types";

const GOOGLE_SHEET = "application/vnd.google-apps.spreadsheet";
const XLSX_MIME =
  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";

function isClassWorkbook(file: DriveListedFile): boolean {
  if (file.isFolder) return false;
  const nameOk = /CLASS__WW\d{5}/i.test(file.name) || /WW\d{5}/i.test(file.name);
  const mimeOk =
    file.mimeType === GOOGLE_SHEET ||
    file.mimeType === XLSX_MIME ||
    /\.xlsx$/i.test(file.name);
  return nameOk && mimeOk;
}

async function collectFromFolder(
  drive: drive_v3.Drive,
  folderId: string,
  out: Map<string, DriveClassFile>,
): Promise<number> {
  let found = 0;
  const children = await listDriveChildren(drive, folderId);
  for (const child of children) {
    if (child.isFolder) {
      // Recurse one level (e.g. XVNT under Active) — avoid deep trees
      const nested = await listDriveChildren(drive, child.id);
      for (const n of nested) {
        if (!isClassWorkbook(n)) continue;
        const classCode = classCodeFromFileName(n.name);
        if (!classCode) continue;
        out.set(n.id, { id: n.id, fileName: n.name, classCode });
        found += 1;
      }
      continue;
    }
    if (!isClassWorkbook(child)) continue;
    const classCode = classCodeFromFileName(child.name);
    if (!classCode) continue;
    out.set(child.id, {
      id: child.id,
      fileName: child.name,
      classCode,
    });
    found += 1;
  }
  return found;
}

export async function listClassFilesFromFolders(
  folderIds: string[],
): Promise<{
  files: DriveClassFile[];
  emptyFolderIds: string[];
  /** False for the built-in fallback list, which cannot show that a class left Drive. */
  complete: boolean;
}> {
  if (!getDriveCredentialsStatus().configured) {
    // Public sheets export works without SA; folder listing does not.
    return {
      files: knownClassFilesAsDriveClassFiles(),
      emptyFolderIds: [],
      complete: false,
    };
  }
  const drive = await getDriveClient();
  const map = new Map<string, DriveClassFile>();
  const emptyFolderIds: string[] = [];
  for (const folderId of folderIds) {
    const id = folderId.trim();
    if (!id) continue;
    // Drive answers "no files" (not an error) when access to a folder is lost.
    const found = await collectFromFolder(drive, id, map);
    if (!found) emptyFolderIds.push(id);
  }
  const files = [...map.values()].sort((a, b) =>
    a.classCode.localeCompare(b.classCode),
  );
  return { files, emptyFolderIds, complete: true };
}

async function downloadClassWorkbookPublic(file: DriveClassFile): Promise<Buffer> {
  const url = `https://docs.google.com/spreadsheets/d/${file.id}/export?format=xlsx`;
  let lastErr: unknown;
  for (let attempt = 1; attempt <= 4; attempt++) {
    try {
      const res = await fetch(url);
      if (!res.ok) {
        throw new Error(`public export HTTP ${res.status} for ${file.classCode}`);
      }
      const buf = Buffer.from(await res.arrayBuffer());
      if (buf.length < 1000) {
        throw new Error(`public export too small for ${file.classCode}`);
      }
      return buf;
    } catch (e) {
      lastErr = e;
      await new Promise((r) => setTimeout(r, 400 * attempt));
    }
  }
  throw lastErr instanceof Error
    ? lastErr
    : new Error(`public export failed for ${file.classCode}`);
}

/** Export Google Sheet / download xlsx as buffer. */
export async function downloadClassWorkbookXlsx(
  file: DriveClassFile,
): Promise<Buffer> {
  if (!getDriveCredentialsStatus().configured) {
    return downloadClassWorkbookPublic(file);
  }
  const drive = await getDriveClient();
  const meta = await drive.files.get({
    fileId: file.id,
    fields: "id, name, mimeType",
    supportsAllDrives: true,
  });
  const mime = meta.data.mimeType ?? "";

  if (mime === GOOGLE_SHEET) {
    const res = await drive.files.export(
      {
        fileId: file.id,
        mimeType: XLSX_MIME,
      },
      { responseType: "arraybuffer" },
    );
    return Buffer.from(res.data as ArrayBuffer);
  }

  const res = await drive.files.get(
    { fileId: file.id, alt: "media", supportsAllDrives: true },
    { responseType: "arraybuffer" },
  );
  return Buffer.from(res.data as ArrayBuffer);
}
