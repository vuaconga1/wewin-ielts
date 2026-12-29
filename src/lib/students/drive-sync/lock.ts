import { rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";

const LOCK_FILE = path.join(tmpdir(), "wewin-student-drive-sync.lock");
/** A run takes ~2 minutes; anything older was left behind by a killed process. */
const STALE_MS = 30 * 60_000;

/** Returns a release function, or null when another run is in progress. */
export function acquireSyncLock(): (() => void) | null {
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      writeFileSync(LOCK_FILE, String(process.pid), { flag: "wx" });
      return () => rmSync(LOCK_FILE, { force: true });
    } catch (e) {
      if ((e as NodeJS.ErrnoException).code !== "EEXIST") throw e;
      const age = Date.now() - (statSync(LOCK_FILE, { throwIfNoEntry: false })?.mtimeMs ?? 0);
      if (age < STALE_MS) return null;
      rmSync(LOCK_FILE, { force: true });
    }
  }
  return null;
}
