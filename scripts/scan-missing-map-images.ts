/**
 * Scan data/tests JSON for MAP/PLAN/DIAGRAM labeling questions missing figures.
 * Usage: npx tsx scripts/scan-missing-map-images.ts
 */
import fs from "fs";
import path from "path";

const dir = path.join(process.cwd(), "data", "tests");
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".json")).sort();

type Missing = {
  file: string;
  part: string;
  numbers: number[];
  stems: string[];
  partImg: string | null;
  qImgs: (string | null)[];
  mediaUrls: (string | null)[];
};

const missingGroups: Missing[] = [];
let okCount = 0;
let mapQCount = 0;

function isAudio(url: string): boolean {
  return /\.(?:mp3|m4a|wav|ogg)(?:\?|$)/i.test(url);
}

function figureFrom(q: any, part: any): string | null {
  const candidates = [
    q.content?.imageUrl,
    q.mediaUrl,
    part.meta?.imageUrl,
    part.meta?.mediaUrl,
    Array.isArray(part.meta?.imageUrls) ? part.meta.imageUrls[0] : null,
  ];
  for (const c of candidates) {
    if (typeof c === "string" && c.trim() && !isAudio(c)) return c.trim();
  }
  return null;
}

for (const file of files) {
  const data = JSON.parse(fs.readFileSync(path.join(dir, file), "utf8"));
  for (const part of data.parts || []) {
    const mapQs = (part.questions || []).filter(
      (q: any) =>
        q.type === "MAP_LABELING" ||
        q.content?.variant === "MAP_LABELING" ||
        q.content?.variant === "PLAN_LABELING" ||
        q.content?.variant === "DIAGRAM_LABELING",
    );
    if (!mapQs.length) continue;

    const missingQs: any[] = [];
    for (const q of mapQs) {
      mapQCount += 1;
      const fig = figureFrom(q, part);
      if (!fig) missingQs.push(q);
      else okCount += 1;
    }

    if (missingQs.length) {
      missingGroups.push({
        file,
        part: String(part.title ?? part.order ?? "?"),
        numbers: missingQs.map((q) => q.number),
        stems: missingQs.map((q) => String(q.content?.stem ?? "").slice(0, 50)),
        partImg: part.meta?.imageUrl ?? part.meta?.mediaUrl ?? null,
        qImgs: missingQs.map((q) => q.content?.imageUrl ?? null),
        mediaUrls: missingQs.map((q) => q.mediaUrl ?? null),
      });
    }
  }
}

// Also flag section content that says "Label the map/plan/diagram below"
// but has no MAP_LABELING questions or no image.
const instructionMissing: { file: string; part: string; snippet: string }[] = [];
for (const file of files) {
  const data = JSON.parse(fs.readFileSync(path.join(dir, file), "utf8"));
  for (const part of data.parts || []) {
    const content = String(part.content ?? "");
    if (!/label\s+the\s+(?:map|plan|diagram)\s+below/i.test(content)) continue;
    const mapQs = (part.questions || []).filter(
      (q: any) =>
        q.type === "MAP_LABELING" ||
        q.content?.variant === "MAP_LABELING" ||
        q.content?.variant === "PLAN_LABELING" ||
        q.content?.variant === "DIAGRAM_LABELING",
    );
    const fig =
      mapQs.map((q: any) => figureFrom(q, part)).find(Boolean) ||
      figureFrom({ content: {}, mediaUrl: null }, part);
    if (!fig) {
      instructionMissing.push({
        file,
        part: String(part.title ?? part.order ?? "?"),
        snippet: content.match(/Questions?\s+\d+[\s\S]{0,80}label\s+the\s+(?:map|plan|diagram)\s+below/i)?.[0]?.replace(/\s+/g, " ") ?? "label below",
      });
    }
  }
}

console.log("=== MAP_LABELING questions missing figure ===");
console.log(JSON.stringify(missingGroups, null, 2));
console.log("\nGroups:", missingGroups.length);
console.log("Missing Q count:", missingGroups.reduce((n, g) => n + g.numbers.length, 0));
console.log("OK Q count:", okCount);
console.log("Total MAP_* Q:", mapQCount);
console.log("\n=== Instruction 'label ... below' with no figure ===");
console.log(JSON.stringify(instructionMissing, null, 2));

// Check which map image files exist on disk for missing tests
const uploads = path.join(process.cwd(), "public", "uploads", "images");
const mapFiles = fs.existsSync(uploads)
  ? fs.readdirSync(uploads).filter((f) => /map|plan|diagram/i.test(f)).sort()
  : [];
console.log("\n=== Available map/plan images in public/uploads/images ===");
console.log(mapFiles.join("\n"));
