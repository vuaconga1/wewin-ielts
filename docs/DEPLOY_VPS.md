# Deploy Wewin IELTS trên VPS

Production hiện chạy trên **VPS** (PM2 + Nginx + Postgres local), không dùng Vercel / Neon.

## Máy chủ (đã xác nhận)

| Mục | Giá trị |
|---|---|
| Host | `27.0.15.229` |
| App path | `/var/www/wewin-ielts` |
| Process | PM2 `wewin-ielts` |
| Database | Postgres `127.0.0.1:5432/wewin_ielts` |
| Nginx | site `wewin-ielts` |

## Cập nhật code

Trên VPS:

```bash
cd /var/www/wewin-ielts
git pull origin main   # hoặc rsync từ máy dev
npm ci
npx prisma migrate deploy
npx prisma generate
npm run build
pm2 restart wewin-ielts
```

## Env chính

File `/var/www/wewin-ielts/.env`:

- `DATABASE_URL=postgresql://…@127.0.0.1:5432/wewin_ielts`
- `SESSION_SECRET=…`
- Media: `R2_PUBLIC_BASE_URL` (CDN) nếu dùng R2
- Sync học viên: xem [STUDENT_DRIVE_SYNC.md](./STUDENT_DRIVE_SYNC.md)

## Backup DB / users

```bash
cd /var/www/wewin-ielts
npm run backup:users
# → tmp/db-backups/users-backup_*.json
```

Sao Postgres đầy đủ (tuỳ chọn):

```bash
pg_dump -U wewin -d wewin_ielts -Fc -f /root/backups/wewin_ielts_$(date +%F).dump
```

## Không còn

- Deploy / cron Vercel
- Neon connection cho production
