# Activity 3: พัฒนา Frontend ทดสอบระบบจริง และส่งมอบ IT Ticket Tracker

**เวลา:** 30 นาที  
**เครื่องมือ:** Codex หรือ AI Coding Agent

## ผลลัพธ์การเรียนรู้

เมื่อจบ Lab นี้ คุณต้องสามารถสร้าง Frontend ตาม API Contract เชื่อมต่อ Frontend กับ Backend ที่ทำงานคนละ Port ทดสอบ Flow หลักของระบบแบบ End-to-End และจัดทำเอกสารส่งมอบที่ทำให้ผู้อื่นติดตั้งและรันโปรเจกต์ต่อได้

## สิ่งที่จะทำ

Lab นี้ครอบคลุมกระบวนการต่อเนื่อง 3 ส่วน:

1. สร้าง Frontend ด้วย HTML, Tailwind CSS และ Vanilla JavaScript
2. เปิด Frontend และ Backend พร้อมกันเพื่อทดสอบ Flow จริง
3. จัดทำ `README.md` และ `requirements.txt` สำหรับส่งมอบโปรเจกต์

## ไฟล์และระบบที่ต้องมีจาก Lab ก่อนหน้า

- `docs/requirements.md`
- `docs/system-design.md`
- `docs/test-plan.md`
- FastAPI Backend ภายใต้ `apps/`
- Unit Tests และ Integration Tests ภายใต้ `tests/`
- Automated Tests ผ่านทั้งหมด
- Backend เปิดใช้งาน CORS สำหรับ Frontend ที่อยู่คนละ Origin

ตรวจสอบความพร้อม:

- Backend Implementation พร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- Test ผ่านทั้งหมด: ☐ ใช่ ☐ ไม่ใช่
- API Contract ใน `docs/system-design.md` เป็นปัจจุบัน: ☐ ใช่ ☐ ไม่ใช่
- CORS Middleware เปิดใช้งานแล้ว: ☐ ใช่ ☐ ไม่ใช่

## กติกา

- ใช้ `docs/system-design.md` เป็นแหล่งอ้างอิง API Contract และ Frontend Flow
- ห้ามเพิ่ม Endpoint, Field หรือ Business Rule ที่ไม่มีในเอกสาร
- Backend ต้องใช้ Port `8000`
- Frontend ต้องใช้ Port `5500`
- ห้ามเปิด Frontend บน Port `8000`
- Static Server ต้องใช้ `frontend/` เป็น Document Root ห้าม Serve จาก Project Root
- Frontend ต้องใช้ HTML, Tailwind CSS ผ่าน CDN และ Vanilla JavaScript
- Frontend ต้องรองรับทั้ง Desktop และ Mobile
- ทดสอบ Flow จริงผ่านหน้าเว็บ ไม่ใช้เพียงการตรวจไฟล์หรืออ่านโค้ด
- เอกสารส่งมอบต้องอ้างอิงโครงสร้างและคำสั่งที่ใช้ได้จริงในโปรเจกต์

## ขั้นตอน

### Part 8: สร้างและเชื่อมต่อ Frontend

ให้ AI สวมบทบาทเป็น Frontend Developer สร้างไฟล์ภายใน `frontend/` และเชื่อมต่อกับ Backend ตาม API Contract โดยยังไม่เปิด Static Server ในขั้นตอนนี้

เปิดหน้า Chat ใหม่ โดยยังใช้โครงการเดิม ใช้ Codex ด้วย Prompt:

> Role: Frontend Developer
>
> Task:
> สร้าง Frontend สำหรับระบบ IT Ticket Tracker
>
> Requirements:
> - สร้างไฟล์ทั้งหมดภายใน `frontend/`
> - ใช้ HTML, Tailwind CSS ผ่าน CDN และ Vanilla JavaScript
> - เชื่อมต่อ Backend ที่ `http://localhost:8000`
> - รองรับ Flow หลักทั้งหมดตาม `@docs/system-design.md`
> - ออกแบบ Layout, Navigation, UX และ Visual Style ได้ตามความเหมาะสม
> - รองรับ Desktop และ Mobile
>
> Constraints:
> - ห้ามเพิ่ม Endpoint, Field หรือ Business Rule ที่ไม่มีใน `@docs/system-design.md`
> - ห้ามรัน Frontend บน Port 8000
> - ขั้นตอนนี้ให้สร้างไฟล์เท่านั้น ยังไม่ต้อง Start Server

ตรวจไฟล์ที่ Agent สร้าง:

| ไฟล์ | หน้าที่ | ผลการตรวจ |
|---|---|---|
| `frontend/index.html` | โครงสร้างหน้าและ UI | ☐ พบ ☐ ไม่พบ |
| `frontend/app.js` | เรียก API และควบคุม Interaction | ☐ พบ ☐ ไม่พบ |
| `frontend/styles.css` | Style เพิ่มเติม | ☐ พบ ☐ ไม่พบ |

ตรวจความครอบคลุมของ Frontend Flow:

- แสดงรายการ Ticket: ☐ รองรับ ☐ ไม่รองรับ
- กรอง Ticket ตาม Status: ☐ รองรับ ☐ ไม่รองรับ
- ดูรายละเอียด Ticket: ☐ รองรับ ☐ ไม่รองรับ
- สร้าง Ticket: ☐ รองรับ ☐ ไม่รองรับ
- เปลี่ยน Status: ☐ รองรับ ☐ ไม่รองรับ
- แสดง Summary Counts: ☐ รองรับ ☐ ไม่รองรับ
- มี Loading State: ☐ มี ☐ ไม่มี
- มี Error State: ☐ มี ☐ ไม่มี
- รองรับ Desktop และ Mobile: ☐ รองรับ ☐ ยังไม่ครบ

ตรวจ API Base URL ใน Frontend:

```text
http://localhost:8000
```

ตำแหน่งที่กำหนด Base URL: _____________________________________________

พบ Endpoint, Field หรือ Rule ที่เกินจาก System Design หรือไม่:  
☐ ไม่พบ ☐ พบ โปรดระบุ: _______________________________________________

### Part 9: เปิด Live UI และทดสอบ End-to-End Flow

เปิด Backend และ Frontend พร้อมกัน โดยแยก Port และกำหนด Document Root ให้ถูกต้อง

ใช้ Codex ด้วย Prompt:

> Start the backend on `localhost:8000`.
>
> Start a static server on `localhost:5500` with `frontend/` as the document root. Do not serve the project root.
>
> Open `http://localhost:5500/index.html` for the frontend and `http://localhost:8000/docs` for FastAPI.
>
> ตรวจสอบว่า Frontend เรียก Backend ได้จริง จากนั้นทดสอบ Flow หลักตาม `@docs/system-design.md` และรายงานเฉพาะ Flow ที่ผ่าน ปัญหาที่พบ และ Production Code ที่แก้ไข ห้ามเพิ่ม Requirement ใหม่

บันทึก Server ที่เปิดใช้งาน:

| ระบบ | URL | Port | สถานะ |
|---|---|---:|---|
| Backend | `http://localhost:8000` | 8000 | ☐ ทำงาน ☐ ไม่ทำงาน |
| FastAPI Docs | `http://localhost:8000/docs` | 8000 | ☐ เปิดได้ ☐ เปิดไม่ได้ |
| Frontend | `http://localhost:5500/index.html` | 5500 | ☐ เปิดได้ ☐ เปิดไม่ได้ |

Document Root ของ Static Server: _______________________________________

ยืนยันว่าไม่ได้ Serve จาก Project Root: ☐ ยืนยันแล้ว ☐ ต้องแก้ไข

ทดสอบ End-to-End Flow:

| Test Flow | Test Data / ขั้นตอนย่อ | Expected Result | ผลทดสอบ |
|---|---|---|---|
| เปิด Dashboard / Ticket List | __________________ | แสดงรายการ Ticket | ☐ ผ่าน ☐ ไม่ผ่าน |
| กรอง Ticket ตาม Status | __________________ | แสดงเฉพาะสถานะที่เลือก | ☐ ผ่าน ☐ ไม่ผ่าน |
| ดูรายละเอียด Ticket | __________________ | แสดงข้อมูล Ticket ถูกต้อง | ☐ ผ่าน ☐ ไม่ผ่าน |
| สร้าง Ticket | __________________ | สร้างสำเร็จและแสดงในรายการ | ☐ ผ่าน ☐ ไม่ผ่าน |
| เปลี่ยน Status | __________________ | Status อัปเดตสำเร็จ | ☐ ผ่าน ☐ ไม่ผ่าน |
| ดู Summary Counts | __________________ | จำนวนตรงกับข้อมูลปัจจุบัน | ☐ ผ่าน ☐ ไม่ผ่าน |
| แสดง Validation Error | __________________ | แจ้งข้อผิดพลาดอย่างเหมาะสม | ☐ ผ่าน ☐ ไม่ผ่าน |
| แสดง API Error | __________________ | UI ไม่ค้างและแจ้งผู้ใช้ | ☐ ผ่าน ☐ ไม่ผ่าน |
เมื่อตรวจสอบเสร็จเสิ้นให้ทำการหยุดการทำงานของ Backend และ Frontendด้วย Prompt:
> หยุดการทำงานของ Backend server และ Frontend server

ปัญหาที่พบระหว่าง Live Preview:

| ปัญหา | สาเหตุ | วิธีแก้ | ผลหลัง Refresh / Retest |
|---|---|---|---|
| __________________ | __________________ | __________________ | __________________ |
| __________________ | __________________ | __________________ | __________________ |

### Part 10: จัดทำเอกสารส่งมอบ

ให้ AI สวมบทบาทเป็น Tech Lead และสร้างเอกสารที่ทำให้ผู้รับมอบสามารถเข้าใจ ติดตั้ง รัน และทดสอบโปรเจกต์ได้

ใช้ Codex ด้วย Prompt:

> Role: Tech Lead
>
> Task:
> จัดทำไฟล์ส่งมอบโปรเจกต์ IT Ticket Tracker ดังนี้:
> 1. `README.md`
> 2. `requirements.txt`
>
> อ้างอิงข้อมูลจาก:
> - `@docs/requirements.md`
> - `@docs/system-design.md`
> - `@docs/test-plan.md`
> - โครงสร้างและโค้ดปัจจุบันของโปรเจกต์
>
> เนื้อหาต้องมี:
> - Project Overview
> - Tech Stack
> - Project Structure
> - วิธีติดตั้ง Dependencies
> - วิธีรัน Backend
> - วิธีรัน Frontend
> - วิธีรัน Tests
> - API และ Frontend URLs
> - Known Limitations ของ MVP
>
> ตรวจสอบให้คำสั่ง ชื่อไฟล์ Path, Port และ Dependency สอดคล้องกับโปรเจกต์จริง ห้ามระบุ Feature ที่ยังไม่มีในระบบ

ตรวจไฟล์ส่งมอบ:

- `README.md` ถูกสร้างแล้ว: ☐ ใช่ ☐ ไม่ใช่
- `requirements.txt` ถูกสร้างแล้ว: ☐ ใช่ ☐ ไม่ใช่

| หัวข้อใน README | มี | ตรวจสอบกับระบบจริงแล้ว |
|---|---|---|
| Project Overview | ☐ | ☐ |
| Tech Stack | ☐ | ☐ |
| Project Structure | ☐ | ☐ |
| Installation | ☐ | ☐ |
| Run Backend | ☐ | ☐ |
| Run Frontend | ☐ | ☐ |
| Run Tests | ☐ | ☐ |
| API และ Frontend URLs | ☐ | ☐ |
| Known Limitations | ☐ | ☐ |

ตรวจความสามารถในการทำซ้ำตาม README:

- ติดตั้ง Dependency ได้: ☐ ผ่าน ☐ ไม่ผ่าน
- เปิด Backend ตามคำสั่งได้: ☐ ผ่าน ☐ ไม่ผ่าน
- เปิด Frontend ตามคำสั่งได้: ☐ ผ่าน ☐ ไม่ผ่าน
- รัน Test ตามคำสั่งได้: ☐ ผ่าน ☐ ไม่ผ่าน
- URL และ Port ถูกต้อง: ☐ ผ่าน ☐ ไม่ผ่าน
- Known Limitations ตรงกับข้อจำกัดของ MVP: ☐ ผ่าน ☐ ไม่ผ่าน

ข้อมูลที่ต้องแก้ไขในเอกสารก่อนส่งมอบ:  
________________________________________________________________________

## ชิ้นงานที่ต้องส่ง

- Frontend ภายใต้ `frontend/`
- ผลตรวจ FastAPI Documentation
- ผลทดสอบ End-to-End Flow
- `README.md`
- `requirements.txt`

## เกณฑ์ผ่าน

- ☐ Backend ทำงานบน Port 8000 และหน้า `/docs` เปิดได้
- ☐ FastAPI Documentation แสดง Endpoint ครบตาม System Design
- ☐ Frontend มี `index.html`, `app.js` และ `styles.css`
- ☐ Frontend ใช้ HTML, Tailwind CSS และ Vanilla JavaScript ตามที่กำหนด
- ☐ Frontend เชื่อมต่อ Backend ที่ `http://localhost:8000`
- ☐ Frontend เปิดผ่าน Port 5500 โดยใช้ `frontend/` เป็น Document Root
- ☐ Flow หลัก Create, List/Filter, Detail, Update Status และ Summary ทำงานได้
- ☐ Frontend แสดง Validation และ API Error ได้อย่างเหมาะสม
- ☐ UI รองรับ Desktop และ Mobile
- ☐ `README.md` และ `requirements.txt` สอดคล้องกับโปรเจกต์จริง
- ☐ ผู้อื่นสามารถติดตั้ง รัน และทดสอบโปรเจกต์ตาม README ได้

