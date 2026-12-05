import { z } from "zod";
import {
  loginIdentifierSchema,
  loginPasswordSchema,
  optionalUsernameSchema,
  passwordSchema,
  requiredEmailSchema,
  zodIssueParams,
} from "./primitives";

export const loginBodySchema = z.object({
  action: z.literal("login").optional(),
  email: z.string().optional(),
  username: z.string().optional(),
  password: loginPasswordSchema,
  /** Absolute allowlisted URL for cross-site SSO (Admin Panel). */
  returnTo: z.string().max(2048).optional(),
}).superRefine((data, ctx) => {
  const raw = (data.email ?? data.username ?? "").trim();
  const id = loginIdentifierSchema.safeParse(raw);
  if (!id.success) {
    const issue = id.error.issues[0];
    ctx.addIssue({
      code: "custom",
      path: ["email"],
      message: issue?.message ?? "IDENTIFIER_REQUIRED",
      params: zodIssueParams(issue),
    });
  }
});

export const registerBodySchema = z.object({
  email: requiredEmailSchema,
  password: passwordSchema,
  username: optionalUsernameSchema,
});

export const changePasswordBodySchema = z
  .object({
    currentPassword: loginPasswordSchema,
    newPassword: passwordSchema,
    confirmPassword: loginPasswordSchema,
  })
  .superRefine((data, ctx) => {
    if (data.newPassword !== data.confirmPassword) {
      ctx.addIssue({
        code: "custom",
        path: ["confirmPassword"],
        message: "PASSWORD_MISMATCH",
      });
    }
    if (data.currentPassword === data.newPassword) {
      ctx.addIssue({
        code: "custom",
        path: ["newPassword"],
        message: "PASSWORD_UNCHANGED",
      });
    }
  });

export type LoginBody = z.infer<typeof loginBodySchema>;
export type RegisterBody = z.infer<typeof registerBodySchema>;
export type ChangePasswordBody = z.infer<typeof changePasswordBodySchema>;
