export type DriveRosterStudent = {
  maHv: string;
  fullName: string;
  /** Sorted unique WW codes joined later */
  classCodes: string[];
};

export type DriveClassFile = {
  id: string;
  fileName: string;
  classCode: string;
};

export type ClassMove = { username: string; from: string; to: string };

export type SyncDiff = {
  create: DriveRosterStudent[];
  update: Array<DriveRosterStudent & { userId: string; reactivate: boolean }>;
  inactivate: Array<{ userId: string; username: string; fullName: string | null }>;
  /** Subset of `update` whose class list changed. */
  moved: ClassMove[];
  unchanged: number;
};

type ClassRef = { id: string; code: string };

export type ClassSyncPlan = {
  create: string[];
  /** Existing classrooms whose file is in Drive this run. */
  seen: ClassRef[];
  reopen: ClassRef[];
  archive: ClassRef[];
  /** File left Drive, but kept open (upcoming session, or reopened by an admin). */
  held: string[];
  /** Managed classes whose file left Drive, including ones archived earlier. */
  gone: string[];
  managedActive: number;
};

export type SyncReport = {
  ok: boolean;
  dryRun: boolean;
  classesOnly: boolean;
  folderIds: string[];
  scannedFiles: number;
  syncedClassCodes: string[];
  uniqueRoster: number;
  classesCreated: string[];
  classesReopened: string[];
  classesArchived: string[];
  created: number;
  updated: number;
  moved: ClassMove[];
  reactivated: number;
  inactivated: number;
  inactivatedUsernames: string[];
  /** Learners added to classes they were listed in but not yet enrolled. */
  enrollmentsFilled: number;
  unchanged: number;
  skipped: number;
  /** Needs a human look, but did not stop the run. */
  warnings: string[];
  errors: string[];
  durationMs: number;
};

export type RunSyncOptions = {
  folderIds: string[];
  dryRun?: boolean;
  defaultPassword?: string;
  /** Pre-apply snapshot path (optional) */
  backupDir?: string;
  /** Create/reopen classes and enroll current learners; leave accounts and archiving alone. */
  classesOnly?: boolean;
  /** Skip the "too many classes/learners would disappear" safety stop. */
  allowMassChange?: boolean;
};
