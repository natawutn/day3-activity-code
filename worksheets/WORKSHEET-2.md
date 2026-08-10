
# Activity 2: พัฒนา ทดสอบ และเปิดใช้งาน Backend ของ IT Ticket Tracker

**เวลา:** 30 นาที  
**เครื่องมือ:** Codex หรือ AI Coding Agent

## ผลลัพธ์การเรียนรู้

เมื่อจบ Lab นี้ คุณต้องสามารถพัฒนา FastAPI Backend จาก Requirement, System Design และ Automated Tests ที่มีอยู่ ใช้ผลการทดสอบค้นหาและแก้ไขข้อผิดพลาด ปรับโครงสร้างโค้ดตามหลัก Separation of Concerns โดยไม่เปลี่ยนพฤติกรรมเดิม และเปิด Backend เพื่อสำรวจ API ผ่าน FastAPI Documentation ได้

## สิ่งที่จะทำ

Lab นี้ครอบคลุมกระบวนการต่อเนื่อง 4 ส่วน:

1. Implement Business Logic และ FastAPI API Layer
2. รัน Test บันทึกผล Before/After และแก้ไขข้อผิดพลาด
3. Refactor Code และทำ Regression Testing
4. เปิด FastAPI Backend บน Port 8000 และตรวจ API Documentation

## ไฟล์และโครงสร้างที่ต้องมีจาก Lab ก่อนหน้า

- `docs/requirements.md`
- `docs/system-design.md`
- `docs/test-plan.md`
- Backend Skeleton ภายใต้ `apps/`
- Unit Tests ภายใต้ `tests/unit/`
- Integration Tests ภายใต้ `tests/integration/`

ตรวจสอบความพร้อมก่อนเริ่ม:

- Requirement พร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- System Design พร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- Unit Tests พร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- Integration Tests พร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- `pytest --collect-only` ทำงานโดยไม่มี Import Error: ☐ ใช่ ☐ ไม่ใช่

## กติกา

- ใช้ `docs/requirements.md`, `docs/system-design.md` และ Automated Tests เป็นแหล่งอ้างอิงหลัก
- ห้ามแก้ไขไฟล์ภายใต้ `tests/`
- ห้ามเปลี่ยน Expected Result เพื่อทำให้ Test ผ่าน
- ห้ามเพิ่ม Feature, Endpoint, Field หรือ Business Rule ใหม่
- การแก้ไขต้องอยู่ใน Production Code เท่านั้น
- หลัง Refactor ต้องรัน Test เดิมซ้ำทั้งหมดเพื่อยืนยันว่าไม่มี Regression
- Backend ต้องทำงานบน Port `8000`
- ต้องเปิดใช้งาน CORS เพื่อให้ Frontend ที่อยู่คนละ Origin เรียก Backend ได้

## ขั้นตอน

### Part 4: พัฒนา Backend

ให้ AI สวมบทบาทเป็น Backend Developer และ Implement Production Code จาก Backend Skeleton ที่มีอยู่ โดยยังไม่ให้ Agent รัน Test ในขั้นตอนนี้

เปิดหน้า Chat ใหม่ โดยยังใช้โครงการเดิม ใช้ Codex ด้วย Prompt:

> Role: Backend Developer
>
> Task:
> พัฒนา Backend จาก Backend Skeleton ที่มีอยู่แล้วตาม `@docs/requirements.md`, `@docs/system-design.md` และ Automated Tests ภายใต้ `@tests`
>
> Requirements:
> 1. Implement Business Logic ให้ Unit Tests ใน `@tests/unit/` ผ่าน
> 2. Implement FastAPI API Layer ให้ Integration Tests ใน `@tests/integration/` ผ่าน
> 3. ใช้โครงสร้าง Module และ Import Paths ตาม Backend Skeleton ที่มีอยู่
>
> Additional Requirements:
> - เปิดใช้งาน FastAPI CORS Middleware โดยกำหนด `allow_origins=["*"]`
>
> Constraints:
> - ห้ามแก้ไขไฟล์ภายใต้ `@tests`
> - ห้ามรัน `pytest` ในขั้นตอนนี้ ให้ QA เป็นผู้ตรวจสอบ

ตรวจไฟล์ที่ Agent สร้างหรือแก้ไข:

| ส่วนประกอบ | ตำแหน่งไฟล์ | ผลการตรวจ |
|---|---|---|
| Pydantic Data Model และ Validation | __________________________ | ☐ พบ ☐ ไม่พบ |
| Business Logic และ In-memory Store | __________________________ | ☐ พบ ☐ ไม่พบ |
| FastAPI Router / Endpoints | __________________________ | ☐ พบ ☐ ไม่พบ |
| FastAPI Application Entry Point | __________________________ | ☐ พบ ☐ ไม่พบ |
| CORS Middleware | __________________________ | ☐ พบ ☐ ไม่พบ |

Endpoint ที่ Implement แล้ว:

| Operation | Method | Path | สถานะ |
|---|---|---|---|
| Create Ticket | ______ | ________________________ | ☐ มี ☐ ไม่มี |
| List / Filter Tickets | ______ | ________________________ | ☐ มี ☐ ไม่มี |
| Get Ticket by ID | ______ | ________________________ | ☐ มี ☐ ไม่มี |
| Update Ticket Status | ______ | ________________________ | ☐ มี ☐ ไม่มี |
| Summary Counts | ______ | ________________________ | ☐ มี ☐ ไม่มี |

ข้อสังเกตจากการตรวจ Production Code:  
________________________________________________________________________

### Part 5: รัน Test วิเคราะห์ และแก้ไขข้อผิดพลาด

ให้ AI สวมบทบาทเป็น QA Automation Engineer รัน Test ทั้งหมด บันทึกผลรอบแรก แก้ไขเฉพาะ Production Code และรัน Test ซ้ำจนผ่าน

ใช้ Codex ด้วย Prompt:

> Role: QA Automation Engineer
>
> Task: รัน `pytest` ใน Terminal เพื่อทดสอบ Test ทั้งหมดภายใต้ `@tests/unit` และ `@tests/integration` โดยทำตามขั้นตอนต่อไปนี้อย่างเคร่งครัด
>
> Step 1 — Initial Run & Report:
> รัน `pytest` แล้วรายงานผลทันทีในหัวข้อ `🔴 BEFORE: Test Execution Report` โดยระบุ Total Tests, Passed, Failed และรายชื่อ Failed Tests
>
> Step 2 — Analyze & Fix:
> หากมี Test Failed ให้วิเคราะห์ Error และแก้ไข Production Code
>
> CRITICAL: ห้ามแก้ไขไฟล์ Test
>
> Step 3 — Verification:
> รัน `pytest` ซ้ำเพื่อยืนยันผล หากยังมี Test Failed ให้กลับไปทำ Step 2 จนกว่า Test จะผ่านทั้งหมด
>
> Step 4 — Final Report:
> เมื่อ Test ผ่านทั้งหมด ให้รายงานหัวข้อ `🟢 AFTER: Test Execution Report` เพื่อยืนยันสถานะสุดท้ายของระบบ พร้อมสรุป Production Code ที่แก้ไข

บันทึกผลรอบแรก:

#### 🔴 BEFORE: Test Execution Report

- Total Tests: __________
- Passed: __________
- Failed: __________
- Errors: __________
- Failed Test Names: ____________________________________________________
- สาเหตุหลักของความล้มเหลว: ____________________________________________

บันทึกการแก้ไข:

| รอบ | Failed Test / Error | Root Cause | Production Code ที่แก้ | ผลหลังรันซ้ำ |
|---|---|---|---|---|
| 1 | __________________ | __________________ | __________________ | ______________ |
| 2 | __________________ | __________________ | __________________ | ______________ |
| 3 | __________________ | __________________ | __________________ | ______________ |

ยืนยันว่า Agent ไม่แก้ไขไฟล์ภายใต้ `tests/`: ☐ ยืนยันแล้ว ☐ พบการแก้ไข

#### 🟢 AFTER: Test Execution Report

- Total Tests: __________
- Passed: __________
- Failed: __________
- Errors: __________
- Test ผ่านทั้งหมด: ☐ ใช่ ☐ ไม่ใช่
- สรุป Bug Fix: _________________________________________________________

หาก Test ยังไม่ผ่าน ห้ามไป Part 6 ให้ตรวจ Root Cause และแก้ Production Code ก่อน

### Part 6: Refactor Code และทำ Regression Testing

ให้ AI สวมบทบาทเป็น Senior Staff Engineer ปรับโครงสร้าง Production Code ตามหลัก Separation of Concerns โดยไม่เพิ่ม Feature และไม่เปลี่ยนพฤติกรรมที่ Test รองรับ

ใช้ Prompt:

> Role: Senior Staff Engineer
>
> Task: Refactor Codebase ปัจจุบันเพื่อเพิ่ม Maintainability โดยใช้หลัก Separation of Concerns
>
> CRITICAL INSTRUCTIONS:
> - ห้ามเพิ่ม Feature ใหม่
> - ห้ามแก้ไขไฟล์ Test
> - ห้ามเปลี่ยน API Contract หรือพฤติกรรมเดิม
> - Code หลัง Refactor ต้องผ่าน `pytest` เดิมทั้งหมด
>
> ก่อนแก้ไข ให้สรุปปัญหาโครงสร้างที่พบและแผน Refactor แบบสั้น จากนั้น Refactor Production Code รัน `pytest` และรายงานผล Regression Testing

บันทึกการ Refactor:

- ปัญหาโครงสร้างก่อน Refactor: _________________________________________
- Responsibility ที่ปะปนกัน: ___________________________________________
- Module หรือ Function ที่ย้าย/แยก: ____________________________________
- เหตุผลที่ทำให้ดูแลรักษาง่ายขึ้น: ______________________________________
- มี Feature หรือพฤติกรรมใหม่หรือไม่: ☐ ไม่มี ☐ มี โปรดระบุ: ____________
- มีการแก้ไข Test Files หรือไม่: ☐ ไม่มี ☐ มี

ผล Regression Testing:

| รายการ | ก่อน Refactor | หลัง Refactor |
|---|---:|---:|
| Total Tests | ______ | ______ |
| Passed | ______ | ______ |
| Failed | ______ | ______ |
| Errors | ______ | ______ |

ผลสรุป: ☐ ผ่าน — ไม่มี Regression ☐ ไม่ผ่าน — ต้องแก้ไขก่อนดำเนินการต่อ

### Part 7: เปิด FastAPI Backend บน Port 8000

ให้ Agent เปิด Backend แล้วตรวจสอบหน้า FastAPI Documentation

ใช้ Prompt:

> Run the backend on port 8000 and open `http://localhost:8000/docs`.
>
> ตรวจสอบว่า Server เริ่มทำงานสำเร็จ หน้า FastAPI Documentation เปิดได้ และ Endpoints จาก `@docs/system-design.md` แสดงครบ จากนั้นรายงานคำสั่งที่ใช้รัน Server และผลการตรวจแต่ละ Endpoint โดยไม่แก้ไข API Contract

บันทึกผล:

- คำสั่งที่ใช้เปิด Backend: _____________________________________________
- Backend URL: `http://localhost:8000`
- API Documentation URL: `http://localhost:8000/docs`
- Server เริ่มทำงานโดยไม่มี Error: ☐ ใช่ ☐ ไม่ใช่
- หน้า `/docs` เปิดได้: ☐ ใช่ ☐ ไม่ใช่

ตรวจ Endpoint จากหน้า FastAPI Documentation:

| Operation | Endpoint ที่แสดงใน `/docs` | ผลการตรวจ |
|---|---|---|
| Create Ticket | ______________________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| List / Filter Tickets | ______________________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Get Ticket by ID | ______________________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Update Ticket Status | ______________________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Summary Counts | ______________________________ | ☐ ผ่าน ☐ ไม่ผ่าน |

ผลการทดลองเรียก API จากหน้า `/docs`:  
________________________________________________________________________

Backend พร้อมให้ Frontend เรียกใช้งาน: ☐ พร้อม ☐ ยังไม่พร้อม

เมื่อตรวจสอบเสร็จเสิ้นให้ทำการหยุดการทำงานของ Backend ด้วย Prompt:
> หยุดการทำงานของ Backend server


## ชิ้นงานที่ต้องส่ง

- Production Code ภายใต้ `apps/`
- `🔴 BEFORE: Test Execution Report`
- Bug Fix Summary
- `🟢 AFTER: Test Execution Report`
- Refactoring Summary และผล Regression Testing
- ผลการตรวจ FastAPI Documentation บน `http://localhost:8000/docs`

## เกณฑ์ผ่าน

- ☐ Business Logic และ FastAPI API Layer สอดคล้องกับ Requirement และ System Design
- ☐ API ครบ Create, List/Filter, Get by ID, Update Status และ Summary
- ☐ เปิดใช้งาน CORS Middleware ตามที่กำหนด
- ☐ มีรายงาน Test ทั้งรอบ Before และ After
- ☐ Test ทั้งหมดผ่านหลังแก้ไข โดยไม่มีการแก้ Test Files
- ☐ Refactor ตามหลัก Separation of Concerns โดยไม่เพิ่ม Feature ใหม่
- ☐ Test ทั้งหมดผ่านซ้ำหลัง Refactor และไม่เกิด Regression
- ☐ Backend ทำงานบน Port 8000
- ☐ หน้า FastAPI Documentation เปิดได้และแสดง Endpoint ครบ
