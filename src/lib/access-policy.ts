/**
 * Client-safe access policy helpers (no Prisma / Node builtins).
 * Server DB lookups live in `@/lib/access`.
 */

export type AccessPlan = "FREE" | "PAID" | "UNLIMITED";
export type AccessStatus = "ACTIVE" | "EXPIRING" | "EXPIRED" | "UNLIMITED";

/** Self-registered guest (VISITOR / FREE) access window. */
export const FREE_ACCESS_MS = 24 * 60 * 60 * 1000; // 24 hours
/** @deprecated Use FREE_ACCESS_MS — kept for call sites that expect a day count. */
export const FREE_ACCESS_DAYS = 1;

/** Show "expiring soon" when less than this remains (last 6h of a 24h trial). */
export const ACCESS_EXPIRING_WITHIN_MS = 6 * 60 * 60 * 1000;

export function freeAccessExpiry(from = new Date()): Date {
  return new Date(from.getTime() + FREE_ACCESS_MS);
}

export function accessStatus(
  plan: AccessPlan,
  expiresAt: Date | string | null,
  now = new Date(),
): AccessStatus {
  if (plan === "UNLIMITED") return "UNLIMITED";
  if (!expiresAt || new Date(expiresAt).getTime() <= now.getTime()) return "EXPIRED";
  return new Date(expiresAt).getTime() - now.getTime() <= ACCESS_EXPIRING_WITHIN_MS
    ? "EXPIRING"
    : "ACTIVE";
}

export function addCalendarMonths(base: Date, months: number): Date {
  const result = new Date(base);
  const day = result.getUTCDate();
  result.setUTCDate(1);
  result.setUTCMonth(result.getUTCMonth() + months);
  const lastDay = new Date(
    Date.UTC(result.getUTCFullYear(), result.getUTCMonth() + 1, 0),
  ).getUTCDate();
  result.setUTCDate(Math.min(day, lastDay));
  return result;
}
