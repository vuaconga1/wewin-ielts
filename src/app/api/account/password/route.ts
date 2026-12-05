import { NextResponse } from "next/server";
import { AuthError, changeOwnPassword, getSessionUser } from "@/lib/auth";
import { recordAuditEvent } from "@/lib/audit-log";
import {
  consumeRateLimit,
  requestClientIp,
} from "@/lib/classroom/rate-limit";
import { changePasswordBodySchema } from "@/lib/validation/auth";
import { parseJsonBody } from "@/lib/validation/http";

export const runtime = "nodejs";

/**
 * POST /api/account/password
 * Body: { currentPassword, newPassword, confirmPassword }
 */
export async function POST(request: Request) {
  try {
    const user = await getSessionUser();
    if (!user) {
      return NextResponse.json(
        { code: "LOGIN_REQUIRED", error: "Cần đăng nhập" },
        { status: 401, headers: { "Cache-Control": "private, no-store" } },
      );
    }

    const raw = await request.json().catch(() => null);
    const parsed = parseJsonBody(changePasswordBodySchema, raw);
    if (!parsed.ok) return parsed.response;

    try {
      const limit = await consumeRateLimit({
        scope: "account-password",
        identity: `${user.id}:${requestClientIp(request)}`,
        limit: 8,
        windowSeconds: 15 * 60,
      });
      if (!limit.allowed) {
        return NextResponse.json(
          {
            code: "RATE_LIMITED",
            error: "Thử đổi mật khẩu quá nhiều lần. Đợi rồi thử lại.",
          },
          {
            status: 429,
            headers: {
              "Cache-Control": "private, no-store",
              "Retry-After": String(limit.retryAfterSeconds),
            },
          },
        );
      }
    } catch (rateError) {
      console.error("[account/password] rate-limit", rateError);
    }

    await changeOwnPassword(
      user.id,
      parsed.data.currentPassword,
      parsed.data.newPassword,
    );

    await recordAuditEvent({
      actor: user,
      action: "USER_PASSWORD_CHANGE",
      request,
    });

    return NextResponse.json(
      { ok: true },
      { headers: { "Cache-Control": "private, no-store" } },
    );
  } catch (e) {
    if (e instanceof AuthError) {
      const status = e.code === "CURRENT_PASSWORD_WRONG" ? 400 : 401;
      return NextResponse.json(
        { code: e.code, error: e.message },
        { status, headers: { "Cache-Control": "private, no-store" } },
      );
    }
    console.error("[account/password]", e);
    return NextResponse.json(
      { code: "SERVER_ERROR", error: "Không đổi được mật khẩu. Thử lại." },
      { status: 500, headers: { "Cache-Control": "private, no-store" } },
    );
  }
}
