import "server-only";

import { canUsePrisma } from "@/lib/db";
import { prisma } from "@/lib/prisma";
import { findLocalUserById } from "@/lib/store/user-store";
import { isLearnerRole } from "@/lib/auth/permissions";
import { accessStatus, type AccessPlan } from "@/lib/access-policy";

export type { AccessPlan, AccessStatus } from "@/lib/access-policy";
export {
  ACCESS_EXPIRING_WITHIN_MS,
  FREE_ACCESS_DAYS,
  FREE_ACCESS_MS,
  accessStatus,
  addCalendarMonths,
  freeAccessExpiry,
} from "@/lib/access-policy";

export async function getUserAccess(userId: string) {
  if (await canUsePrisma()) {
    const user = await prisma.user.findUnique({
      where: { id: userId },
      select: {
        role: true,
        accessPlan: true,
        accessStartsAt: true,
        accessExpiresAt: true,
      },
    });
    if (!user) return null;
    return {
      ...user,
      status: isLearnerRole(user.role)
        ? accessStatus(user.accessPlan, user.accessExpiresAt)
        : ("UNLIMITED" as const),
    };
  }
  const user = await findLocalUserById(userId);
  if (!user) return null;
  const plan =
    user.accessPlan ?? (isLearnerRole(user.role) ? "FREE" : "UNLIMITED");
  const expiresAt = user.accessExpiresAt ?? null;
  return {
    role: user.role,
    accessPlan: plan as AccessPlan,
    accessStartsAt: user.accessStartsAt
      ? new Date(user.accessStartsAt)
      : new Date(user.createdAt),
    accessExpiresAt: expiresAt ? new Date(expiresAt) : null,
    status: isLearnerRole(user.role)
      ? accessStatus(plan, expiresAt)
      : ("UNLIMITED" as const),
  };
}

export async function canUseLearningFeatures(userId: string): Promise<boolean> {
  const access = await getUserAccess(userId);
  return Boolean(access && access.status !== "EXPIRED");
}
