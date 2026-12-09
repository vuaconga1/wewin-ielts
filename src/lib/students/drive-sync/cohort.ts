import { splitClassCodes } from "@/lib/classroom/enrollment";

/** Usernames managed by Drive student sync (case-insensitive checks elsewhere). */
export function isDriveSyncCohortUsername(username: string): boolean {
  const u = username.trim();
  if (u.length < 3 || u.length > 64) return false;
  if (/wewin/i.test(u) && /(hv|kh)/i.test(u)) return true;
  if (/^(ST|NTL|PVT|DTH)-\d+/i.test(u)) return true;
  return false;
}

export function classCodeFromFileName(fileName: string): string | null {
  const m = fileName.match(/WW\d{5}/i);
  return m ? m[0].toUpperCase() : null;
}

export function joinClassCodes(codes: Iterable<string>): string {
  return [...new Set([...codes].map((c) => c.trim().toUpperCase()).filter(Boolean))]
    .sort()
    .join(", ");
}

export function intersectsSyncedClasses(
  userClassCode: string | null | undefined,
  syncedClassCodes: Set<string>,
): boolean {
  const codes = splitClassCodes(userClassCode);
  return codes.some((c) => syncedClassCodes.has(c));
}
