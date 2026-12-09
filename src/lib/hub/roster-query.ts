import { z } from "zod";

export const hubRosterQuerySchema = z.object({
  classCode: z
    .string()
    .max(32)
    .regex(/^WW\d{5}$/i)
    .optional(),
  status: z.enum(["ACTIVE", "INACTIVE", "ALL"]).optional().default("ALL"),
  /** Case-insensitive username / mã HV exact match */
  username: z.string().trim().min(1).max(64).optional(),
  /** ISO timestamp — only rows with updatedAt >= since */
  since: z.string().max(40).optional(),
  /** Cursor = username of last item (asc) */
  cursor: z.string().max(64).optional(),
  take: z.coerce.number().int().min(1).max(500).optional().default(500),
});

export type HubRosterQuery = z.infer<typeof hubRosterQuerySchema>;
