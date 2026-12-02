# Cambridge IELTS 14 Import Report

- **Source Pack**: `_LOCAL_cambridge_packs_DO_NOT_DEPLOY/Bộ Cambridge IELTS 14 PDF + Audio_ Ha English`
- **Imported Slugs**: `test-47` to `test-50` (`Test 47.C14.01` – `Test 50.C14.04`) across all 4 skills (`listening`, `reading`, `writing`, `speaking`) = **16 published tests** (`examType = ACADEMIC`, `status = PUBLISHED`).
- **Generators**:
  - `scripts/c14_c15_helpers.py`
  - `scripts/cambridge_14_t1.py` .. `scripts/cambridge_14_t4.py`
  - `scripts/build_cambridge_14.py`

## Asset & Data Summary

| Test | Title | Listening Q / Audio | Listening Map | Reading Q | Writing Tasks / Chart | Speaking Parts |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `test-47` | `Test 47.C14.01` | 40 Q / 4 `.m4a` | — | 40 Q | 2 tasks / `test-47-writing-task1.png` | 3 parts |
| `test-48` | `Test 48.C14.02` | 40 Q / 4 `.m4a` | `test-48-map.png` | 40 Q | 2 tasks / `test-48-writing-task1.png` | 3 parts |
| `test-49` | `Test 49.C14.03` | 40 Q / 4 `.m4a` | — | 40 Q | 2 tasks / `test-49-writing-task1.png` | 3 parts |
| `test-50` | `Test 50.C14.04` | 40 Q / 4 `.m4a` | — | 40 Q | 2 tasks / `test-50-writing-task1.png` | 3 parts |

## Notable Fixes Applied

- **Audio container & trim**: Pack `.mp3` files contained MP4/M4A HE-AAC (`ftypM4A `) streams and were remuxed as `.m4a` (`public/uploads/audio/test-{47..50}-section-{1..4}.m4a`). Track `C14T2S4` contained `C14T3S1` appended after `515.39s` and was trimmed to `00:08:34.02` (`4,158,847 B`) in `test-48-section-4.m4a`.
- **OCR recoveries verified against book PNGs**:
  - `test-48-reading` Passage 2: restored missing paragraph label `I`.
  - `test-49-reading` Passage 1: restored paragraph label `I` (`The Jacksonian view...`).
  - Currency gaps normalized (`£ 4 ...`, `$ ...`) and `Passage X below.` PDF headers stripped from passage openers.

## Verification

- `python scripts/build_cambridge_14.py`: generated 16 JSON files with `verify_lr_integrity` verifying 320/320 Listening + Reading keys against Answer Keys (pp. 91–98).
- `npx tsx --tsconfig scripts/tsconfig.render.json scripts/validate_c14_c15.ts --remote`: validated Zod schemas, `normalizeTestMapLabelLayouts`, SSR left-right HTML contract, Passage title parsing, Neon DB `PUBLISHED` state, `MediaAsset` rows (4 `AUDIO` per Listening test), and HTTP 200 on R2 media URLs.
