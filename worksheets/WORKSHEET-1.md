# Activity 1: ออกแบบ IT Ticket Tracker ด้วย Requirement, System Design และ TDD

**เวลา:** 30 นาที  
**เครื่องมือ:** Codex หรือ AI Coding Agent

## ผลลัพธ์การเรียนรู้

เมื่อจบ Lab นี้ คุณต้องสามารถเปลี่ยนโจทย์ของระบบ IT Ticket Tracker แบบ MVP ให้เป็น Requirement ที่ตรวจสอบได้ ออกแบบโครงสร้างระบบโดยไม่ขยายขอบเขต และสร้าง Test Plan พร้อม Automated Tests ตามแนวทาง Test-Driven Development (TDD) ก่อนพัฒนา Business Logic จริง

## สิ่งที่จะสร้าง

ระบบ IT Ticket Tracker สำหรับรับแจ้งและติดตามงานซ่อมไอทีภายในองค์กร โดยมีความสามารถหลักดังนี้:

- สร้าง Ticket
- ดูรายการ Ticket
- กรอง Ticket ตามสถานะ
- ดูรายละเอียด Ticket
- เปลี่ยนสถานะ Ticket
- ดูจำนวน Ticket แยกตามสถานะ

Tech Stack ที่กำหนดคือ Python, FastAPI, Pydantic และ In-memory Python List สำหรับ Backend รวมถึง HTML, Tailwind CSS และ Vanilla JavaScript สำหรับ Frontend

## กติกา

- ทำงานภายในโฟลเดอร์ `ticket-tracker` เท่านั้น
- ใช้ Feature, Field และ Business Rule ที่กำหนดใน Lab นี้เท่านั้น
- ห้ามเพิ่ม Authentication, Role หรือ Database จริง
- เอกสาร `system-design.md` ต้องอ้างอิงจาก `requirements.md`
- Test Plan และ Test Scripts ต้องอ้างอิงจาก Requirement และ System Design
- ใน Lab นี้ยังไม่ต้อง Implement Business Logic ให้ Test ผ่าน
- ห้ามแก้ Expected Result เพียงเพื่อให้ Test ผ่าน
- Test ทุกเคสต้องเป็นอิสระจากกัน และห้ามพึ่งพา Seed Data หรือ State จาก Test อื่น

## เตรียม Workspace

1. สร้างโฟลเดอร์ใหม่ชื่อ `ticket-tracker`
2. สร้าง project ใหม่ใน Codex โดยเปิดโฟลเดอร์ดังกล่าวตอนสร้าง project

## ขั้นตอน

### Part 1: กำหนด Requirement และ Scope

ให้ AI สวมบทบาทเป็น System Analyst แล้วสร้างเอกสาร Requirement ของระบบ 

ใช้ ChatGPT Work ใน **/plan** mode และใช้ Prompt:

> คุณคือ System Analyst (SA)
>
> บริบทคือโปรเจกต์ระบบ IT Ticket Tracker (MVP) สำหรับรับแจ้งซ่อมไอทีและจัดการสถานะงานภายในองค์กร
>
> Feature: Create ticket, View list, Filter by status, Update status และ Summary counts
>
> Acceptance Criteria & Rules:
> - รหัส `id` ขึ้นต้นด้วย `TKT-xxx`
> - ระบบต้อง validate required fields
> - `category` ต้องมี Hardware, Software, Network หรือ Account
> - `priority` ต้องมี Low, Medium หรือ High
> - `status` ต้องมี Open, In Progress หรือ Resolved และมีค่าเริ่มต้นเป็น Open
>
> นำข้อมูลข้างต้นไปจัดทำเอกสาร Requirement และวิเคราะห์ Edge Cases หรือกรณีที่อาจเกิดข้อผิดพลาดจาก Rule ที่กำหนด
>
> เขียนผลลัพธ์เป็น Markdown ลงใน `docs/requirements.md` โดยเรียงหัวข้อดังนี้:
> 1. Feature Summary
> 2. User Stories
> 3. Acceptance Criteria
> 4. Edge Cases

ในระหว่างการทำงาน AI จะถามคำถามต่างๆ ให้เลือกคำตอบที่เหมาะสม ทั้งนี้ คำตอบที่ AI แนะนำ จะใช้ได้ดี 
หมายเหตุ: 
- ในระหว่างที่ AI กำลังทำงาน ให้ทดลองพิมพ์คำสั่ง /status เพื่อสังเกตความเปลี่ยนแปลง
- ให้สังเกตว่า AI จะเลือกใช้ skill ที่เหมาะสมให้โดยอัตโนมัติ

เมื่อเสร็จสิ้นให้ทำการตรวจสอบตรวจเอกสารที่ได้ โดยการกดปุ่ม Open plan in side panel
จากนั้น ให้เลือก implement เพื่อทำให้เกิดการสร้างไฟล์:

- จำนวน Feature: __________
- จำนวน User Story: __________
- จำนวน Edge Case: __________
- Required fields ที่ AI ระบุ: ____________________________________________
- มี Feature หรือ Rule ที่เกิน Scope หรือไม่: ☐ ไม่มี ☐ มี โปรดระบุ: __________

### Part 2: ออกแบบระบบ

ให้ AI สวมบทบาทเป็น Software Architect และแปลง Requirement เป็น Technical System Design และอยู่ใน Plan Mode

ใช้ ChatGPT Work ใน **/plan** mode และใช้ Prompt:

> คุณคือ Software Architect
>
> ออกแบบ System Design สำหรับโปรเจกต์ IT Ticket Tracker (MVP)
>
> Input:
> - อ้างอิง Requirement ทั้งหมดจาก `@docs/requirements.md`
> - Tech Stack: Python, FastAPI, In-memory Python List, Pydantic, HTML, Tailwind CSS และ Vanilla JavaScript
>
> แปลง Requirement ให้เป็น Technical System Design สำหรับ Backend และ Frontend แล้วเขียนเป็น Markdown ลงใน `docs/system-design.md` โดยมีหัวข้อ:
> 1. Module Overview
> 2. Data Model Schema
> 3. API Endpoints Contract
> 4. Frontend Flow
> 5. Validation and Error Handling
> 6. Implementation Steps
>
> Constraints:
> - API ต้องครอบคลุม Create, List, Get by ID, Update Status และ Summary
> - มี Seed Data อย่างน้อย 3 รายการ โดยมีสถานะ Open, In Progress และ Resolved
> - Seed Data ต้องเปิดหรือปิดได้ เพื่อให้ Automated Tests กำหนด Initial State ของแต่ละ Test Case ได้อย่างอิสระ
> - ไม่มี Authentication, Role หรือ Database จริง
> - ห้ามเพิ่ม Feature, Field หรือ Business Rule นอกเหนือจาก `@docs/requirements.md`
> - ใช้ Project Structure ต่อไปนี้:
>   - `apps/backend/router/` — API endpoints
>   - `apps/backend/schemas/` — Data models และ validation
>   - `apps/backend/services/` — Business logic และ in-memory operations
>   - `tests/` — Test scripts
>   - `frontend/` — Frontend files

ตรวจ `docs/system-design.md` เทียบกับ `docs/requirements.md` 
จากนั้น ให้เลือก implement เพื่อทำให้เกิดการสร้างไฟล์:

| รายการตรวจ | ผลการตรวจ | หมายเหตุ |
|---|---|---|
| Module Overview ครบ | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |
| Data Model สอดคล้องกับ Requirement | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |
| API ครบ 5 กลุ่มที่กำหนด | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |
| Frontend Flow ครบ | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |
| Validation และ Error Handling ชัดเจน | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |
| ไม่มี Feature เกิน Scope | ☐ ผ่าน ☐ ไม่ผ่าน | __________________ |

Endpoint ที่ออกแบบได้:

| Operation | Method | Path |
|---|---|---|
| Create | ______ | __________________________ |
| List / Filter | ______ | __________________________ |
| Get by ID | ______ | __________________________ |
| Update Status | ______ | __________________________ |
| Summary | ______ | __________________________ |

### Part 3: สร้าง Test Plan และ Test Scripts ตามแนวทาง TDD

#### 3.1 สร้าง Test Plan

ให้ AI สวมบทบาทเป็น QA Engineer แล้วหา Test Cases จาก Requirement และ System Design 

ใช้ ChatGPT Work ใน **/plan** mode และใช้ Prompt:

> คุณคือ QA Engineer ที่เชี่ยวชาญ Functional Testing, Integration Testing และ API Testing
>
> วิเคราะห์ `@docs/requirements.md` และ `@docs/system-design.md` แล้วสร้าง `docs/test-plan.md`
>
> จัดทำ Test Cases โดยแบ่งเป็น:
> 1. Unit Test — ทดสอบ module หรือ function โดยตรง
> 2. Integration Test — ทดสอบผ่าน FastAPI endpoint
>
> ให้ครอบคลุม Positive Case, Negative Case และ Edge Case โดยใช้เฉพาะพฤติกรรมที่ระบุในเอกสาร ห้ามเพิ่ม Requirement หรือ Feature ใหม่
>
> Output เป็นตาราง Markdown โดยมีคอลัมน์:
> Test Case ID | Test Type | Case Type | Description | Pre-condition | Test Steps | Test Data | Expected Result | Priority

สรุป Test Plan:

- จำนวน Unit Test Cases: __________
- จำนวน Integration Test Cases: __________
- Positive Cases: __________
- Negative Cases: __________
- Edge Cases: __________
- Test Case ที่มี Priority สูงสุด: ________________________________________
- พบ Test Case ที่อ้างอิงพฤติกรรมนอก Requirement หรือไม่: ☐ ไม่พบ ☐ พบ

#### 3.2 สร้าง Backend Skeleton และ Automated Test Scripts

สร้าง Backend Skeleton ขั้นต่ำเพื่อกำหนดโครงสร้าง Module, Function Signatures และ Import Paths จากนั้นสร้าง Unit Tests และ Integration Tests โดยยังไม่ Implement Business Logic และอยู่ใน Plan Mode

ใช้ Codex ใน **/plan** mode และใช้ Prompt:

> คุณคือ QA Engineer ที่เชี่ยวชาญ Functional Testing, Integration Testing และ API Testing
>
> วิเคราะห์ `@docs/system-design.md` และ `@docs/test-plan.md` แล้วสร้าง Automated Test Scripts ตามแนวทาง TDD ภายใน:
> - `tests/unit/`
> - `tests/integration/`
>
> ให้สร้าง Backend Skeleton ขั้นต่ำใน `apps/` ก่อน โดยยังไม่ต้อง Implement Business Logic เพื่อกำหนด Module, Function และ Import Paths ตาม `system-design.md`
>
> จากนั้น:
> - เขียน Unit Tests และ Integration Tests ตาม `test-plan.md`
> - ใช้ `pytest` และ FastAPI `TestClient`
> - ให้ชื่อ Test Function อ้างอิง Test Case ID
> - ห้ามเพิ่ม Test Case หรือ Requirement ใหม่
> - ห้ามแก้ Expected Result เพื่อให้ Test ผ่าน
> - Test ทุกเคสต้องเป็นอิสระต่อกัน
> - แต่ละ Test ต้องสร้างข้อมูลที่จำเป็นเอง
> - ห้ามพึ่ง Seed Data หรือ State จาก Test อื่น
> - ต้อง reset In-memory Store, Ticket ID counter และ shared global state ก่อน Test ทุกเคส

ตรวจไฟล์ที่ Agent สร้าง แล้วบันทึกผล:

- Backend Skeleton อยู่ที่: ______________________________________________
- Unit Tests อยู่ที่: ____________________________________________________
- Integration Tests อยู่ที่: _____________________________________________
- ชื่อ Test Function อ้างอิง Test Case ID: ☐ ครบ ☐ ไม่ครบ
- มีการแยก Test State ของแต่ละเคส: ☐ ใช่ ☐ ไม่ใช่
- มีการ Implement Business Logic ก่อนเวลา: ☐ ไม่มี ☐ มี


## ชิ้นงานที่ต้องส่ง

- `docs/requirements.md`
- `docs/system-design.md`
- `docs/test-plan.md`
- Backend Skeleton ภายใต้ `apps/`
- Unit Tests ภายใต้ `tests/unit/`
- Integration Tests ภายใต้ `tests/integration/`

## เกณฑ์ผ่าน

- ☐ Requirement มี Feature Summary, User Stories, Acceptance Criteria และ Edge Cases ครบ
- ☐ System Design อ้างอิง Requirement และไม่มี Feature, Field หรือ Rule เกิน Scope
- ☐ API Contract ครบ Create, List, Get by ID, Update Status และ Summary
- ☐ Test Plan ครอบคลุม Unit, Integration, Positive, Negative และ Edge Cases
- ☐ Test Function อ้างอิง Test Case ID และสอดคล้องกับ `test-plan.md`
