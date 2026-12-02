# Cambridge IELTS 15 Import Report

- **Source Pack**: `_LOCAL_cambridge_packs_DO_NOT_DEPLOY/Bộ Cambridge IELTS 15 PDF + Audio_ Ha English`
- **Imported Slugs**: `test-51` to `test-54` (`Test 51.C15.01` – `Test 54.C15.04`) across all 4 skills (`listening`, `reading`, `writing`, `speaking`) = **16 published tests** (`examType = ACADEMIC`, `status = PUBLISHED`).
- **Generators**:
  - `scripts/c14_c15_helpers.py`
  - `scripts/cambridge_15_t1.py` .. `scripts/cambridge_15_t4.py`
  - `scripts/build_cambridge_15.py`

## Asset & Data Summary

| Test | Title | Listening Q / Audio | Listening Map | Reading Q | Writing Tasks / Chart | Speaking Parts |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `test-51` | `Test 51.C15.01` | 40 Q / 4 `.m4a` | — | 40 Q | 2 tasks / `test-51-writing-task1.png` | 3 parts |
| `test-52` | `Test 52.C15.02` | 40 Q / 4 `.m4a` | `test-52-map.png` | 40 Q | 2 tasks / `test-52-writing-task1.png` | 3 parts |
| `test-53` | `Test 53.C15.03` | 40 Q / 4 `.m4a` | — | 40 Q | 2 tasks / `test-53-writing-task1.png` | 3 parts |
| `test-54` | `Test 54.C15.04` | 40 Q / 4 `.m4a` | `test-54-map.png` | 40 Q | 2 tasks / `test-54-writing-task1.png` | 3 parts |

## Notable Fixes Applied

- **Book & OCR details verified against PNGs & Answer Keys (pp. 120–127)**:
  - `test-51-listening` Part 4 Q38: formatted `'38 ............... rainforest'` so `INLINE_BLANK_RE` renders `[38]` inline inside quotes.
  - `test-51-reading` Q33–37: restored missing box option `A Peter Fleming`.
  - `test-52-reading` Q32–36: reconstructed 3-column word bank (`A laughter`–`H amusing`) from `page_048.png`.
  - `test-54-reading` Q7: configured `leaves (and) bark` acceptable answers covering either order and separator variants for 1 mark; Q27–31 word box matched printed `A–I` options (`D, E, F, H, B`).
  - Restored compound hyphens split by line wraps (`self-driving`, `de-extinction`, `mammoth-like`, `middle-income`, `survival-relevant`, `high- and low-frequency`, `non-Silbo`), fixed merged `of the`/`off the` OCR tokens, and stripped `Passage X below.` headers.

## Verification

- `python scripts/build_cambridge_15.py`: generated 16 JSON files with `verify_lr_integrity` verifying 320/320 Listening + Reading keys against Answer Keys (pp. 120–127).
- `npx tsx --tsconfig scripts/tsconfig.render.json scripts/validate_c14_c15.ts --remote`: validated Zod schemas, `normalizeTestMapLabelLayouts`, SSR left-right HTML contract, Passage title parsing, Neon DB `PUBLISHED` state, `MediaAsset` rows (4 `AUDIO` per Listening test), and HTTP 200 on R2 media URLs.
