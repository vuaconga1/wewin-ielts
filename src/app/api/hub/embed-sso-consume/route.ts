import { NextResponse } from "next/server";
import { createSession } from "@/lib/auth";
import {
  hubApiKeyOrNull,
  hubSsoUserId,
  verifyEmbedSsoToken,
} from "@/lib/hub/embed-sso-token";

export const runtime = "nodejs";

const NO_STORE = { "Cache-Control": "private, no-store" };
const PRODUCT = "ielts";
const ADMIN_LANDING = "/admin";

/**
 * Landing after SSO: honor `next` from the AdminPanel attempt bridge
 * (/api/sso/attempt) only when it is a same-origin relative path;
 * otherwise fall back to the admin landing. Guards open-redirect:
 * absolute URLs, protocol-relative `//host`, and backslashes are rejected.
 */
function resolveLanding(request: Request, fallback: string): string {
  const raw = new URL(request.url).searchParams.get("next")?.trim() ?? "";
  if (!raw || raw.length > 512 || raw.includes("\\")) return fallback;
  try {
    const base = new URL(request.url);
    const parsed = new URL(raw, base);
    if (parsed.origin !== base.origin) return fallback;
    return `${parsed.pathname}${parsed.search}${parsed.hash}`;
  } catch {
    return fallback;
  }
}

/**
 * Admin Panel iframe / new-tab SSO → IELTS admin.
 * Verifies short-lived hub token, sets wewin_session (ADMIN), redirects to /admin.
 */
export async function GET(request: Request) {
  const fail = new URL("/login?reason=admin", request.url);
  const key = hubApiKeyOrNull();
  if (!key) {
    return NextResponse.redirect(fail, { status: 302, headers: NO_STORE });
  }

  const url = new URL(request.url);
  const token = (url.searchParams.get("token") || "").trim();
  const product = (url.searchParams.get("product") || PRODUCT).trim();
  if (product !== PRODUCT) {
    return NextResponse.redirect(fail, { status: 302, headers: NO_STORE });
  }

  const parsed = verifyEmbedSsoToken(token, PRODUCT, key);
  if (!parsed) {
    return NextResponse.redirect(fail, { status: 302, headers: NO_STORE });
  }

  await createSession({
    id: hubSsoUserId(parsed.username),
    email: parsed.email,
    username: parsed.username,
    fullName: null,
    role: "ADMIN",
  });

  const target = new URL(resolveLanding(request, ADMIN_LANDING), request.url);
  return NextResponse.redirect(target.toString(), {
    status: 302,
    headers: NO_STORE,
  });
}
