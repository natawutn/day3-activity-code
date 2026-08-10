# IT Ticket Tracker (MVP)

เว็บแอปพลิเคชันสำหรับรับแจ้งและติดตามปัญหาด้านไอทีภายในองค์กร ผู้ใช้สามารถสร้าง Ticket ดูรายการ กรองตามสถานะ อัปเดตสถานะ และดูจำนวน Ticket แยกตามสถานะได้จากหน้าเดียว

ข้อมูลทั้งหมดเก็บอยู่ในหน่วยความจำของ Backend process และจะเริ่มใหม่เมื่อหยุดหรือ restart Backend

## ความสามารถของ MVP

- สร้าง Ticket พร้อม `title`, `description`, `category` และ `priority`
- ดูรายการ Ticket ที่แสดงข้อมูลครบทั้งหก fields
- กรองรายการด้วยสถานะ `Open`, `In Progress` หรือ `Resolved`
- อัปเดต Ticket เป็นสถานะใดก็ได้ในสามสถานะที่รองรับ
- ดู Summary counts ของแต่ละสถานะ
- แสดง loading, empty, validation และ API error states บน Frontend

## Tech Stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3.9+, FastAPI, Pydantic, Uvicorn |
| Data store | In-memory Python list |
| Frontend | HTML, Tailwind CSS ผ่าน CDN, Vanilla JavaScript |
| Testing | pytest, FastAPI `TestClient`/HTTPX |
| Dependency management | uv และ `uv.lock` |

## Project Structure

```text
.
├── apps/
│   └── backend/
│       ├── config.py                # Seed-data configuration
│       ├── main.py                  # FastAPI app factory
│       ├── router/
│       │   └── tickets.py           # HTTP API adapters
│       ├── schemas/
│       │   └── ticket.py            # Pydantic models และ enums
│       ├── seed.py                  # Initial seed tickets
│       └── services/
│           └── ticket_service.py    # Business logic และ in-memory state
├── docs/
│   ├── requirements.md
│   ├── system-design.md
│   └── test-plan.md
├── frontend/
│   ├── index.html                   # Single-page UI และ Tailwind CDN
│   └── app.js                       # API calls และ browser interactions
├── tests/
│   ├── integration/                 # FastAPI endpoint tests
│   ├── unit/                        # Schema, config และ service tests
│   └── helpers.py
├── pyproject.toml
├── requirements.txt
└── uv.lock
```

## การติดตั้ง Dependencies

ต้องมี Python 3.9 ขึ้นไป และรันคำสั่งจาก project root

### วิธีแนะนำ: uv

```bash
uv sync --extra test
```

คำสั่งนี้ใช้ dependency versions จาก `uv.lock` และติดตั้ง test dependencies ด้วย

### ทางเลือก: pip

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

บน Windows ให้ activate environment ด้วย `.venv\Scripts\activate` แทน

## การรันระบบ

Backend และ Frontend ใช้คนละ process ให้เปิด terminal สองหน้าต่างและรันคำสั่งจาก project root

### 1. รัน Backend

```bash
uv run uvicorn apps.backend.main:create_app --factory --host 127.0.0.1 --port 8000
```

Backend เปิด seed data เป็นค่าเริ่มต้น โดยมี Ticket ตัวอย่างหนึ่งรายการต่อสถานะ หากต้องการเริ่มด้วยรายการว่าง:

```bash
IT_TICKET_SEED_DATA=false uv run uvicorn apps.backend.main:create_app --factory --host 127.0.0.1 --port 8000
```

`IT_TICKET_SEED_DATA` รองรับค่าเปิด `true`, `1`, `yes`, `on` และค่าปิด `false`, `0`, `no`, `off` โดยไม่สนตัวพิมพ์เล็ก–ใหญ่

### 2. รัน Frontend

เปิดอีก terminal แล้วใช้ `frontend/` เป็น document root โดยตรง:

```bash
python3 -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

อย่าใช้ project root เป็น document root และอย่าใช้ port `8000` สำหรับ Frontend เพราะ Frontend เรียก Backend ที่ `http://localhost:8000` อยู่แล้ว

## URLs

| รายการ | URL |
| --- | --- |
| Frontend | [http://localhost:5500/index.html](http://localhost:5500/index.html) |
| Backend API base | [http://localhost:8000/api](http://localhost:8000/api) |
| FastAPI interactive docs | [http://localhost:8000/docs](http://localhost:8000/docs) |
| OpenAPI schema | [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json) |

## API Endpoints

| Method | Path | หน้าที่ |
| --- | --- | --- |
| `POST` | `/api/tickets` | สร้าง Ticket ใหม่ |
| `GET` | `/api/tickets` | ดู Ticket ทั้งหมด หรือกรองด้วย query `status` |
| `GET` | `/api/tickets/summary` | ดูจำนวน Ticket แยกตามสถานะ |
| `GET` | `/api/tickets/{ticket_id}` | ดู Ticket จาก ID |
| `PATCH` | `/api/tickets/{ticket_id}/status` | อัปเดตสถานะ Ticket |

ค่า enum เป็น case-sensitive:

- Category: `Hardware`, `Software`, `Network`, `Account`
- Priority: `Low`, `Medium`, `High`
- Status: `Open`, `In Progress`, `Resolved`

## การรัน Tests

ติดตั้ง test dependencies ก่อนด้วย `uv sync --extra test` แล้วรัน:

```bash
uv run pytest -q --tb=short
```

ตรวจสอบรายการ tests โดยไม่รัน:

```bash
uv run pytest --collect-only -q
```

ชุดทดสอบประกอบด้วย 60 test case IDs ตาม test plan และขยายเป็น 116 pytest cases ผ่าน parameterization

## Known Limitations

- ข้อมูลเก็บใน memory เท่านั้นและหายเมื่อ Backend restart
- ไม่มี database หรือ persistence ระหว่าง process
- ไม่มี authentication, authorization หรือ role-based access control
- ไม่มี delete, pagination, sorting หรือ search
- ไม่มี Ticket detail page หรือ audit history
- Ticket ID รองรับตั้งแต่ `TKT-001` ถึง `TKT-999` เท่านั้น
- Frontend กำหนด Backend URL เป็น `http://localhost:8000` และต้องรัน static server แยกบน port `5500`
- Tailwind CSS โหลดผ่าน CDN จึงต้องเข้าถึง CDN เพื่อให้ style แสดงครบ
- ยังไม่มี production deployment configuration

## เอกสารอ้างอิง

- [Product requirements](docs/requirements.md)
- [Technical system design](docs/system-design.md)
- [Test plan](docs/test-plan.md)
