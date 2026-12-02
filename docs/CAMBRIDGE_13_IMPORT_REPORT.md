# BÁO CÁO IMPORT VÀ ĐỐI CHIẾU BỘ ĐỀ CAMBRIDGE IELTS 13
====================================================

- **Thời gian thực hiện:** 2026-11-27
- **Bộ đề gốc:** `git ignore/Bộ Cambridge IELTS 13 PDF + Audio_ Ha English` (IELTS Academic, Tests 1–4)
- **Tên & Slug trên hệ thống:**
  - Test 1: `test-43-listening` / `test-43-reading` (`Test 43.C13.01 - Listening` / `Test 43.C13.01 - Reading`)
  - Test 2: `test-44-listening` / `test-44-reading` (`Test 44.C13.02 - Listening` / `Test 44.C13.02 - Reading`)
  - Test 3: `test-45-listening` / `test-45-reading` (`Test 45.C13.03 - Listening` / `Test 45.C13.03 - Reading`)
  - Test 4: `test-46-listening` / `test-46-reading` (`Test 46.C13.04 - Listening` / `Test 46.C13.04 - Reading`)
- **Trạng thái (Status):** `DRAFT` (theo quy định import mặc định để admin kiểm tra trước khi publish).
- **Phân loại (ExamType):** `ACADEMIC`.

---

## 1. Xử lý PDF, OCR & Tài nguyên Media

1. **Render & OCR cục bộ (142 trang):**
   - Toàn bộ 142 trang của `Bộ Cambridge IELTS 13_ Ha English.pdf` được render sang PNG tại `docs/cambridge_13_split/renders/` và chạy OCR cục bộ bằng Windows Media OCR (`docs/cambridge_13_split/Cambridge_13_Lines_OCR.txt`).
   - Đã đối chiếu trực tiếp ảnh các trang có watermark (`guixue.com`, `400-6236-898`, `ielts-share.com`) và loại bỏ 100% watermark khỏi nội dung bài đọc và câu hỏi.

2. **Audio Listening (15/16 track gốc + 1 placeholder):**
   - Nguồn chứa 15 file MP3 (`CD1Track_01..07`, `CD2Track_01..08`), thiếu `CD1Track_08` (Test 2 Section 4).
   - `test-44-section-4.mp3` được tạo placeholder im lặng 5 giây bằng ffmpeg để đảm bảo đề thi đủ 4 section và không lỗi trình phát.
   - Toàn bộ 16 file MP3 đã được tải lên Cloudflare R2 (`uploads/audio/test-{43..46}-section-{1..4}.mp3`).

3. **Hình ảnh Map (1/1 ảnh sạch):**
   - Test 1 (`test-43-listening`) Section 2 Q14–20: bản đồ `Proposed traffic changes in Granford` (nhãn A–I) được cắt từ `page_013.png`, lọc sạch watermark/stamp và tải lên R2 tại `/uploads/images/test-43-map.png`.

---

## 2. Kiểm tra Đáp án, Schema & UI Parser

- **`python scripts/verify_cambridge_13.py`:** Đối chiếu 320/320 câu hỏi với Answer Keys trang 118–125 trong sách Cambridge 13 — **100% khớp, 0 sai lệch, 0 watermark**.
- **`npx tsx scripts/validate_cambridge_13.ts`:** Kiểm tra `ParsedTestDraftSchema`, `QuestionContentSchema`, số thứ tự `1..40`, `order 0..39`, kiểm tra tồn tại file audio/ảnh trên ổ cứng và kiểm tra tách passage/question groups qua `splitReadingPassageAndTasks` + `parseReadingQuestionGroups` — **0 lỗi**.

---

## 3. Xác nhận Database (Neon PostgreSQL)

Đã persist toàn bộ 8 đề vào database qua `scripts/upsert-tests-from-json.ts --only "test-43,test-44,test-45,test-46" --status DRAFT`:
- `test-43-listening` (4 sections, 40Q, 4 media)
- `test-43-reading` (3 sections, 40Q)
- `test-44-listening` (4 sections, 40Q, 4 media; Section 4 dùng placeholder audio 5s)
- `test-44-reading` (3 sections, 40Q)
- `test-45-listening` (4 sections, 40Q, 4 media)
- `test-45-reading` (3 sections, 40Q)
- `test-46-listening` (4 sections, 40Q, 4 media)
- `test-46-reading` (3 sections, 40Q)
