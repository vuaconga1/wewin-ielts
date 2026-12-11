-- Distinct question types per test for lean catalog filters (no Question.content).
ALTER TABLE "Test" ADD COLUMN IF NOT EXISTS "questionTypes" JSONB;
