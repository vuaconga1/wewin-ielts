# Làm việc với đề IELTS

Trước khi sửa hoặc import đề, đọc [quy trình](docs/HUONG_DAN_IMPORT_DE_IELTS.md), [định dạng](docs/IMPORT_GUIDE.md) và [nhật ký rà soát](docs/IMPORT_REVIEW_2026-12-22.md).

- Lưu nguồn, số trang, slug, phần, câu và bằng chứng trước/sau. Không suy đoán khóa hay gắn audio chỉ vì trùng số thứ tự.
- Dùng checkImportQuality trước khi ghi. Không dùng force hoặc script ghi thẳng để bỏ qua lỗi. Với đề đã có lượt làm, cập nhật tại chỗ và bảo toàn ID.
- Chạy npx tsx scripts/test-import-quality.ts và npm run audit:import -- data/tests/<slug>.json. Sau khi lưu, chạy npm run audit:import -- --db --media và so với nhật ký. Đừng đưa đề thiếu nguồn lên PUBLISHED.
- Kiểm tra giao diện thật ở 390 và 1366 px, đọc đối chiếu từng nhóm và nghe các đoạn audio. Ghi các phần chưa xác minh. Mỗi lỗi mới cần thêm ca kiểm thử và cập nhật hướng dẫn.
