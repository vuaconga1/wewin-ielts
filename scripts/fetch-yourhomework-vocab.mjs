const sets = [
  { n: 1, title: "TỪ VỰNG IELTS – CHỦ ĐỀ CÔNG NGHỆ", id: "493865211" },
  { n: 2, title: "TỪ VỰNG IELTS CHỦ ĐỀ MÔI TRƯỜNG", id: "276765809" },
  { n: 3, title: "TỪ VỰNG IELTS CHỦ ĐỀ KHOA HỌC", id: "039105461" },
  { n: 4, title: "IELTS BAND 7.0 VOCAB 01", id: "794300172" },
  { n: 5, title: "IELTS BAND 7.0 VOCAB 02", id: "777498404" },
  { n: 6, title: "IELTS BAND 7.0 VOCAB 03", id: "097209788" },
  { n: 7, title: "IELTS BAND 7.0 VOCAB 04", id: "461687698" },
  { n: 8, title: "IELTS BAND 7.0 VOCAB 05", id: "930748369" },
  { n: 9, title: "IELTS BAND 7.0 VOCAB 06", id: "162968509" },
  { n: 10, title: "IELTS BAND 7.0 VOCAB 07", id: "038194557" },
  { n: 11, title: "IELTS BAND 7.0 VOCAB 08", id: "132236741" },
  { n: 12, title: "IELTS BAND 7.0 VOCAB 09", id: "449875565" },
  { n: 13, title: "IELTS BAND 7.0 VOCAB 10", id: "232064712" },
  { n: 14, title: "IELTS BAND 7.0 VOCAB 11", id: "760480610" },
  { n: 15, title: "IELTS BAND 7.0 VOCAB 12", id: "985241378" },
  { n: 16, title: "IELTS BAND 8.0 VOCABULARY – SET 01", id: "654710113" },
  { n: 17, title: "IELTS BAND 8.0 VOCABULARY – SET 02", id: "174555674" },
  { n: 18, title: "IELTS BAND 8.0 VOCABULARY – SET 03", id: "175086844" },
  { n: 19, title: "IELTS BAND 8.0 VOCABULARY – SET 04", id: "004252866" },
  { n: 20, title: "IELTS BAND 8.0 VOCABULARY – SET 05", id: "184608612" },
  { n: 21, title: "IELTS BAND 8.0 VOCABULARY – SET 06", id: "269205544" },
  { n: 22, title: "IELTS BAND 8.0 VOCABULARY – SET 07", id: "771150054" },
  { n: 23, title: "IELTS BAND 8.0 VOCABULARY – SET 08", id: "865487569" },
  { n: 24, title: "IELTS BAND 8.0 VOCABULARY – SET 09", id: "209963076" },
  { n: 25, title: "IELTS BAND 8.0 VOCABULARY – SET 10", id: "047281285" },
];

import { writeFileSync, readFileSync, existsSync } from "node:fs";

const out = [];
for (const s of sets) {
  const url = `https://yourhomework.net/api/v1/vocab/${s.id}/activity-data`;
  console.log(`fetch ${s.n}: ${s.title} (${s.id})`);
  const res = await fetch(url, { headers: { "User-Agent": "Mozilla/5.0" } });
  if (!res.ok) {
    console.error(`  FAIL ${res.status}`);
    continue;
  }
  const j = await res.json();
  console.log(`  ok items=${j.items?.length} title=${j.vocabTitle}`);
  out.push({ ...s, data: j });
  await new Promise((r) => setTimeout(r, 300));
}

writeFileSync("data/yourhomework_vocab_raw.json", JSON.stringify(out, null, 2), "utf8");
console.log(`saved ${out.length} sets, total words=${out.reduce((a, s) => a + (s.data.items?.length || 0), 0)}`);
