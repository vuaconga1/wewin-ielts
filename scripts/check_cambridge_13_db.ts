import { config } from "dotenv";
import path from "node:path";
config({ path: path.resolve(".env") });

async function main() {
  const { prisma } = await import("../src/lib/prisma");

  const slugs = [
    "test-43-listening",
    "test-43-reading",
    "test-44-listening",
    "test-44-reading",
    "test-45-listening",
    "test-45-reading",
    "test-46-listening",
    "test-46-reading",
  ];

  console.log("=== Checking Cambridge 13 in Database ===");
  let errors = 0;

  for (const slug of slugs) {
    const test = await prisma.test.findUnique({
      where: { slug },
      include: {
        sections: {
          orderBy: { order: "asc" },
          include: {
            questions: { orderBy: { order: "asc" } },
          },
        },
        media: true,
      },
    });

    if (!test) {
      console.error(`[ERROR] Test not found in DB: ${slug}`);
      errors++;
      continue;
    }

    const totalQuestions = test.sections.reduce((sum, s) => sum + s.questions.length, 0);
    const mediaCount = test.media.length;
    console.log(
      `✓ ${test.slug} | id=${test.id} | status=${test.status} | skill=${test.skill} | examType=${test.examType} | sections=${test.sections.length} | totalQ=${totalQuestions} | media=${mediaCount}`
    );

    if (totalQuestions !== 40) {
      console.error(`  [ERROR] Total questions is ${totalQuestions}, expected 40!`);
      errors++;
    }
    if (test.skill === "LISTENING" && mediaCount !== 4) {
      console.error(`  [ERROR] Expected 4 MediaAssets for LISTENING, got ${mediaCount}`);
      errors++;
    }
  }

  await prisma.$disconnect();
  if (errors > 0) process.exit(1);
}

main().catch(async (e) => {
  console.error(e);
  process.exit(1);
});
