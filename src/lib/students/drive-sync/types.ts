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

export type SyncDiff = {
  create: DriveRosterStudent[];
  update: Array<DriveRosterStudent & { userId: string; reactivate: boolean }>;
  inactivate: Array<{ userId: string; username: string; fullName: string | null }>;
  unchanged: number;
};

export type SyncReport = {
  ok: boolean;
  dryRun: boolean;
  folderIds: string[];
  scannedFiles: number;
  syncedClassCodes: string[];
  uniqueRoster: number;
  created: number;
  updated: number;
  reactivated: number;
  inactivated: number;
  unchanged: number;
  skipped: number;
  errors: string[];
  durationMs: number;
};

export type RunSyncOptions = {
  folderIds: string[];
  dryRun?: boolean;
  defaultPassword?: string;
  /** Pre-apply user snapshot path (optional) */
  backupDir?: string;
};
