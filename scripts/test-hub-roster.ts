/**
 * Smoke-test listHubRoster shape (no HTTP).
 *   npx tsx scripts/test-hub-roster.ts
 */
import assert from "node:assert/strict";
import { hubRosterQuerySchema } from "../src/lib/hub/roster-query";

const ok = hubRosterQuerySchema.safeParse({ take: "50", status: "ACTIVE" });
assert.equal(ok.success, true);
assert.equal(ok.data?.take, 50);

const bad = hubRosterQuerySchema.safeParse({ classCode: "NOPE" });
assert.equal(bad.success, false);

console.log("hub roster query schema ok");
