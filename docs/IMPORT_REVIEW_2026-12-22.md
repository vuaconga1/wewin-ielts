# Bàn giao rà soát đề IELTS ngày 22/12/2026

Dự án WeWin IELTS tại D:/tin/wewin-ielts. Người dùng yêu cầu rà soát tất cả đề, sửa lỗi và ngăn tái diễn. [Danh sách ban đầu](https://docs.google.com/document/d/1qPPlXc0nUjtyn7a4XnjbePXTPPbXUkRmBd5qU9K9XQQ/edit). [Báo cáo trước sửa](../data/audits/kiem-tra-ielts-2026-12-22.html) và [489 dòng có trạng thái sau sửa](../data/audits/kiem-tra-ielts-2026-12-22-sau-sua.csv). Các dòng bao gồm cả nghi vấn và đề đang ẩn.

## Đã thực hiện

- Đã ghi và đọc lại 85 đề trên DB cấu hình trong .env, đồng bộ 57 file JSON tương ứng. Giữ ID, trạng thái và lịch sử. Không chạy lại script tmp/apply*. Bản trước và sau ở tmp/original-review.json, tmp/final-db.json chỉ có trên máy này. Không đưa bản sao DB hay .env lên git.
- Đã sửa lựa chọn, ảnh, câu bị lẫn, OCR, mã trang, khóa và 59 cặp chấm trùng. Test 54 Listening câu 17–18 là A và D theo Cambridge 15 Test 4 trang 115, 125. Test 6 Reading 37–40 đã lưu flow chart vào dữ liệu. Test 38 Reading đã đưa hướng dẫn về đúng câu 1–6.
- Đối chiếu được một phần Cambridge 13, 15, 16, 17 từ PDF/ảnh quét. Một số phần dùng đề trùng nội dung và khóa. Writing 12, 14 và Reading 14 câu 24–25 đã biên tập theo hình hoặc bài đọc hiện có, chưa xác nhận nguyên văn. Soát lại OCR đặc biệt Reading 43–46.
- Mã UI khôi phục 508 nhãn chủ đề Speaking trên 102 phần, sửa tách nhóm và chữ hoa. Mã nguồn chưa triển khai. Có thay đổi khác sẵn trong workspace, không reset hoặc commit gộp.

## Kiểm tra và việc còn lại

- Chrome headless trên HTML render từ component, 1.687 trạng thái mỗi cỡ 390 và 1366 px. 10.660 ô Reading/Listening, không phát hiện tràn ngang hoặc ảnh không tải trong lần mô phỏng. Không thay thế kiểm tra trực tiếp web sau triển khai. Dữ liệu kiểm tra ở tmp/ui1366.json và tmp/ui390.json.
- npm run audit:import quét 160 JSON local. npm run audit:import -- --db --media quét 386 đề, 1.225 phần, 230 cặp. Lần chạy có 103 cảnh báo lỗi, mã thoát 1. Gồm 89 URL 404 của Real IELTS VOL 3–5, 12 đề Listening General 11/12/18 đang ẩn thiếu audio (48 phần), 2 đề Reading VOL 1 Test 7 và 9 thiếu câu 27. Máy không có ổ E nguồn cũ. Cần PDF, keys và audio gốc. Đã nối lại 27 phần có bản trùng tải được, cần nghe xác minh.
- Lọc CSV theo “Cần bản gốc” để xem 14 dòng gồm hai câu khuyết, sơ đồ VOL 1 Test 7 và 11 nghi vấn khóa chưa thấy nguyên cụm. Đây chưa phải 14 lỗi đã xác nhận. Không cộng dồn với báo cáo tự động.
- Chạy npx tsc --noEmit, npx tsx scripts/test-import-quality.ts, npx tsx scripts/test-reading-passage-chrome.ts và npx tsx scripts/test-teacher-review.ts. Kiểm tra lại sau mỗi sửa. Chỉ triển khai khi được yêu cầu.
