import assert from "node:assert/strict";
import * as XLSX from "xlsx";
import {
  isSuspiciousEmptySheet,
  planClassSync,
  tooManyInactivated,
  tooManyVanished,
  type DbClassroomLean,
} from "../src/lib/students/drive-sync/classes";
import { isDriveSyncCohortUsername, joinClassCodes } from "../src/lib/students/drive-sync/cohort";
import { buildSyncDiff, mergeRosterSeats } from "../src/lib/students/drive-sync/diff";
import { parseDiemDanhXlsx } from "../src/lib/students/drive-sync/parse-diemdanh";

assert.equal(isDriveSyncCohortUsername("WeWIN01-HV-1400"), true);
assert.equal(isDriveSyncCohortUsername("WeWIN-HV02-18611"), true);
assert.equal(isDriveSyncCohortUsername("admin"), false);
assert.equal(isDriveSyncCohortUsername("teacher1"), false);

const merged = mergeRosterSeats([
  { maHv: "WeWIN01-HV-1", fullName: "A", classCode: "WW00001" },
  { maHv: "wewin01-hv-1", fullName: "A Longer", classCode: "WW00002" },
]);
assert.equal(merged.length, 1);
assert.equal(joinClassCodes(merged[0]!.classCodes), "WW00001, WW00002");

const diff = buildSyncDiff({
  roster: [
    { maHv: "WeWIN01-HV-NEW", fullName: "New", classCodes: ["WW00026"] },
    { maHv: "WeWIN01-HV-OLD", fullName: "Old Name", classCodes: ["WW00026"] },
  ],
  users: [
    {
      id: "1",
      username: "WeWIN01-HV-OLD",
      fullName: "Old",
      classCode: "WW00026",
      role: "STUDENT",
      accountStatus: "ACTIVE",
    },
    {
      id: "2",
      username: "WeWIN01-HV-GONE",
      fullName: "Gone",
      classCode: "WW00026",
      role: "STUDENT",
      accountStatus: "ACTIVE",
    },
    {
      id: "3",
      username: "WeWIN01-HV-NTLONLY",
      fullName: "Ntl",
      classCode: "WW00019",
      role: "STUDENT",
      accountStatus: "ACTIVE",
    },
    {
      id: "4",
      username: "gv1",
      fullName: "Teacher",
      classCode: null,
      role: "TEACHER",
      accountStatus: "ACTIVE",
    },
  ],
  syncedClassCodes: new Set(["WW00026"]),
});

assert.equal(diff.create.length, 1);
assert.equal(diff.create[0]!.maHv, "WeWIN01-HV-NEW");
assert.equal(diff.update.length, 1);
assert.equal(diff.update[0]!.maHv, "WeWIN01-HV-OLD");
assert.equal(diff.inactivate.length, 1);
assert.equal(diff.inactivate[0]!.username, "WeWIN01-HV-GONE");

// ---------- Moving between classes ----------
const learner = (id: string, classCode: string | null, accountStatus: "ACTIVE" | "INACTIVE" = "ACTIVE") => ({
  id,
  username: `WeWIN01-HV-${id}`,
  fullName: `Learner ${id}`,
  classCode,
  role: "STUDENT",
  accountStatus,
});
const seat = (id: string, ...classCodes: string[]) => ({
  maHv: `WeWIN01-HV-${id}`,
  fullName: `Learner ${id}`,
  classCodes,
});

const move = buildSyncDiff({
  roster: [seat("10", "WW00303"), seat("11", "WW00026", "WW00303"), seat("12", "WW00026")],
  users: [learner("10", "WW00026"), learner("11", "WW00026"), learner("12", null, "INACTIVE")],
  syncedClassCodes: new Set(["WW00026", "WW00303"]),
});
assert.deepEqual(move.moved, [
  { username: "WeWIN01-HV-10", from: "WW00026", to: "WW00303" },
  { username: "WeWIN01-HV-11", from: "WW00026", to: "WW00026, WW00303" },
  { username: "WeWIN01-HV-12", from: "", to: "WW00026" },
]);
assert.equal(move.inactivate.length, 0);
assert.equal(move.update.find((u) => u.userId === "12")!.reactivate, true);

// A protected class keeps its members, both alone and next to another class.
const guarded = buildSyncDiff({
  roster: [seat("20", "WW00026")],
  users: [learner("20", "WW00026, WW00050"), learner("21", "WW00050")],
  syncedClassCodes: new Set(["WW00026", "WW00050"]),
  protectedClassCodes: new Set(["WW00050"]),
});
assert.equal(guarded.unchanged, 1);
assert.equal(guarded.update.length, 0);
assert.equal(guarded.inactivate.length, 0);

// ---------- Classes follow the folder ----------
const seen = new Date("2026-12-28T20:00:00Z");
const room = (code: string, over: Partial<DbClassroomLean> = {}): DbClassroomLean => ({
  id: code,
  code,
  status: "ACTIVE",
  driveSyncedAt: seen,
  driveArchivedAt: null,
  ...over,
});
const plan = planClassSync({
  classrooms: [
    room("WW00026", { driveSyncedAt: null }),
    room("WW00019", { driveSyncedAt: null }), // NTL: never seen in the managed folders
    room("TEST", { driveSyncedAt: null }),
    room("WW00100"), // file left Drive
    room("WW00101"), // file left Drive, session still ahead
    room("WW00102", { driveArchivedAt: seen }), // archived by job, reopened by admin
    room("WW00103", { status: "ARCHIVED", driveArchivedAt: seen }), // file came back
    room("WW00104", { status: "ARCHIVED" }), // archived by hand, file still there
    room("WW00105", { status: "ARCHIVED", driveArchivedAt: seen }), // still gone
  ],
  scannedCodes: new Set(["WW00026", "WW00103", "WW00104", "WW00303"]),
  upcomingCodes: new Set(["WW00101"]),
});
assert.deepEqual(plan.create, ["WW00303"]);
assert.deepEqual(plan.reopen.map((c) => c.code), ["WW00103"]);
assert.deepEqual(plan.archive.map((c) => c.code), ["WW00100"]);
assert.deepEqual(plan.held.sort(), ["WW00101", "WW00102"]);
assert.deepEqual(plan.gone.sort(), ["WW00100", "WW00105"]);

// ---------- Safety stops ----------
const vanish = (gone: number, total: number) =>
  tooManyVanished(
    planClassSync({
      classrooms: Array.from({ length: total }, (_, i) => room(`WW${String(i).padStart(5, "0")}`)),
      scannedCodes: new Set(
        Array.from({ length: total - gone }, (_, i) => `WW${String(i).padStart(5, "0")}`),
      ),
      upcomingCodes: new Set(),
    }),
  );
assert.equal(vanish(22, 103), false); // real case, 25 Dec 2026
assert.equal(vanish(60, 103), true);
assert.equal(tooManyInactivated(8, 712), false);
assert.equal(tooManyInactivated(300, 712), true);

assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: false, brokenRows: 0, activeStudentsInDb: 1, foundElsewhere: 0 }), true);
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: true, brokenRows: 2, activeStudentsInDb: 1, foundElsewhere: 0 }), true);
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: true, brokenRows: 0, activeStudentsInDb: 12, foundElsewhere: 0 }), true);
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: true, brokenRows: 0, activeStudentsInDb: 1, foundElsewhere: 0 }), false);
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: false, brokenRows: 0, activeStudentsInDb: 0, foundElsewhere: 0 }), false);

// Real case WW00097 -> WW00306, 29 Dec 2026: 15 of 19 learners already in another class.
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: true, brokenRows: 0, activeStudentsInDb: 19, foundElsewhere: 15 }), false);
assert.equal(isSuspiciousEmptySheet({ seats: 0, structureOk: false, brokenRows: 0, activeStudentsInDb: 19, foundElsewhere: 15 }), true);

// ---------- Sheet parsing ----------
const workbook = (tab: string, rows: string[][]) => {
  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(rows), tab);
  return XLSX.write(wb, { type: "buffer", bookType: "xlsx" }) as Buffer;
};
const good = parseDiemDanhXlsx(
  workbook("DiemDanh", [["Mã HV", "Họ Tên"], ["WeWIN01-HV-1", "An"], ["#REF!", "#REF!"], ["", "No code"]]),
);
assert.deepEqual(good, {
  seats: [{ maHv: "WeWIN01-HV-1", fullName: "An" }],
  structureOk: true,
  brokenRows: 1,
});
assert.equal(parseDiemDanhXlsx(workbook("Other", [["Mã HV"]])).structureOk, false);

console.log("test-student-drive-sync-diff: ok");
