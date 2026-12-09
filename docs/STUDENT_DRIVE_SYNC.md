# Đồng bộ tài khoản học viên từ Google Drive (VPS)

Mỗi ngày **03:00** (giờ VN), máy chủ đọc danh sách học viên trên Drive rồi cập nhật Postgres trên VPS cho khớp.

**Nguồn sự thật (roster lớp):** Google Drive Active + XVNT  
**Database:** Postgres trên VPS (`wewin_ielts`) — đúng data đang chạy trên web  
**Không dùng:** Vercel Cron, Neon

## Máy chủ

| Mục | Giá trị |
|---|---|
| App | `/var/www/wewin-ielts` |
| PM2 | `wewin-ielts` |
| DB | `127.0.0.1:5432/wewin_ielts` |

Chi tiết deploy: [DEPLOY_VPS.md](./DEPLOY_VPS.md)

## Drive quét

| Folder | ID |
|---|---|
| Active | `1OrcBkqX9NsCe4fEOZhnDiLvMqsx9XMAK` |
| XVNT | `1-LvH6W3__YXUdmQ3bystay1hvwJ09WIf` |

**Không quét** folder NTL.

Mỗi file lớp `WeWIN01__CLASS__WWxxxxx`: sheet **`DiemDanh`**, cột **Mã HV** + **Họ Tên**; tên lớp = mã `WWxxxxx` trong tên file.

## Quy tắc

| Tình huống | Việc làm |
|---|---|
| HV mới trên Drive | Tạo tài khoản, mật khẩu `123`, trạng thái ACTIVE |
| Đổi tên / lớp / học nhiều lớp | Cập nhật tên + lớp; **không** đổi mật khẩu cũ |
| Không còn trong lớp Active/XVNT đang quản lý | Gỡ lớp + enrollment, `INACTIVE` (không đăng nhập được), **giữ** row DB |
| Giáo viên / admin / khách / HV không lớp / chỉ NTL | **Không đụng** |

## Env trên VPS (`.env`)

```env
DATABASE_URL="postgresql://…@127.0.0.1:5432/wewin_ielts"
GOOGLE_SERVICE_ACCOUNT_JSON="/var/www/wewin-ielts/secrets/google-service-account.json"
STUDENT_SYNC_DRIVE_FOLDER_IDS="1OrcBkqX9NsCe4fEOZhnDiLvMqsx9XMAK,1-LvH6W3__YXUdmQ3bystay1hvwJ09WIf"
STUDENT_SYNC_DEFAULT_PASSWORD="123"
```

Share **Viewer** 2 folder Drive với email service account.

Nếu chưa có SA: sync vẫn chạy bằng **export public** + danh sách file Active/XVNT trong `known-class-files.ts` (không tự thấy lớp mới). Nên đặt SA sớm.

## Chạy tay (trên VPS)

```bash
cd /var/www/wewin-ielts
npm run backup:users                     # backup users đang trên web
npm run sync:students-drive              # dry-run
npm run sync:students-drive -- --apply   # ghi DB
```

## Crontab 03:00

```cron
0 3 * * * cd /var/www/wewin-ielts && /usr/bin/npm run sync:students-drive -- --apply >> /var/log/wewin-student-sync.log 2>&1
```

## Migration cần có

```bash
cd /var/www/wewin-ielts
npx prisma migrate deploy
```

Phải có migration `accountStatus` (`ACTIVE` / `INACTIVE`).

## Sản phẩm khác (elearning / gameslib)

Sau sync Drive, các site kéo danh sách qua Hub API — xem [CAMPUS_ROSTER_HUB.md](./CAMPUS_ROSTER_HUB.md). Không SSO, không sync mật khẩu.
