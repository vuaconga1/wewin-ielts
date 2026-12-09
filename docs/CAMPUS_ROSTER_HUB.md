# Campus roster Hub (IELTS → elearning / gameslib)

IELTS giữ sổ học viên/lớp (Drive sync). Hai sản phẩm kia **kéo danh sách** qua API — **không SSO**, **không đồng bộ mật khẩu**.

## API

`GET /api/hub/roster`

**Auth:** `Authorization: Bearer WEWIN_HUB_API_KEY` (≥16 ký tự, cùng key các site hub)  
hoặc session ADMIN trên IELTS.

**Query**

| Param | Ý nghĩa |
|-------|---------|
| `classCode` | `WW00280` — chỉ HV có lớp này |
| `status` | `ACTIVE` \| `INACTIVE` \| `ALL` (mặc định ALL) |
| `username` | đúng mã HV |
| `since` | ISO time — `updatedAt >= since` |
| `cursor` | username trang trước (phân trang asc) |
| `take` | 1–500, mặc định 500 |

**Response**

```json
{
  "students": [
    {
      "username": "WeWIN01-HV-12345",
      "fullName": "Nguyen Van A",
      "classCodes": ["WW00280"],
      "accountStatus": "ACTIVE",
      "updatedAt": "2026-12-09T06:00:00.000Z"
    }
  ],
  "nextCursor": null,
  "count": 1
}
```

Không có `password` / hash.

## Consumer

- **elearning** (`GameTracNghiem`): `npm run sync:roster-ielts` trong `web/`
- **gameslib** (`wewin-cambrigde`): `pnpm sync:roster-ielts` trong `backend/`

Env consumer:

```env
IELTS_HUB_BASE_URL="https://ielts.wewin.edu.vn"
WEWIN_HUB_API_KEY="same-as-ielts"
```

Khớp user bằng `username` = mã HV; mật khẩu local **giữ nguyên**.

## Cron gợi ý (sau Drive sync IELTS 03:00)

```cron
30 3 * * * cd /path/to/elearning/web && npm run sync:roster-ielts
30 3 * * * cd /path/to/gameslib/backend && pnpm sync:roster-ielts
```
