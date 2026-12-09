import * as XLSX from "xlsx";

export type ParsedSeat = {
  maHv: string;
  fullName: string;
};

/**
 * Parse DiemDanh sheet from an .xlsx buffer (Google Sheets export).
 */
export function parseDiemDanhXlsx(buffer: Buffer): ParsedSeat[] {
  const wb = XLSX.read(buffer, { type: "buffer", cellDates: false });
  const sheetName =
    wb.SheetNames.find((n) => n.trim().toLowerCase() === "diemdanh") ??
    wb.SheetNames.find(
      (n) =>
        n.toLowerCase().replace(/\s+/g, "").includes("diemdanh") &&
        !n.toLowerCase().startsWith("history"),
    );
  if (!sheetName) return [];

  const rows = XLSX.utils.sheet_to_json<(string | number | null | undefined)[]>(
    wb.Sheets[sheetName]!,
    { header: 1, defval: "", raw: false },
  );

  let headerIdx = -1;
  for (let i = 0; i < Math.min(rows.length, 40); i++) {
    const a = String(rows[i]?.[0] ?? "")
      .trim()
      .toLowerCase();
    if (a.includes("mã hv") || a.replace(/\s+/g, "") === "mahv") {
      headerIdx = i;
      break;
    }
  }
  if (headerIdx < 0) return [];

  const out: ParsedSeat[] = [];
  const skip = new Set(["#ref!", "#n/a", "#value!", "mã hv", "ma hv"]);
  for (let i = headerIdx + 1; i < rows.length; i++) {
    const maHv = String(rows[i]?.[0] ?? "").trim();
    const fullName = String(rows[i]?.[1] ?? "").trim();
    if (!maHv || !fullName) continue;
    if (skip.has(maHv.toLowerCase()) || maHv.toLowerCase().includes("mã hv")) {
      continue;
    }
    if (maHv.length < 2 || maHv.length > 64) continue;
    out.push({ maHv, fullName });
  }
  return out;
}
