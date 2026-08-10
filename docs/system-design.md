# IT Ticket Tracker (MVP) — Technical System Design

เอกสารนี้แปลง Requirement จาก `docs/requirements.md` เป็นแบบออกแบบที่พร้อมนำไปพัฒนา โดยใช้ Python, FastAPI, Pydantic, in-memory Python list, HTML, Tailwind CSS และ Vanilla JavaScript เท่านั้น

## 1. Module Overview

ระบบเป็น web application แบบหน้าเดียวที่ FastAPI ให้บริการทั้ง HTTP API และ static frontend จาก origin เดียวกัน จึงไม่ต้องกำหนด CORS สำหรับ MVP ข้อมูล Ticket อยู่ในหน่วยความจำของ process และจะหายเมื่อ process restart

### Module และ interface

| Module | หน้าที่ | Interface ที่เปิดให้ caller ใช้ |
| --- | --- | --- |
| Application | ประกอบ FastAPI app, service instance, router และ static frontend | `create_app(seed_data_enabled: bool \| None = None) -> FastAPI` |
| Configuration | resolve explicit argument และ environment สำหรับการเปิด seed data | `resolve_seed_data_enabled(explicit: bool \| None = None) -> bool` |
| Seed data | สร้าง initial Ticket list ใหม่สำหรับแต่ละ app instance | `build_seed_tickets() -> list[TicketRead]` |
| Router | เป็น HTTP adapter แปลง request/response และ HTTP error โดยไม่เก็บ business logic | HTTP endpoints ภายใต้ `/api` |
| Schemas | กำหนดชนิดข้อมูล ชุดค่าที่อนุญาต และ request/response validation | Pydantic models และ string enums |
| `TicketService` | จัดการ in-memory state, สร้าง ID, ค้นหา, filter, update status, summary และ concurrency | `create`, `list`, `get`, `update_status`, `summary` |
| Frontend | แสดง summary, form, filter และรายการ Ticket พร้อมเรียก HTTP API | หน้า `/` และ browser events |

`TicketService` เป็น seam หลักระหว่าง HTTP adapter กับ business logic เพื่อให้ router มีหน้าที่น้อย และ tests สามารถตรวจพฤติกรรมเดียวกับที่ HTTP endpoints ใช้งานได้ แต่ละ app instance ต้องมี service instance ของตนเอง ห้ามใช้ mutable global list ร่วมกัน

### State และ concurrency

- Service รับ initial Ticket list ผ่าน constructor และคัดลอก list ก่อนใช้งาน เพื่อไม่แก้ไขข้อมูลของ caller
- Operation ที่เปลี่ยน state ได้แก่ create และ update status ต้องทำภายใต้ lock เดียวกัน
- ขั้นตอนหา ID ถัดไปและ append Ticket ต้องอยู่ภายใน critical section เดียวกัน เพื่อไม่ให้ concurrent requests ได้ ID ซ้ำ
- Summary ต้องคำนวณจาก Ticket list ปัจจุบันทุกครั้ง ไม่เก็บ counter แยก ซึ่งป้องกันยอดค้างหรือคลาดเคลื่อนหลัง update
- การอ่านคืนค่า snapshot/copy แทนการเปิด mutable list ภายในให้ caller แก้ไขโดยตรง

### Project structure

```text
.
├── apps/
│   └── backend/
│       ├── config.py               # environment และ explicit configuration resolution
│       ├── main.py                 # app factory และ router/static registration
│       ├── router/
│       │   └── tickets.py          # HTTP endpoints และ HTTP error mapping
│       ├── schemas/
│       │   └── ticket.py           # enums และ Pydantic request/response models
│       ├── seed.py                 # fresh seed-ticket factory
│       └── services/
│           └── ticket_service.py   # business logic และ in-memory operations
├── frontend/
│   ├── index.html                  # single-page UI และ Tailwind CDN
│   └── app.js                      # fetch, rendering และ browser events
└── tests/
    ├── test_ticket_api.py          # endpoint contracts และ app isolation
    └── test_ticket_service.py      # ID, state และ concurrency behavior
```

FastAPI ต้องลงทะเบียน API router ก่อน mount `frontend/` ที่ `/` ด้วย `StaticFiles(..., html=True)` มิฉะนั้น static mount อาจรับ request ของ `/api` ไปก่อน

## 2. Data Model Schema

### Enumerations

ใช้ string enum เพื่อให้ Pydantic validation และ JSON representation ตรงกับ Requirement ทุกตัวอักษร

```python
class Category(str, Enum):
    HARDWARE = "Hardware"
    SOFTWARE = "Software"
    NETWORK = "Network"
    ACCOUNT = "Account"

class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class Status(str, Enum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
```

ค่า enum เป็น case-sensitive และไม่ trim หรือ normalize เช่น `hardware`, `High ` และ `InProgress` ต้องไม่ผ่าน validation

### Pydantic models

| Model | Fields | Validation/usage |
| --- | --- | --- |
| `TicketCreate` | `title: str`, `description: str`, `category: Category`, `priority: Priority` | ทั้งหมด required; `title` และ `description` ต้องไม่เป็นค่าว่างหลังตรวจด้วย `value.strip()`; extra fields เช่น `id` และ `status` ถูก ignore และไม่นำไปใช้ |
| `TicketStatusUpdate` | `status: Status` | รับเฉพาะหนึ่งในสามสถานะ |
| `TicketRead` | `id: str`, `title: str`, `description: str`, `category: Category`, `priority: Priority`, `status: Status` | รูปข้อมูลมาตรฐานที่เก็บใน service และส่งออกจาก API |
| `SummaryResponse` | aliases/JSON keys: `Open: int`, `In Progress: int`, `Resolved: int` | ทุกค่าต้องเป็นจำนวนเต็มตั้งแต่ 0 และ response ต้องมีครบทั้งสาม key |

Validator ของ `title` และ `description` ใช้ trimmed value เพื่อตรวจว่าเป็น whitespace-only แต่คืนค่าต้นฉบับ จึงไม่เพิ่ม business rule เรื่องการ normalize หรือแก้ไขข้อความที่ผู้ใช้กรอก ไม่มีการกำหนดความยาวสูงสุดเพราะ Requirement ไม่ได้ระบุ

### Ticket invariants

- `id` สร้างโดยระบบเท่านั้นและต้องตรง `^TKT-\\d{3}$`
- เลขที่ใช้ได้คือ `001`–`999`; `TKT-000` ใช้ไม่ได้
- ID ถัดไปคือเลขสูงสุดใน state ปัจจุบันบวก 1 ไม่ใช่ `len(tickets) + 1`
- เมื่อเปิด seed รายการใหม่รายการแรกจึงเป็น `TKT-004`; เมื่อปิด seed รายการแรกเป็น `TKT-001`
- Ticket ใหม่มี `status = Open` เสมอ
- ไม่มีการ reuse ช่องว่างของ ID ภายใน state เดียวกัน และไม่มี delete ใน MVP

### Seed data

Seed เปิดเป็นค่า default และมีอย่างน้อยหนึ่งรายการต่อสถานะ:

| `id` | `title` | `description` | `category` | `priority` | `status` |
| --- | --- | --- | --- | --- | --- |
| `TKT-001` | Laptop does not turn on | Laptop does not respond when pressing the power button | Hardware | High | Open |
| `TKT-002` | Unable to install software | Required software installation does not complete | Software | Medium | In Progress |
| `TKT-003` | Reset account password | User needs a password reset for the organization account | Account | Low | Resolved |

`create_app(seed_data_enabled)` ต้อง resolve configuration ตามลำดับต่อไปนี้:

1. ถ้า argument เป็น `True` หรือ `False` ให้ใช้ค่านั้น
2. ถ้า argument เป็น `None` ให้อ่าน `IT_TICKET_SEED_DATA`
3. ถ้า environment variable ไม่ถูกกำหนด ให้เปิด seed
4. Environment value ที่ถือว่าเปิดคือ `true`, `1`, `yes`, `on` แบบไม่สนตัวพิมพ์; ค่าปิดคือ `false`, `0`, `no`, `off`; ค่าอื่นต้องทำให้ startup ล้มเหลวพร้อม configuration error

Tests ต้องสร้าง app ใหม่ด้วย `create_app(seed_data_enabled=False)` หรือสร้าง `TicketService(initial_tickets=[...])` เพื่อกำหนด initial state โดยไม่แก้ environment หรือแชร์ state ข้าม test

## 3. API Endpoints Contract

Base path คือ `/api` และใช้ JSON ทุก endpoint ตารางนี้เป็น public HTTP contract:

| Method | Path | Request | Success response | Errors |
| --- | --- | --- | --- | --- |
| `POST` | `/api/tickets` | `TicketCreate` body | `201 TicketRead` | `409` ID exhausted/collision, `422` invalid body, `500` invalid internal state |
| `GET` | `/api/tickets` | optional query `status: Status` | `200 list[TicketRead]` | `422` invalid status |
| `GET` | `/api/tickets/summary` | ไม่มี | `200 SummaryResponse` | `500` invalid internal state |
| `GET` | `/api/tickets/{ticket_id}` | path ID | `200 TicketRead` | `404` not found, `422` malformed ID |
| `PATCH` | `/api/tickets/{ticket_id}/status` | `TicketStatusUpdate` body | `200 TicketRead` | `404` not found, `422` malformed ID/invalid body |

ต้องประกาศ `/api/tickets/summary` ก่อน `/api/tickets/{ticket_id}` เพื่อไม่ให้ FastAPI ตีความคำว่า `summary` เป็น Ticket ID

### Create ticket

Request:

```json
{
  "title": "Office Wi-Fi unavailable",
  "description": "Cannot connect to the office wireless network",
  "category": "Network",
  "priority": "High"
}
```

Response `201` เมื่อ seed เปิด:

```json
{
  "id": "TKT-004",
  "title": "Office Wi-Fi unavailable",
  "description": "Cannot connect to the office wireless network",
  "category": "Network",
  "priority": "High",
  "status": "Open"
}
```

หาก request มี `id` หรือ `status` เพิ่มมา Pydantic model ต้อง ignore ค่าเหล่านั้น และ service ยังคงสร้าง ID กับสถานะ Open เอง

### List and filter tickets

- `GET /api/tickets` คืน Ticket ทั้งหมดตามลำดับที่อยู่ใน in-memory list
- `GET /api/tickets?status=Open` คืนเฉพาะ Open
- `GET /api/tickets?status=In%20Progress` คืนเฉพาะ In Progress
- `GET /api/tickets?status=Resolved` คืนเฉพาะ Resolved
- ไม่มีข้อมูลหรือไม่มีรายการตรง filter ให้คืน `200 []`
- การไม่ส่ง `status` คือการยกเลิก filter; ไม่ใช้ empty string แทน

### Get by ID

`GET /api/tickets/TKT-001` คืน Ticket ที่ตรงกัน หากรูปแบบถูกต้องแต่ไม่มีรายการ เช่น `TKT-999` ให้คืน `404`

### Update status

Request:

```json
{
  "status": "Resolved"
}
```

Response `200` คือ `TicketRead` หลัง update การส่งสถานะเดียวกับค่าปัจจุบันเป็น idempotent success และต้องไม่เปลี่ยน summary

### Summary

Response `200` สำหรับ seed data:

```json
{
  "Open": 1,
  "In Progress": 1,
  "Resolved": 1
}
```

Summary คำนวณจาก Ticket ทั้งหมดเสมอ ไม่รับ filter และผลรวมทั้งสามค่าต้องเท่ากับจำนวน Ticket ใน list

## 4. Frontend Flow

Frontend เป็น single-page interface ไม่มี authentication, role หรือ detail page และประกอบด้วย:

1. Summary cards สำหรับ Open, In Progress และ Resolved
2. Create form ที่มี `title`, `description`, `category` และ `priority`
3. Status filter ที่มี All, Open, In Progress และ Resolved
4. Ticket list ที่แสดงครบทั้งหก fields และมี status selector สำหรับ update
5. พื้นที่แสดง loading, empty state, field error และ API error

### Initial load

1. เมื่อ `DOMContentLoaded` ให้แสดง loading state
2. เรียก `GET /api/tickets/summary` และ `GET /api/tickets` พร้อมกัน
3. Render summary cards และ Ticket list เมื่อสำเร็จ
4. ถ้า list เป็น `[]` ให้แสดง empty state แทนรายการ
5. ถ้า request ใดล้มเหลว ให้หยุด loading ของส่วนนั้นและแสดง error ที่ retry ได้ด้วยการ reload หน้า

### Create flow

1. Browser ตรวจ required fields เบื้องต้น แต่ Backend ยังคงเป็นแหล่ง validation หลัก
2. Submit JSON ไป `POST /api/tickets`
3. ระหว่าง request ให้ disable ปุ่ม submit เพื่อป้องกันการส่งซ้ำจากการกดต่อเนื่อง
4. เมื่อสำเร็จ ให้ reset form แล้วโหลด summary และ list ใหม่ โดย list ยังคงใช้ filter ที่เลือกอยู่
5. Ticket ใหม่อาจไม่ปรากฏเมื่อ filter ปัจจุบันไม่ใช่ Open แต่ Summary Open ต้องเพิ่มขึ้น
6. เมื่อไม่สำเร็จ ให้คงค่าที่กรอกไว้และแสดง validation/API error

### Filter flow

1. All เรียก `GET /api/tickets` โดยไม่มี query parameter
2. สถานะอื่นเรียก `GET /api/tickets?status=<encoded status>` ผ่าน `URLSearchParams`
3. เปลี่ยนเฉพาะ list และ empty state ไม่เรียก Summary ใหม่ เพราะ Summary ไม่ขึ้นกับ filter

### Update status flow

1. เลือกสถานะจาก Ticket แล้วส่ง `PATCH /api/tickets/{encoded id}/status`
2. ระหว่าง request ให้ disable selector ของ Ticket นั้น
3. เมื่อสำเร็จ ให้โหลด summary และ filtered list ใหม่
4. หากสถานะใหม่ทำให้ Ticket ไม่ตรง filter ปัจจุบัน Ticket ต้องหายจาก list หลัง refresh
5. เมื่อไม่สำเร็จ ให้คืน selector เป็นสถานะเดิมและแสดง error

Tailwind CSS โหลดผ่าน CDN ใน `index.html` เพื่อไม่เพิ่ม build tool ส่วน `app.js` ใช้ `fetch`, DOM APIs และ `textContent` สำหรับข้อมูลผู้ใช้เพื่อหลีกเลี่ยงการนำข้อความไป render เป็น HTML โดยตรง

## 5. Validation and Error Handling

### Validation ownership

| Layer | ความรับผิดชอบ |
| --- | --- |
| Browser | required controls และ feedback เพื่อ usability เท่านั้น |
| Pydantic | required/null/type/enum validation, whitespace-only validator และ path ID format |
| `TicketService` | ID uniqueness/exhaustion, not found, state invariants และ atomic mutation |
| Router | map domain errors เป็น HTTP status และ `detail` response |

### Error response

ใช้รูปแบบมาตรฐานของ FastAPI:

```json
{
  "detail": "Ticket TKT-999 not found"
}
```

Pydantic validation ใช้ `detail` แบบรายการที่ระบุตำแหน่ง field ตามค่า default ของ FastAPI เพื่อให้ frontend หา field ที่ผิดได้

| HTTP status | ใช้เมื่อ | State หลัง error |
| --- | --- | --- |
| `404 Not Found` | ID ถูก format แต่ไม่มี Ticket | ไม่เปลี่ยน |
| `409 Conflict` | ID ถึง `TKT-999` หรือพบ collision ที่แก้ไขไม่ได้ | ไม่ append Ticket |
| `422 Unprocessable Entity` | required/null/blank/enum/path/query ไม่ถูกต้อง | ไม่เรียก mutation หรือไม่เปลี่ยน state |
| `500 Internal Server Error` | initial/internal Ticket มี ID ผิดรูปแบบหรือ state invariant เสีย | ไม่ทำ partial mutation และไม่เปิดเผย traceback ต่อ client |

Frontend ต้อง map `422` ของ create form ไปยัง field ที่เกี่ยวข้องเมื่อระบุได้ ส่วน `404`, `409`, `500` และ network failure แสดงข้อความระดับหน้าหรือรายการที่อ่านได้ และต้องไม่ล้างข้อมูลใน form เมื่อ create ล้มเหลว

## 6. Implementation Steps

1. **Schemas** — สร้าง enums, request/response models, whitespace validator และ Ticket ID validation โดยยืนยันว่า JSON values ตรงกับ Requirement
2. **Service** — สร้าง `TicketService(initial_tickets)` และ interface `create`, `list`, `get`, `update_status`, `summary`; เพิ่ม copy-on-input/output, ID generation และ lock รอบ mutation
3. **Configuration and seed** — แยก configuration resolver และ seed factory ออกจาก app assembly; seed factory ต้องคืน object ใหม่ทุก app instance และ resolver ต้องใช้ explicit argument ก่อน `IT_TICKET_SEED_DATA` โดยเปิดเป็น default
4. **Router** — สร้าง endpoints ตาม contract, map service exceptions เป็น `404`/`409`/`500` และประกาศ summary route ก่อน dynamic ID route
5. **Application assembly** — inject service เข้า router, ลงทะเบียน `/api` routes แล้ว mount `frontend/` ที่ `/`
6. **Frontend** — สร้าง single-page markup, Tailwind styles, fetch helpers, rendering, create/filter/update flows และ loading/empty/error states
7. **Automated tests** — ใช้ `pytest` และ FastAPI `TestClient`; สร้าง app ใหม่ต่อ test และแยก service-level concurrency tests
8. **Verification** — รัน tests, เปิด app แบบ seed on/off และตรวจ UI flow ครบ Create, List, Filter, Update Status และ Summary

### Required test scenarios

- Seed on มี `TKT-001`–`TKT-003` และครบ Open, In Progress, Resolved; seed off คืน empty list และ summary ศูนย์
- App/test instances ไม่แชร์ state และ custom initial list ไม่ถูก mutate จากภายนอก
- Create สำเร็จได้ Open และ ID ถัดไป; missing/null/blank fields, invalid enum, extra `id`/`status`, collision และ exhaustion ทำงานตาม contract
- List ทั้งหมด, valid filter, invalid filter และ filter ที่ไม่มีผลลัพธ์
- Get by ID: success, malformed ID และ not found
- Update status: ทุกสถานะ, กลับสถานะเดิม, same-status update, invalid status และ not found
- Summary ถูกต้องก่อน/หลัง create/update ผลรวมตรงกับ list และไม่เปลี่ยนตาม filter
- Concurrent create requests ไม่ได้ ID ซ้ำ และ failed mutation ไม่ทำให้ list หรือ summary เปลี่ยนบางส่วน
- Frontend initial load, create, filter, update, loading, empty state และ error display ทำงานตาม flow ที่กำหนด

สิ่งที่ไม่อยู่ในขอบเขต ได้แก่ delete, pagination, sorting, search, detail page, authentication, role, audit history, persistence, database และ deployment architecture
