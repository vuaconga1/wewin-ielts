import { timingSafeEqual } from "node:crypto";

/** Shared Hub machine auth: Authorization Bearer WEWIN_HUB_API_KEY (≥16). */
export function hasHubBearer(request: Request): boolean {
  const key = process.env.WEWIN_HUB_API_KEY?.trim();
  if (!key || key.length < 16) return false;
  const header = request.headers.get("authorization")?.trim() ?? "";
  if (!header.toLowerCase().startsWith("bearer ")) return false;
  const token = header.slice(7).trim();
  const a = Buffer.from(token);
  const b = Buffer.from(key);
  if (a.length !== b.length) return false;
  try {
    return timingSafeEqual(a, b);
  } catch {
    return false;
  }
}
