"use client";

import { useEffect, useState } from "react";
import { KeyRound, X } from "lucide-react";
import { changePasswordBodySchema } from "@/lib/validation/auth";
import { friendlyError } from "@/lib/ui/friendly-error";
import { useTranslations } from "@/i18n/provider";
import {
  VALIDATION_DEFAULTS_EN,
  VALIDATION_DEFAULTS_VI,
} from "@/lib/validation/messages";

type Props = {
  open: boolean;
  onClose: () => void;
};

export function ChangePasswordModal({ open, onClose }: Props) {
  const { t, locale } = useTranslations("profile");
  const { t: tc } = useTranslations("common");
  const { t: te } = useTranslations("errors");
  const { t: tv } = useTranslations("validation");

  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [fieldError, setFieldError] = useState<string | null>(null);
  const [formError, setFormError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [done, setDone] = useState(false);

  useEffect(() => {
    if (!open) return;
    setCurrentPassword("");
    setNewPassword("");
    setConfirmPassword("");
    setFieldError(null);
    setFormError(null);
    setSaving(false);
    setDone(false);
  }, [open]);

  if (!open) return null;

  function mapValidationCode(code: string): string {
    const fallbacks =
      locale === "en" ? VALIDATION_DEFAULTS_EN : VALIDATION_DEFAULTS_VI;
    return tv(code, fallbacks[code] ?? fallbacks.INVALID_INPUT);
  }

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setFieldError(null);
    setFormError(null);

    const parsed = changePasswordBodySchema.safeParse({
      currentPassword,
      newPassword,
      confirmPassword,
    });
    if (!parsed.success) {
      const issue = parsed.error.issues[0];
      const code =
        typeof issue?.message === "string" &&
        /^[A-Z][A-Z0-9_]+$/.test(issue.message)
          ? issue.message
          : "INVALID_INPUT";
      setFieldError(mapValidationCode(code));
      return;
    }

    setSaving(true);
    try {
      const res = await fetch("/api/account/password", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(parsed.data),
      });
      const data = (await res.json().catch(() => ({}))) as {
        code?: string;
        error?: string;
      };
      if (!res.ok) {
        const code = data.code ?? "INVALID_INPUT";
        if (
          code === "CURRENT_PASSWORD_WRONG" ||
          code === "PASSWORD_MISMATCH" ||
          code === "PASSWORD_UNCHANGED" ||
          code === "WEAK_PASSWORD" ||
          code === "PASSWORD_NEED_LETTER" ||
          code === "PASSWORD_NEED_NUMBER" ||
          code === "PASSWORD_TOO_LONG" ||
          code === "PASSWORD_REQUIRED"
        ) {
          setFieldError(mapValidationCode(code));
        } else {
          setFormError(
            friendlyError(data.error ?? data.code, t("changePasswordFailed"), te)
              .message,
          );
        }
        return;
      }
      setDone(true);
      setCurrentPassword("");
      setNewPassword("");
      setConfirmPassword("");
    } catch (err) {
      setFormError(
        friendlyError(err, t("changePasswordFailed"), te).message,
      );
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="fixed inset-0 z-[120] flex items-end justify-center p-3 sm:items-center sm:p-4">
      <button
        type="button"
        className="absolute inset-0 bg-zinc-900/45"
        aria-label={tc("close", "Đóng")}
        onClick={onClose}
      />
      <div
        role="dialog"
        aria-modal="true"
        aria-labelledby="change-password-title"
        className="relative z-10 w-full max-w-md rounded-2xl border border-wewin-border bg-white p-4 shadow-xl sm:p-5"
      >
        <div className="mb-3 flex items-start justify-between gap-3">
          <div className="min-w-0">
            <h2
              id="change-password-title"
              className="flex items-center gap-2 text-base font-bold text-wewin-navy"
            >
              <KeyRound className="h-4 w-4 shrink-0" aria-hidden />
              <span>{t("changePassword", "Đổi mật khẩu")}</span>
            </h2>
            <p className="mt-1 text-xs text-zinc-500">
              {t(
                "changePasswordHint",
                "Nhập mật khẩu hiện tại và mật khẩu mới (tối thiểu 8 ký tự, có chữ và số).",
              )}
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg border border-wewin-border p-1.5 text-zinc-500 hover:bg-zinc-50"
            aria-label={tc("close", "Đóng")}
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {done ? (
          <div className="space-y-4">
            <p className="rounded-xl border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm font-medium text-emerald-800">
              {t("changePasswordSuccess", "Đã đổi mật khẩu thành công.")}
            </p>
            <button
              type="button"
              onClick={onClose}
              className="w-full rounded-xl bg-wewin-navy px-4 py-2.5 text-sm font-semibold text-white hover:bg-wewin-navy-hover"
            >
              {tc("close", "Đóng")}
            </button>
          </div>
        ) : (
          <form noValidate onSubmit={onSubmit} className="space-y-3">
            <label className="block min-w-0">
              <span className="mb-1 block text-xs font-semibold text-zinc-700">
                {t("currentPassword", "Mật khẩu hiện tại")}
              </span>
              <input
                type="password"
                autoComplete="current-password"
                value={currentPassword}
                onChange={(e) => {
                  setCurrentPassword(e.target.value);
                  setFieldError(null);
                }}
                className="w-full rounded-xl border border-wewin-border px-3 py-2 text-sm outline-none focus:border-wewin-accent-blue focus:ring-2 focus:ring-wewin-accent-blue/20"
              />
            </label>
            <label className="block min-w-0">
              <span className="mb-1 block text-xs font-semibold text-zinc-700">
                {t("newPassword", "Mật khẩu mới")}
              </span>
              <input
                type="password"
                autoComplete="new-password"
                value={newPassword}
                onChange={(e) => {
                  setNewPassword(e.target.value);
                  setFieldError(null);
                }}
                className="w-full rounded-xl border border-wewin-border px-3 py-2 text-sm outline-none focus:border-wewin-accent-blue focus:ring-2 focus:ring-wewin-accent-blue/20"
              />
            </label>
            <label className="block min-w-0">
              <span className="mb-1 block text-xs font-semibold text-zinc-700">
                {t("confirmPassword", "Nhập lại mật khẩu mới")}
              </span>
              <input
                type="password"
                autoComplete="new-password"
                value={confirmPassword}
                onChange={(e) => {
                  setConfirmPassword(e.target.value);
                  setFieldError(null);
                }}
                className="w-full rounded-xl border border-wewin-border px-3 py-2 text-sm outline-none focus:border-wewin-accent-blue focus:ring-2 focus:ring-wewin-accent-blue/20"
              />
            </label>

            {fieldError ? (
              <p className="text-xs font-medium text-rose-600">{fieldError}</p>
            ) : null}
            {formError ? (
              <p className="text-xs font-medium text-rose-600">{formError}</p>
            ) : null}

            <button
              type="submit"
              disabled={saving}
              className="w-full rounded-xl bg-wewin-navy px-4 py-2.5 text-sm font-semibold text-white hover:bg-wewin-navy-hover disabled:opacity-60"
            >
              {saving
                ? t("changePasswordSaving", "Đang đổi…")
                : t("changePasswordSubmit", "Đổi mật khẩu")}
            </button>
          </form>
        )}
      </div>
    </div>
  );
}
