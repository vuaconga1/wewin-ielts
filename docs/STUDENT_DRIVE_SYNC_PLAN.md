# Plan: Daily student sync from Drive (VPS)

**Status:** implemented — ops trên VPS  
**Backup production:** chạy `npm run backup:users` trên `/var/www/wewin-ielts`  
**Docs ops:** [STUDENT_DRIVE_SYNC.md](./STUDENT_DRIVE_SYNC.md) · [DEPLOY_VPS.md](./DEPLOY_VPS.md)

## Mục tiêu

03:00 VN: quét Drive Active + XVNT (`DiemDanh`) → diff Postgres VPS → create / update / inactive.

## Phạm vi Drive

- ✅ Active + XVNT  
- ❌ NTL  

## Hành vi

| Event | Action |
|---|---|
| New HV | CREATE STUDENT, password `123`, ACTIVE |
| Name/class change / multi-class | UPDATE; password unchanged |
| Left all managed classes | classCode null, delete WW enrollments, `accountStatus=INACTIVE` (login blocked); no DELETE |
| Teacher / admin / visitor / no-class student / NTL-only | untouched |
| Class file added / removed / returned | classroom created / archived / reopened |

Offboard only if user is HV-cohort STUDENT **and** current `classCode` intersects class codes scanned this run (protects NTL-only / no-class).

## Kiến trúc (VPS)

```
crontab 03:00
  → cd /var/www/wewin-ielts
  → npm run sync:students-drive -- --apply
       → src/lib/students/drive-sync/*
       → Postgres 127.0.0.1/wewin_ielts
```

Optional HTTP: `GET /api/cron/sync-students-from-drive` + `Authorization: Bearer CRON_SECRET` (localhost curl). **Không** dùng Vercel Cron.

## Schema

`User.accountStatus` enum `ACTIVE | INACTIVE` (default ACTIVE). Login rejects INACTIVE.

## Quyết định đã khóa

1. Inactive (not VISITOR); keep DB row; block login  
2. No NTL folder  
3. VPS crontab (not Vercel)  
4. New password `123`; never change existing passwords  
5. Remove ClassEnrollment for left WW classes  
6. Never delete teachers/guests/admins  

## Definition of Done

- [x] Migration `accountStatus`  
- [x] Sync lib + CLI + optional API  
- [x] Docs VPS (no Vercel/Neon production path)  
- [x] SA JSON on VPS + folder shared  
- [x] Crontab installed on VPS  
- [x] Dry-run then apply against **VPS** DB  
- [x] Classes follow the folder: create / archive / reopen (see STUDENT_DRIVE_SYNC.md)  
