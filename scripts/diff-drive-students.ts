/**
 * Diff Drive class workbooks vs Neon User accounts (dry-run by default).
 *
 * Source of truth per workbook:
 *   - sheet tab: DiemDanh
 *   - columns: A = Mã HV, B = Họ Tên
 *   - classCode = workbook file name (WeWIN01__CLASS__WWxxxxx)
 *
 * Usage:
 *   npx tsx scripts/diff-drive-students.ts
 *   npx tsx scripts/diff-drive-students.ts --apply
 */
import { spawnSync } from "node:child_process";
import { writeFileSync, mkdirSync, existsSync, statSync } from "node:fs";
import path from "node:path";
import { prisma } from "../src/lib/prisma";
import { hashPassword } from "../src/lib/auth";

const APPLY = process.argv.includes("--apply");
const DEFAULT_PASSWORD = process.argv.find((a) => a.startsWith("--password="))?.slice("--password=".length) || "123";
const OUT_DIR = path.join(process.cwd(), "tmp", "drive-students");

/** Active + XVNT class workbooks (Drive file id → file name / class). */
const CLASS_FILES: Array<{ id: string; fileName: string }> = [
  // Active
  { id: "1Ll6MBomvmNbWAefodbZzJcXzYhTOrZw4iV90hMuREMU", fileName: "WeWIN01__CLASS__WW00026" },
  { id: "1qCBuUewds9G4uipSI0RR-6jpsl0Fv1nDY2VFfieTGNQ", fileName: "WeWIN01__CLASS__WW00027" },
  { id: "1x-BGyNaGU3TbclDEuhPVAh39gI-5hcLvnaYuRRftkX4", fileName: "WeWIN01__CLASS__WW00036" },
  { id: "1zvqN1es4KPmFaeHVQ3YSp8SV4w41J8N6Z9BlbMoKTo8", fileName: "WeWIN01__CLASS__WW00068" },
  { id: "1VJyQquU45YAQmlAEhb6z-VAWq151PUq9x_0mkPOUnrs", fileName: "WeWIN01__CLASS__WW00074" },
  { id: "1cjcV32M17mfwHZANqfyFpyQlbnXFiEieBdHgVfJzKws", fileName: "WeWIN01__CLASS__WW00075" },
  { id: "1F3cS2AT0M7dYSVIlTNXs4_xmJTub9GSvo4dI1jy2IjU", fileName: "WeWIN01__CLASS__WW00078" },
  { id: "1CaYuwhQK7crFE-EV1kGV1qg_OsAZLODgu4K_uQiNAxk", fileName: "WeWIN01__CLASS__WW00079" },
  { id: "1kBtOzVMjbhmaUSf3wIFhRDXckhuzfT5zAEJtndJi6_c", fileName: "WeWIN01__CLASS__WW00082" },
  { id: "10Awdpc851MrXiiv_8LkASyoYCjumgl7y0ASKsv9-HgI", fileName: "WeWIN01__CLASS__WW00083" },
  { id: "1NK0eIka46lEVIAtGdAsOziLpNYErpKHKkxFdbFY0DSw", fileName: "WeWIN01__CLASS__WW00095" },
  { id: "1qNvKeWcSIt1ABCosL5HRrv4lj-Jqei1J-vtiy4I2BGc", fileName: "WeWIN01__CLASS__WW00100" },
  { id: "1mOSby22rvdFxlZO92yM9MHeGcYRRxa3_uzJu3cNZFJY", fileName: "WeWIN01__CLASS__WW00142" },
  { id: "1V6vqVnIOYVOkHRfnU0IsxKiLF324cud3DQyHII2WGQg", fileName: "WeWIN01__CLASS__WW00181" },
  { id: "11CHBa0WU8tbQuJEqx1zkZUK_Oa8xiQWlq8UvP3OQPhU", fileName: "WeWIN01__CLASS__WW00182" },
  { id: "1642LoaxbAlBWc4-R1OvrCK9UZVC_7KHt1j1DSqjPAHg", fileName: "WeWIN01__CLASS__WW00191" },
  { id: "1r9WzCPOArzkApw5OyXT9G03f1cWjrupXRfHpsxd4fzA", fileName: "WeWIN01__CLASS__WW00192" },
  { id: "1ll3LMvpFZHJXjiiUflC-Pdw29zzvJ92YcoP6gVoU4lU", fileName: "WeWIN01__CLASS__WW00193" },
  { id: "1M7pY446c5zj8x8ySRIpBNd8otFyaym7Hc6DDXjBFCQY", fileName: "WeWIN01__CLASS__WW00194" },
  { id: "1E9_AIQTAqugfnfkHmZ1aubJ9xqeZIeKd-JV8SRjlKJY", fileName: "WeWIN01__CLASS__WW00195" },
  { id: "1ZOaN9vzsUe6PKZDGgnVxgeGlwo5_ycIaDtycBmgbBnI", fileName: "WeWIN01__CLASS__WW00198" },
  { id: "17WZlKn9L9-jzMzWPpEYmxLXjS1WvWrCzqMcGRnbPKMQ", fileName: "WeWIN01__CLASS__WW00199" },
  { id: "1k7U6MgBmLYdzgUNuOVA6NsZZ6wl8jwdmWDffjAJ3wWg", fileName: "WeWIN01__CLASS__WW00200" },
  { id: "1cmejgR12_nAICFQCQXPQC_zY4WIqQB1tc27DRKO5n7U", fileName: "WeWIN01__CLASS__WW00201" },
  { id: "1cEWqzLKxteSWcC1tCxeY5z9adqOh0ClG8bEvapHMQc8", fileName: "WeWIN01__CLASS__WW00203" },
  { id: "1wFpSLLOHesDB1YiKhvWMhiIyyjkdd3ohl5oNCa9Jusk", fileName: "WeWIN01__CLASS__WW00205" },
  { id: "1UiVpax0eJJv-SjdwFzqOkjLSp9C6-iKwikY3mdZDRYY", fileName: "WeWIN01__CLASS__WW00206" },
  { id: "1egv0lNmL1ASWUeqloRvRCIXnjrUxoz148Ng5aJXhElA", fileName: "WeWIN01__CLASS__WW00207" },
  { id: "15soFTLCjSfjal_M-V37FzKSAKyPD1TSanVtKgxdPwtQ", fileName: "WeWIN01__CLASS__WW00209" },
  { id: "1l9QHF9o2yAg8_3_Pd6UUbgxQscOYBHxID-xSrVwnABc", fileName: "WeWIN01__CLASS__WW00217" },
  { id: "16nRNBJyKs1MDCe40pANnVK-bx5oiW8KerE8JC8swE80", fileName: "WeWIN01__CLASS__WW00219" },
  { id: "1poHiETnZyDLokelUUOqjYLkVvkCsuJ2rGYYasmylgSI", fileName: "WeWIN01__CLASS__WW00230" },
  { id: "1lqsM9ZDxdMiDFmUBgyUljO-aQukcfz9XzYkIqe9c-zg", fileName: "WeWIN01__CLASS__WW00232" },
  { id: "1FmTVuK-dCHtNcUwfQN6vj_Pz0fVlT0qxwWkMhFc5xAI", fileName: "WeWIN01__CLASS__WW00233" },
  { id: "1xu2xm2-bNCjkaWsdyQKwOnQYYFVccIHfpikWbsCV9fQ", fileName: "WeWIN01__CLASS__WW00239" },
  { id: "1pdfxYs7iE_vBIuL4LWWl2r083YAlOTH63FhyoIQkFss", fileName: "WeWIN01__CLASS__WW00240" },
  { id: "17Ao9K2iRqQe20oc3BpzszM64hR3_0QmjGD1xIC-S_oQ", fileName: "WeWIN01__CLASS__WW00246" },
  { id: "1nwvDSIzS_mLaQrLZEo-yAnrWGQIAwvRtveosfL7b0Bw", fileName: "WeWIN01__CLASS__WW00248" },
  { id: "1L6zuxrdVaxVf3ueDL1DtiEttRblbwENxS79J13YSqa8", fileName: "WeWIN01__CLASS__WW00249" },
  { id: "1s5ywq7ZbGHjdekE0_Ak0qhjXfK5WqNdmoarpxttlLzk", fileName: "WeWIN01__CLASS__WW00250" },
  { id: "19094IGUzd1TdCkPwlr7zNPfGfuClAVW5mLLAKBGsp9g", fileName: "WeWIN01__CLASS__WW00251" },
  { id: "17o3uosQHzGgnruuTA4CqNViUycFxdqlqSYY6yHeseXo", fileName: "WeWIN01__CLASS__WW00252" },
  { id: "1e7DRz2vjddRJLehweNzRQ9LpOP4iWgz2aViz9gGk8AE", fileName: "WeWIN01__CLASS__WW00253" },
  { id: "1nCLS06HcKhCF0HZeimcFm1apuDLJVdXs0qmVYJ55f10", fileName: "WeWIN01__CLASS__WW00254" },
  { id: "1rGN93A05IS_xpSppQUPoLWlhaRkuL9aQR-HRX6jWyx4", fileName: "WeWIN01__CLASS__WW00255" },
  { id: "1E4oSTpCj_fx_25AgRxpE4Jo5JRXLJhRfbvwGjNOaMi4", fileName: "WeWIN01__CLASS__WW00256" },
  { id: "15f42Bymv6-9MthtbI50kAnAI2unZ8GmuNnnCTD4j8KA", fileName: "WeWIN01__CLASS__WW00258" },
  { id: "1U0adgCCWlrEwXwKAXihXyDcdos_SU4BaMfaVG8Ud25I", fileName: "WeWIN01__CLASS__WW00259" },
  // XVNT
  { id: "1yRdHAnrGcOtOyP8b5GGyeZp6BNJh3GXcjmmYUyNYmqU", fileName: "WeWIN01__CLASS__WW00097" },
  { id: "1KxgIArbYaWWPY7XYG9gJwAdYwGjtD1MlDiHvlQf5ofM", fileName: "WeWIN01__CLASS__WW00185" },
  { id: "1VEQkxWxj1O00zk5nqYMJfQan1RlWPlP_W0p4RYA6oy0", fileName: "WeWIN01__CLASS__WW00187" },
  { id: "1cUywMF78cdrinPFS06rTSQyPMNrsLBOW_4eDKtFIcOg", fileName: "WeWIN01__CLASS__WW00189" },
  { id: "1siPmdcCGEbuBrAq9o4mYwReWJnGIEFgrDRRQmxsWOF8", fileName: "WeWIN01__CLASS__WW00190" },
  { id: "1sQVzf-D1SmEMZ_RF_k-YYv5RcWqCUKnXw41kq9gRxv8", fileName: "WeWIN01__CLASS__WW00212" },
  { id: "15xozEo7dOYUC9-jm1oJGXtTSHzaPZLjLj36harwuGIA", fileName: "WeWIN01__CLASS__WW00215" },
  { id: "15-MtJ0W-unsRWKKeB1DSCKcPEphhmJNybWJblDGw9Ds", fileName: "WeWIN01__CLASS__WW00216" },
  { id: "1gDcp_-pUblad5IN6XGacJyCebRzmGHWV5-cNIlG-7OY", fileName: "WeWIN01__CLASS__WW00223" },
  { id: "1WUBTI1lAnyb2E3O5jMommuCsgcdEAqgGfnq4EiB4Mv4", fileName: "WeWIN01__CLASS__WW00225" },
  { id: "1Wifjiox6EwVIu2lHDAh7QcrBLnJk9z0CTK84-zFJexU", fileName: "WeWIN01__CLASS__WW00226" },
  { id: "19lZ8u3AoKxZaOBmIxNnM1wWBYRPhEv2d9ubfGDYRCpw", fileName: "WeWIN01__CLASS__WW00234" },
  { id: "1TyDxBaC39HB7GfoHfu5dT87MppBYBkcMEDINYnydGw4", fileName: "WeWIN01__CLASS__WW00237" },
  { id: "1KEfem7gbsrRlfO8I8I7-x3MrsPtprLgxQtuSCLWOdE0", fileName: "WeWIN01__CLASS__WW00238" },
  { id: "1SW7GLV2rwFnRGytANURPtYrDZ6mtQ3aQCA-8_3whuEE", fileName: "WeWIN01__CLASS__WW00257" },
  { id: "1v_szg5aIpMkU6az8GDidRvaV1DjE6Y2Z-hExgXyqzV4", fileName: "WeWIN01__CLASS__WW00273" },
  { id: "1h5ghJudx78bTFC5lcSWU-IWWuuGVMqpQRg1LOjsjfu8", fileName: "WeWIN01__CLASS__WW00277" },
  { id: "1X1o0wZUxygMupSpIBQlhu5AIacVhnA50OBCof_bckTM", fileName: "WeWIN01__CLASS__WW00278" },
  { id: "1FNenXVkn6sX2yKNmheoVbglcVTsZxDB0C6HBoJ7IXUA", fileName: "WeWIN01__CLASS__WW00280" },
];

type StudentRow = {
  maHv: string;
  fullName: string;
  classCode: string;
  fileName: string;
  sheetId: string;
};

function classCodeFromFileName(fileName: string): string {
  const m = fileName.match(/WW\d{5}/i);
  return m ? m[0].toUpperCase() : fileName;
}

async function downloadXlsx(sheetId: string, dest: string): Promise<void> {
  const fresh = process.argv.includes("--fresh");
  if (!fresh && existsSync(dest) && statSync(dest).size > 10_000) return;
  const url = `https://docs.google.com/spreadsheets/d/${sheetId}/export?format=xlsx`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const buf = Buffer.from(await res.arrayBuffer());
  writeFileSync(dest, buf);
}

function parseDiemDanhWithPython(
  xlsxPath: string,
  classCode: string,
  fileName: string,
  sheetId: string,
): StudentRow[] {
  const py = `
import openpyxl, json, sys, re
path, class_code, file_name, sheet_id = sys.argv[1:5]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
# Prefer exact DiemDanh (not History-DiemDanh)
name = None
for n in wb.sheetnames:
    if n.strip().lower() == "diemdanh":
        name = n
        break
if not name:
    for n in wb.sheetnames:
        if "diemdanh" in n.lower().replace(" ", "") and not n.lower().startswith("history"):
            name = n
            break
if not name:
    print(json.dumps([]))
    wb.close()
    raise SystemExit(0)
ws = wb[name]
header_idx = None
out = []
skip_codes = {"#REF!", "#N/A", "#VALUE!", "Mã HV", "Ma HV"}
for i, row in enumerate(ws.iter_rows(values_only=True), start=1):
    a = str(row[0]).strip() if row and row[0] is not None else ""
    b = str(row[1]).strip() if row and len(row) > 1 and row[1] is not None else ""
    if not a:
        continue
    if header_idx is None:
        al = a.lower()
        if "mã hv" in al or al.replace(" ", "") == "mahv":
            header_idx = i
        continue
    if not b:
        continue
    # Skip leftover header / instruction / formula-error rows
    if "mã hv" in a.lower() or a in skip_codes:
        continue
    if len(a) < 2 or len(a) > 64:
        continue
    out.append({
        "maHv": a,
        "fullName": b,
        "classCode": class_code,
        "fileName": file_name,
        "sheetId": sheet_id,
    })
wb.close()
print(json.dumps(out, ensure_ascii=False))
`;
  const result = spawnSync(
    "python",
    ["-c", py, xlsxPath, classCode, fileName, sheetId],
    {
      encoding: "utf8",
      env: { ...process.env, PYTHONIOENCODING: "utf-8" },
      maxBuffer: 32 * 1024 * 1024,
    },
  );
  if (result.status !== 0) {
    throw new Error(result.stderr || result.stdout || "python parse failed");
  }
  return JSON.parse(result.stdout || "[]") as StudentRow[];
}

function mergeStudents(rows: StudentRow[]): StudentRow[] {
  const by = new Map<string, StudentRow & { classes: Set<string> }>();
  for (const r of rows) {
    const key = r.maHv.trim().toUpperCase();
    const existing = by.get(key);
    if (!existing) {
      by.set(key, { ...r, classes: new Set([r.classCode]) });
    } else {
      existing.classes.add(r.classCode);
      if (r.fullName && (!existing.fullName || r.fullName.length > existing.fullName.length)) {
        existing.fullName = r.fullName;
      }
    }
  }
  return [...by.values()].map((r) => ({
    maHv: r.maHv.trim(),
    fullName: r.fullName.trim(),
    classCode: [...r.classes].sort().join(", ").slice(0, 200),
    fileName: r.fileName,
    sheetId: r.sheetId,
  }));
}

async function main() {
  mkdirSync(OUT_DIR, { recursive: true });

  const allRows: StudentRow[] = [];
  const sheetStats: Array<{ fileName: string; count: number; error?: string }> =
    [];

  for (const file of CLASS_FILES) {
    const classCode = classCodeFromFileName(file.fileName);
    const dest = path.join(OUT_DIR, `${classCode}.xlsx`);
    try {
      await downloadXlsx(file.id, dest);
      const rows = parseDiemDanhWithPython(
        dest,
        classCode,
        file.fileName,
        file.id,
      );
      sheetStats.push({ fileName: file.fileName, count: rows.length });
      allRows.push(...rows);
      process.stdout.write(rows.length ? "." : "o");
    } catch (e) {
      sheetStats.push({
        fileName: file.fileName,
        count: 0,
        error: e instanceof Error ? e.message : String(e),
      });
      process.stdout.write("x");
    }
  }
  console.log("");

  const students = mergeStudents(allRows);
  const seatCount = allRows.length;

  const users = await prisma.user.findMany({
    select: {
      id: true,
      username: true,
      fullName: true,
      classCode: true,
      role: true,
    },
  });
  const byUsername = new Map(
    users.map((u) => [u.username.trim().toUpperCase(), u]),
  );

  const missing: StudentRow[] = [];
  const present: StudentRow[] = [];
  for (const s of students) {
    if (byUsername.has(s.maHv.toUpperCase())) present.push(s);
    else missing.push(s);
  }

  const byClass = new Map<string, StudentRow[]>();
  for (const s of missing) {
    const key = s.classCode || "UNKNOWN";
    const list = byClass.get(key) ?? [];
    list.push(s);
    byClass.set(key, list);
  }

  const emptyClasses = sheetStats
    .filter((s) => s.count === 0)
    .map((s) => s.fileName + (s.error ? ` (${s.error})` : ""));

  const report = {
    mode: APPLY ? "apply" : "dry-run",
    workbooks: CLASS_FILES.length,
    seatRows: seatCount,
    uniqueStudents: students.length,
    present: present.length,
    missing: missing.length,
    emptyOrFailed: emptyClasses,
    perClass: sheetStats
      .slice()
      .sort((a, b) => a.fileName.localeCompare(b.fileName)),
    missingByClass: Object.fromEntries(
      [...byClass.entries()]
        .sort(([a], [b]) => a.localeCompare(b))
        .map(([cls, rows]) => [
          cls,
          rows
            .sort((a, b) => a.maHv.localeCompare(b.maHv))
            .map((r) => ({ maHv: r.maHv, fullName: r.fullName })),
        ]),
    ),
  };

  writeFileSync(
    path.join(OUT_DIR, "diff-report.json"),
    JSON.stringify(report, null, 2),
    "utf8",
  );
  writeFileSync(
    path.join(OUT_DIR, "all-students.json"),
    JSON.stringify(students, null, 2),
    "utf8",
  );

  console.log("\n=== SUMMARY (DiemDanh) ===");
  console.log(`Workbooks: ${CLASS_FILES.length}`);
  console.log(`Seat rows (with class): ${seatCount}`);
  console.log(`Unique Mã HV: ${students.length}`);
  console.log(`Already in web: ${present.length}`);
  console.log(`Missing on web: ${missing.length}`);
  if (emptyClasses.length) {
    console.log(`Empty/failed DiemDanh: ${emptyClasses.length}`);
  }

  console.log("\n=== MISSING BY CLASS ===");
  for (const [cls, rows] of [...byClass.entries()].sort(([a], [b]) =>
    a.localeCompare(b),
  )) {
    console.log(`\n[${cls}] — ${rows.length}:`);
    for (const r of rows.sort((a, b) => a.maHv.localeCompare(b.maHv))) {
      console.log(`  ${r.maHv}\t${r.fullName}`);
    }
  }

  // Prefix distribution for sanity
  const prefixCount = new Map<string, number>();
  for (const s of students) {
    const parts = s.maHv.split("-");
    const p = parts.length >= 2 ? `${parts[0]}-${parts[1]}` : s.maHv;
    prefixCount.set(p, (prefixCount.get(p) ?? 0) + 1);
  }
  console.log("\nMã HV prefixes:");
  for (const [p, n] of [...prefixCount.entries()].sort((a, b) => b[1] - a[1])) {
    console.log(`  ${p}: ${n}`);
  }

  if (!APPLY) {
    console.log(`\nDry-run. Report: ${path.join(OUT_DIR, "diff-report.json")}`);
    console.log("Re-run with --apply [--password=123] to create/update.");
    await prisma.$disconnect();
    return;
  }

  console.log(`Applying with password for NEW accounts: ${DEFAULT_PASSWORD}`);
  const passwordHash = await hashPassword(DEFAULT_PASSWORD);
  let created = 0;
  let updated = 0;
  const errors: string[] = [];
  const createdUsers: string[] = [];

  for (const s of students) {
    const username = s.maHv.trim().slice(0, 64);
    const fullName = s.fullName.trim().slice(0, 120) || null;
    const classCode = s.classCode.trim().slice(0, 200) || null;
    try {
      // Case-insensitive match (login already supports mode: insensitive)
      const existing = byUsername.get(username.toUpperCase());
      if (existing) {
        await prisma.user.update({
          where: { id: existing.id },
          data: {
            fullName,
            classCode,
            role:
              existing.role === "ADMIN" || existing.role === "TEACHER"
                ? existing.role
                : "STUDENT",
          },
        });
        updated += 1;
      } else {
        await prisma.user.create({
          data: {
            username,
            fullName,
            classCode,
            passwordHash,
            role: "STUDENT",
            email: null,
          },
        });
        created += 1;
        createdUsers.push(`${username}\t${fullName ?? ""}\t${classCode ?? ""}`);
        byUsername.set(username.toUpperCase(), {
          id: "new",
          username,
          fullName,
          classCode,
          role: "STUDENT",
        });
      }
    } catch (e) {
      errors.push(`${username}: ${e instanceof Error ? e.message : String(e)}`);
    }
  }

  writeFileSync(
    path.join(OUT_DIR, "created-users.txt"),
    createdUsers.join("\n"),
    "utf8",
  );

  console.log("\n=== APPLY ===");
  console.log(`Created: ${created}`);
  console.log(`Updated: ${updated}`);
  console.log(`Errors: ${errors.length}`);
  if (errors.length) console.log(errors.slice(0, 30).join("\n"));
  console.log(`Created list: ${path.join(OUT_DIR, "created-users.txt")}`);

  await prisma.$disconnect();
}

main().catch(async (e) => {
  console.error(e);
  try {
    await prisma.$disconnect();
  } catch {
    /* ignore */
  }
  process.exit(1);
});
