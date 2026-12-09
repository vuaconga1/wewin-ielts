import { NextResponse } from "next/server";
import { canAccessAdmin, getSessionUser } from "@/lib/auth";
import { hasHubBearer } from "@/lib/hub/bearer";
import { listHubRoster } from "@/lib/hub/roster";
import { hubRosterQuerySchema } from "@/lib/hub/roster-query";

export const runtime = "nodejs";

const NO_STORE = {
  "Cache-Control": "private, max-age=60",
};

/**
 * Campus roster for elearning / gameslib (no passwords).
 * Auth: Bearer WEWIN_HUB_API_KEY or admin session.
 */
export async function GET(request: Request) {
  const bearerOk = hasHubBearer(request);
  if (!bearerOk) {
    const user = await getSessionUser();
    if (!user) {
      return NextResponse.json(
        { code: "LOGIN_REQUIRED" },
        { status: 401, headers: NO_STORE },
      );
    }
    if (!canAccessAdmin(user)) {
      return NextResponse.json(
        { code: "ADMIN_REQUIRED" },
        { status: 403, headers: NO_STORE },
      );
    }
  }

  const url = new URL(request.url);
  const raw = Object.fromEntries(url.searchParams.entries());
  const parsed = hubRosterQuerySchema.safeParse(raw);
  if (!parsed.success) {
    return NextResponse.json(
      { code: "INVALID_INPUT", error: "Invalid query" },
      { status: 400, headers: NO_STORE },
    );
  }

  try {
    const result = await listHubRoster(parsed.data);
    return NextResponse.json(result, { headers: NO_STORE });
  } catch (error) {
    console.error("[hub/roster]", error);
    return NextResponse.json(
      { code: "SERVER_ERROR" },
      { status: 500, headers: NO_STORE },
    );
  }
}
