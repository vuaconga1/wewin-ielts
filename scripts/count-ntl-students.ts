/**
 * Count students in NTL Drive folder DiemDanh sheets (read-only).
 */
import { spawnSync } from "node:child_process";
import { mkdirSync, writeFileSync, existsSync, statSync } from "node:fs";
import path from "node:path";

const OUT = path.join(process.cwd(), "tmp", "drive-ntl");
mkdirSync(OUT, { recursive: true });

const CLASS_FILES: Array<{ id: string; fileName: string }> = [
  { id: "1jvY5eotO6QoYhhg1VHWdWg5wztLAOvpYom4gHLzSKZo", fileName: "WeWIN01__CLASS__WW00016" },
  { id: "1ME7T0ECzLKkdY6AlNbBBdeGazddci-FSSkdVRdsho_4", fileName: "WeWIN01__CLASS__WW00019" },
  { id: "11Xfl6p2bnAChK4PHshT46TpVHqPCQC6YE1xjJvOFKjo", fileName: "WeWIN01__CLASS__WW00020" },
  { id: "18gw4gvHMSGVTbTU1xHsEFxTEacIZxD8zKV_0UoLSBNM", fileName: "WeWIN01__CLASS__WW00023" },
  { id: "11CaBPxmgZupEhGKa-EAcOgn8ITydurf8TUPQ88io9-4", fileName: "WeWIN01__CLASS__WW00024" },
  { id: "1FEGEakWqsyoOQ0VSoZ4JmTHpAcQRQRd7L3Fe1k0N2iQ", fileName: "WeWIN01__CLASS__WW00028" },
  { id: "1kC_PutELbO55ZjAvpGtYXktkoqPhDo4qRDU4q80AZV0", fileName: "WeWIN01__CLASS__WW00029" },
  { id: "1q8auEYpcaoK03L7M5wethoZIbju2xdljTB_UWUNDxGU", fileName: "WeWIN01__CLASS__WW00037" },
  { id: "1MmCT4q2pM-46kgw38sMf15F-q_uyz_lJ5V8NbnT5ljc", fileName: "WeWIN01__CLASS__WW00038" },
  { id: "1iofcRA8Cku6rfWncDAndcF87o8Gn_ENM6fg35N8CrVI", fileName: "WeWIN01__CLASS__WW00066" },
  { id: "1NdYQ3Gj7KNLUccsw-oXK0OoL_810ylWzAZtKvOFw5tE", fileName: "WeWIN01__CLASS__WW00089" },
  { id: "1smvnxjvK95x1qXkjff2QWBcS44eqIx0qc4pw-5TPl8g", fileName: "WeWIN01__CLASS__WW00115" },
  { id: "1DM6hz_0Q0xLOF9eFvCQLSw7q71l4Ew33Z_NeV5by3zk", fileName: "WeWIN01__CLASS__WW00116" },
  { id: "1D_IIoBuFMU6hsEYpWROTkLFAEKo0XImxiFG0wUBIMFQ", fileName: "WeWIN01__CLASS__WW00117" },
  { id: "17xA85sLH02F3J9ebtSa3Sv3v1vwTjTqMwtOzRLvEY_8", fileName: "WeWIN01__CLASS__WW00118" },
  { id: "10Coyf8mTFJqEyN20nQ6gaKWap61_9JgzEFMV9WTO64k", fileName: "WeWIN01__CLASS__WW00128" },
  { id: "1gAK1-W6ETwDsra5uGxT24ki2-WcWvhbFl8xdxrmVsC0", fileName: "WeWIN01__CLASS__WW00130" },
  { id: "1LPnKL2aKFXbUoMRJE425B6No_Phmoq179_pomP4Lmv4", fileName: "WeWIN01__CLASS__WW00138" },
  { id: "1rak5awb7K-Ou9weuEOD0GclHImF4xmafCkEQeEJGSNY", fileName: "WeWIN01__CLASS__WW00139" },
  { id: "1Yqtb6UsAqI4CjP16u8wNGhTb-2qH_MwhJenSNsIC5jk", fileName: "WeWIN01__CLASS__WW00140" },
  { id: "1IBl1RqBb2SZUTAoV3VVmMTlcUmEVtV-fSCPr0fwK_AE", fileName: "WeWIN01__CLASS__WW00141" },
  { id: "1R_MkCdVez7r78JoynNpj72ZtIGdeBM8Ka3wEEwi7b7Y", fileName: "WeWIN01__CLASS__WW00143" },
  { id: "1Dk8HYNS0Z7MgVYBk6r-WO03O07bcsPVzUViFhdiq1kw", fileName: "WeWIN01__CLASS__WW00183" },
  { id: "1B4VuA9rAg8wGEUe_qen3ljcfElyBMK_YCyNZvgQjxo4", fileName: "WeWIN01__CLASS__WW00184" },
  { id: "1Ts3SY_j_IqvtMJxUxY36pn5DkDvXLv9hugm1mePekFw", fileName: "WeWIN01__CLASS__WW00197" },
  { id: "1KKAgj1Fr9XFW7zOKrsaouIPIjUYGxvFSoCGU65KeQOw", fileName: "WeWIN01__CLASS__WW00202" },
  { id: "1CmyBgUsjBcRxQPsxSeZp14J8F7TvxVRwNMTPam97cJ0", fileName: "WeWIN01__CLASS__WW00204" },
  { id: "1IkwjaowtkaDtYwdFhDzUGYpPd-kdJI72xCMnslm1twg", fileName: "WeWIN01__CLASS__WW00208" },
  { id: "1bt4aGACWi6iP1QFAZQhEiH0ACPGS3T6G7oXKTm-eC_0", fileName: "WeWIN01__CLASS__WW00211" },
  { id: "10Cy3NhX9_S_ITF1MGbTNUmYh1y4Affdo2KT1xVuTITI", fileName: "WeWIN01__CLASS__WW00218" },
  { id: "1MDlfgDmrvJimkSj-KlU4Kh434CpW-_yLR6ClMx1nQB4", fileName: "WeWIN01__CLASS__WW00221" },
  { id: "1q9fCF6DMUQWkRH_Ophyg0ZGF1n0SzKqJaDTPW0QV9us", fileName: "WeWIN01__CLASS__WW00231" },
  { id: "17oelR_OAJHu6jqiOMlGR58EQpr67ky9NVEmLkZeR0WQ", fileName: "WeWIN01__CLASS__WW00235" },
  { id: "19dQSdGsJLcFWllaYBr-S7DzqpiKA7-YyWntZjn5B-JA", fileName: "WeWIN01__CLASS__WW00245" },
  { id: "1PJDE2_wgGnQnUOyCLya0SFv3ugQRcZCbUOirGwYpJo8", fileName: "WeWIN01__CLASS__WW00283" },
];

async function downloadXlsx(id: string, dest: string) {
  if (existsSync(dest) && statSync(dest).size > 10_000) return;
  const res = await fetch(
    `https://docs.google.com/spreadsheets/d/${id}/export?format=xlsx`,
  );
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  writeFileSync(dest, Buffer.from(await res.arrayBuffer()));
}

function parseDiemDanh(xlsxPath: string, classCode: string) {
  const py = `
import openpyxl, json, sys
path, class_code = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
name = next((n for n in wb.sheetnames if n.strip().lower() == "diemdanh"), None)
out = []
if name:
    ws = wb[name]
    hdr = False
    for row in ws.iter_rows(values_only=True):
        a = str(row[0]).strip() if row and row[0] is not None else ""
        b = str(row[1]).strip() if row and len(row) > 1 and row[1] is not None else ""
        if not hdr:
            if a and "mã hv" in a.lower():
                hdr = True
            continue
        if not a or not b or "mã hv" in a.lower():
            continue
        if a in {"#REF!", "#N/A", "#VALUE!"} or len(a) < 2 or len(a) > 64:
            continue
        out.append({"maHv": a, "fullName": b, "classCode": class_code})
wb.close()
print(json.dumps(out, ensure_ascii=False))
`;
  const r = spawnSync("python", ["-c", py, xlsxPath, classCode], {
    encoding: "utf8",
    env: { ...process.env, PYTHONIOENCODING: "utf-8" },
    maxBuffer: 32 * 1024 * 1024,
  });
  if (r.status !== 0) throw new Error(r.stderr || r.stdout || xlsxPath);
  return JSON.parse(r.stdout || "[]") as Array<{
    maHv: string;
    fullName: string;
    classCode: string;
  }>;
}

async function main() {
  const perClass: Array<{ classCode: string; count: number; error?: string }> =
    [];
  const all: Array<{ maHv: string; fullName: string; classCode: string }> = [];

  for (const f of CLASS_FILES) {
    const classCode =
      f.fileName.match(/WW\d{5}/i)?.[0]?.toUpperCase() ?? f.fileName;
    const dest = path.join(OUT, `${classCode}.xlsx`);
    try {
      await downloadXlsx(f.id, dest);
      const rows = parseDiemDanh(dest, classCode);
      perClass.push({ classCode, count: rows.length });
      all.push(...rows);
      process.stdout.write(rows.length ? "." : "o");
    } catch (e) {
      perClass.push({
        classCode,
        count: 0,
        error: e instanceof Error ? e.message : String(e),
      });
      process.stdout.write("x");
    }
  }
  console.log("");

  const unique = new Set(all.map((r) => r.maHv.toUpperCase()));
  console.log(
    JSON.stringify(
      {
        workbooks: CLASS_FILES.length,
        seatRows: all.length,
        uniqueStudents: unique.size,
        emptyOrFailed: perClass.filter((c) => c.count === 0).map((c) => c.classCode + (c.error ? ` (${c.error})` : "")),
        perClass: perClass.sort((a, b) => a.classCode.localeCompare(b.classCode)),
      },
      null,
      2,
    ),
  );
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
