import assert from "node:assert/strict";
import { isDriveSyncCohortUsername, joinClassCodes } from "../src/lib/students/drive-sync/cohort";
import { buildSyncDiff, mergeRosterSeats } from "../src/lib/students/drive-sync/diff";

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

console.log("test-student-drive-sync-diff: ok");
