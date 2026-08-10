# Activity 5: พัฒนา Feature จาก PRD ด้วย Codex และทดสอบระบบจริง

**เวลา:** 30 นาที  
**เครื่องมือ:** Codex Desktop, Terminal และ Web Browser

## ผลลัพธ์การเรียนรู้

เมื่อจบ Lab นี้ คุณต้องสามารถนำ PRD ที่สร้างจาก GitHub Issue ไปวางแผนและพัฒนาการเปลี่ยนแปลงแบบครบวงจรด้วย Codex แก้ไข Backend, Frontend และ Automated Tests โดยรักษา Architecture และพฤติกรรมเดิม รัน Test ทั้งแบบเจาะจงและทั้งหมด แล้วเปิดระบบในเครื่องเพื่อทดสอบ Baseline Flow และ Feature ใหม่ด้วยตนเอง

## สิ่งที่จะทำ

Lab นี้ครอบคลุมกระบวนการต่อเนื่อง 4 ส่วน:

1. ตรวจความพร้อมและวางแผนจาก PRD ใน Plan Mode
2. Implement Backend, Frontend, Tests และเอกสารที่เกี่ยวข้อง
3. รัน Focused Tests และ Full Test Suite จนผ่าน
4. เปิด Application และทำ Manual Testing

## ไฟล์และระบบที่ต้องมีจาก Lab ก่อนหน้า

- Repository `natawutn/codex-github-activity` ที่ Clone แล้ว
- `AGENTS.md`
- `docs/prd-ticket-severity.md`
- `docs/requirements.md`
- `docs/system-design.md`
- `docs/test-plan.md`
- Backend ภายใต้ `apps/`
- Frontend ภายใต้ `frontend/`
- Automated Tests ภายใต้ `tests/`

ตรวจสอบความพร้อม:

- PRD มีทุกหัวข้อตาม Template: ☐ ใช่ ☐ ไม่ใช่
- PRD ผ่านการตรวจ Traceability กับ Issue #1: ☐ ใช่ ☐ ไม่ใช่
- Acceptance Criteria ไม่มี `[ต้องยืนยัน]`: ☐ ใช่ ☐ ไม่ใช่
- Requirement, System Design และ Test Plan เดิมพร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- เปิด Workspace ที่ Root ของ Repository ถูกต้อง: ☐ ใช่ ☐ ไม่ใช่
- Python 3.12 หรือใหม่กว่าพร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่

หาก Acceptance Criteria สำคัญยังไม่ชัดเจนหรือมี `[ต้องยืนยัน]` ให้กลับไปชี้แจงใน Lab 4 ก่อน ห้ามให้ Codex เลือก Product Behavior แทนผู้กำหนด Requirement

## กติกา

- ใช้ `AGENTS.md`, `docs/prd-ticket-severity.md`, `docs/requirements.md`, `docs/system-design.md` และ `docs/test-plan.md` เป็นแหล่งอ้างอิง
- Implement เฉพาะ Scope ที่ตรวจสอบย้อนกลับไปยัง Issue #1 และ PRD ได้
- หาก PRD เปลี่ยน Public Behavior ต้องปรับ Requirement, System Design และ Test Plan ให้สอดคล้องก่อนหรือพร้อมกับ Code
- รักษา Dependency Direction `router -> service -> domain/store`
- App แต่ละ Instance ต้องมี Store, Lock, ID Counter, Service และ Seed Objects แยกจากกัน
- การ Allocate ID และเขียนข้อมูลต้อง Atomic และ Thread-safe
- Store ต้องคืน Defensive Copies
- รักษา API Response Shape และ Error Envelope เดิม เว้นแต่ PRD ระบุการเปลี่ยนแปลงอย่างชัดเจน
- Frontend ต้องคง Accessible Labels, Focus States, Live Regions, Loading, Empty และ Error States
- ต้อง Escape ข้อมูลจาก API ก่อนนำไปใส่ผ่าน `innerHTML`
- Backend Validation และ Business Rules เป็นแหล่งอ้างอิงหลัก Client-side Validation ใช้เพื่อช่วย Feedback เท่านั้น
- ห้ามเพิ่ม Authentication, Role, Database, Delete, Pagination, Sorting หรือ Feature อื่นที่ไม่อยู่ใน Issue/PRD
- ห้ามแก้ Expected Result เพียงเพื่อให้ Test ผ่าน
- ห้ามข้าม Test ที่ Fail โดยการ Skip, XFail หรือลบ Test โดยไม่มีเหตุผลจาก PRD

## ขั้นตอน

### Part 16: วิเคราะห์ผลกระทบและวางแผนใน Plan Mode

ให้ Codex อ่าน Sources of Truth และ Code ปัจจุบันก่อนถามคำถาม จากนั้นจัดทำแผนที่ครอบคลุม Backend, Frontend, Tests และเอกสาร โดยยังไม่แก้ไขไฟล์

เข้าสู่ /plan mode แล้วใช้ Prompt:

> คุณคือ Senior Full-stack Engineer
>
> เป้าหมายคือ Implement `docs/prd-ticket-severity.md` ซึ่งสร้างจาก Issue #1 โดยรักษาพฤติกรรมเดิมของ IT Ticket Tracker
>
> ก่อนวางแผน ให้อ่าน:
> - `AGENTS.md`
> - `docs/prd-ticket-severity.md`
> - `docs/requirements.md`
> - `docs/system-design.md`
> - `docs/test-plan.md`
> - Backend ภายใต้ `apps/`
> - Frontend ภายใต้ `frontend/`
> - Tests ภายใต้ `tests/`
>
> วิเคราะห์ผลกระทบและสร้างแผนแบบ Decision-complete ครอบคลุม:
> 1. การเปลี่ยนแปลง Data Model, Schema และ API Contract
> 2. Domain Rules, Service Flow และ In-memory Store
> 3. Backend Routes และ Error Handling
> 4. Frontend Form, Ticket List, Filter, Summary และ Feedback States ที่ได้รับผลกระทบ
> 5. Unit Tests และ Integration Tests สำหรับ Positive, Negative และ Edge Cases
> 6. Failed Mutation Invariants เช่น State, Summary และ Next Ticket ID ต้องไม่เปลี่ยนเมื่อ Request ล้มเหลว
> 7. เอกสาร Requirement, System Design และ Test Plan ที่ต้องปรับ
> 8. Focused Test Commands, Full Test Command และ Manual Test Scenarios
>
> Constraints:
> - Implement เฉพาะ Scope ที่ Trace กลับไปยัง PRD และ Issue #1 ได้
> - รักษา Architecture, Thread Safety, Defensive Copies, Error Envelope และ App-instance Isolation
> - รักษา Accessibility และ Escape API-provided Text ใน Frontend
> - ห้ามเพิ่ม Authentication, Role, Database, Delete, Pagination หรือ Sorting
> - หากพบความขัดแย้งหรือ Requirement สำคัญไม่ชัดเจน ให้ระบุเป็น Blocker ห้ามเลือก Product Behavior เอง
> - ขั้นตอนนี้ยังไม่แก้ไขไฟล์
> ให้บันทึกแผนลงใน `docs/issues/001`

ตรวจแผนก่อน Implement:

| ประเด็น | ครบ | หมายเหตุ |
|---|---|---|
| Scope ตรงกับ PRD และ Issue #1 | ☐ | __________________ |
| Public Schema / API Contract | ☐ | __________________ |
| Domain, Service และ Store | ☐ | __________________ |
| Backend Routes / Error Handling | ☐ | __________________ |
| Frontend UI และ State | ☐ | __________________ |
| Unit และ Integration Tests | ☐ | __________________ |
| Failed Mutation Invariants | ☐ | __________________ |
| เอกสารที่ต้องปรับ | ☐ | __________________ |
| Test และ Manual Verification | ☐ | __________________ |

- พบ Requirement สำคัญที่ไม่ชัดเจน: ☐ ไม่พบ ☐ พบ โปรดระบุ: __________
- พบ Scope ที่เกิน PRD: ☐ ไม่พบ ☐ พบ โปรดระบุ: ______________________
- แผนพร้อม Implement โดยไม่ต้องตัดสินใจเพิ่มเติม: ☐ ใช่ ☐ ไม่ใช่

### Part 17: Implement Backend, Frontend, Tests และเอกสาร

เมื่อผู้เรียนตรวจและยอมรับแผนแล้ว ให้เปลี่ยนจาก Plan Mode ไปสู่การ Implement ตามแผน

ใช้ Prompt:

> Implement แผนที่อนุมัติสำหรับ `docs/prd-ticket-severity.md` ให้ครบวงจร
>
> ขอบเขตไฟล์:
> - Backend ภายใต้ `apps/`
> - Frontend ภายใต้ `frontend/`
> - Unit และ Integration Tests ภายใต้ `tests/`
> - `docs/requirements.md`, `docs/system-design.md` และ `docs/test-plan.md` เฉพาะส่วนที่ต้องปรับให้สอดคล้องกับ PRD
>
> วิธีทำงาน:
> 1. เพิ่มหรือปรับ Automated Tests ให้สะท้อน Acceptance Criteria ของ PRD
> 2. Implement Production Code ตาม Tests และ Sources of Truth
> 3. รักษา API Error Envelope, Thread Safety, Defensive Copies และ App-instance Isolation
> 4. รักษา Accessibility, Loading/Empty/Error Feedback และ Escape ข้อมูลจาก API ใน Frontend
> 5. หลัง Successful Mutation ให้ Refresh ข้อมูลที่ได้รับผลกระทบตาม Contract และคง Active Filter
> 6. ห้ามแก้ Expected Result เพื่อซ่อน Bug และห้ามเพิ่ม Scope นอก PRD
>
> ก่อนจบ ให้สรุปไฟล์ที่แก้ เหตุผล ความเชื่อมโยงกับ Acceptance Criteria และคำสั่ง Test ที่จะใช้ โดยยังไม่ Start Server ในขั้นตอนนี้

บันทึกการเปลี่ยนแปลง:

| ส่วน | ไฟล์หรือ Module ที่แก้ | Acceptance Criteria ที่รองรับ | ผลการตรวจ |
|---|---|---|---|
| Requirements / Design / Test Plan | __________________ | AC-____ | ☐ สอดคล้อง |
| Backend Schema / Domain | __________________ | AC-____ | ☐ สอดคล้อง |
| Service / Store | __________________ | AC-____ | ☐ สอดคล้อง |
| Router / Error Handling | __________________ | AC-____ | ☐ สอดคล้อง |
| Frontend | __________________ | AC-____ | ☐ สอดคล้อง |
| Unit Tests | __________________ | AC-____ | ☐ ครบ |
| Integration Tests | __________________ | AC-____ | ☐ ครบ |

ตรวจ Invariants สำคัญ:

- Router ยังคงบางและไม่ถือ Business Logic: ☐ ใช่ ☐ ไม่ใช่
- Store Operations ที่เกี่ยวข้องยัง Atomic และ Thread-safe: ☐ ใช่ ☐ ไม่ใช่
- Caller แก้ Internal State ผ่าน Returned Object ไม่ได้: ☐ ใช่ ☐ ไม่ใช่
- App Instances ไม่แชร์ Mutable State: ☐ ใช่ ☐ ไม่ใช่
- Failed Mutations ไม่เปลี่ยน Ticket, Summary หรือ Next ID: ☐ ใช่ ☐ ไม่ใช่
- API Response และ Error Envelope ตรงกับเอกสาร: ☐ ใช่ ☐ ไม่ใช่
- Frontend Escape ข้อมูลจาก API ก่อนใช้ `innerHTML`: ☐ ใช่ ☐ ไม่ใช่
- Accessibility และ Feedback States เดิมยังอยู่: ☐ ใช่ ☐ ไม่ใช่

### Part 18: รัน Automated Tests

ใช้ Python 3.12 หรือใหม่กว่าและ Environment ของ Project ติดตั้ง Dependency ตาม `requirements-dev.txt` จากนั้นรัน Focused Tests ที่ตรงกับส่วนที่แก้ก่อน แล้วจึงรัน Test ทั้งหมด

ใช้ Prompt:

> รัน Automated Tests สำหรับการเปลี่ยนแปลงจาก `docs/prd-ticket-severity.md`
>
> ขั้นตอน:
> 1. ระบุ Focused Unit และ Integration Test Files หรือ Test Cases ที่ตรงกับ Acceptance Criteria ที่แก้
> 2. รัน Focused Tests และรายงาน Total, Passed, Failed, Errors และ Failed Test Names
> 3. หาก Test Fail ให้วิเคราะห์ Root Cause แก้ Code หรือ Test เฉพาะเมื่อไม่ตรงกับ PRD แล้วรัน Focused Tests ซ้ำ
> 4. เมื่อ Focused Tests ผ่าน ให้รัน Full Suite ด้วย `python -m pytest -q`
> 5. หาก Full Suite Fail ให้แก้ Regression และรันซ้ำจนผ่านทั้งหมด
> 6. ตรวจว่าไม่มี Test ถูก Skip, XFail หรือลบเพื่อซ่อน Failure
>
> ห้ามเปลี่ยน Expected Result ที่ถูกต้องตาม PRD เพียงเพื่อให้ Test ผ่าน และรายงานทุกไฟล์ที่แก้ระหว่างการแก้ Failure

คำสั่งตัวอย่าง:

```bash
python -m pytest tests/unit/test_ticket_schemas.py -q
python -m pytest tests/unit/test_ticket_service.py -q
python -m pytest tests/integration/test_ticket_api.py -q
python -m pytest -q
```

เลือก Focused Tests ตามไฟล์หรือ Test Case ที่ได้รับผลกระทบจริง ไม่จำเป็นต้องรันทุกคำสั่งตัวอย่างก่อน Full Suite หากไม่มีการเปลี่ยนแปลงในส่วนนั้น

ผล Focused Tests:

| รอบ | คำสั่ง / Test Scope | Total | Passed | Failed | Errors | ผลการแก้ไข |
|---:|---|---:|---:|---:|---:|---|
| 1 | __________________ | ____ | ____ | ____ | ____ | __________________ |
| 2 | __________________ | ____ | ____ | ____ | ____ | __________________ |
| 3 | __________________ | ____ | ____ | ____ | ____ | __________________ |

ผล Full Test Suite:

| รอบ | คำสั่ง | Total | Passed | Failed | Errors | Root Cause / Fix |
|---:|---|---:|---:|---:|---:|---|
| 1 | `python -m pytest -q` | ____ | ____ | ____ | ____ | __________________ |
| 2 | `python -m pytest -q` | ____ | ____ | ____ | ____ | __________________ |

- Full Test Suite ผ่านทั้งหมด: ☐ ใช่ ☐ ไม่ใช่
- มี Test ถูก Skip หรือ XFail เพิ่ม: ☐ ไม่มี ☐ มี โปรดระบุ: ______________
- มีการลบหรือทำให้ Assertion อ่อนลงเพื่อซ่อน Failure: ☐ ไม่มี ☐ มี
- Regression ที่พบและแก้ไข: ____________________________________________

หาก Full Test Suite ยังไม่ผ่าน ห้ามไป Part 19

### Part 19: เปิด Application และทำ Manual Testing

เปิด Backend และ Frontend แยกกัน โดยใช้ `frontend/` เป็น Document Root ของ Static Server

ใช้ Prompt:

> เปิด Application สำหรับ Manual Testing โดยทำตามขั้นตอนนี้:
>
> 1. Start FastAPI Backend ที่ `http://localhost:8000` ด้วย App Factory ของ Project
> 2. Start Static Frontend ที่ `http://localhost:3000` โดยใช้ `frontend/` เป็น Document Root ห้าม Serve จาก Project Root
> 3. เปิด `http://localhost:8000/docs` และ `http://localhost:3000`
> 4. ตรวจว่า Frontend เรียก Backend ได้จริง
> 5. ทดสอบ Baseline Flow เดิมและ Acceptance Criteria ใหม่จาก `docs/prd-ticket-severity.md`
> 6. ทดสอบ Validation, API Error Feedback, Summary Counts และการคง Active Filter หลัง Successful Mutation
> 7. หากพบ Bug ให้แก้ Production Code เพิ่ม Regression Test รัน Focused Tests และ Full Suite ซ้ำ แล้ว Retest หน้าเว็บ
>
> รายงาน Server Commands, URLs, Test Data, Expected Result, Actual Result, Bug Fix และผล Retest โดยห้ามเพิ่ม Requirement ใหม่

คำสั่งเปิดระบบ:

```bash
python -m uvicorn apps.main:create_app --factory --reload
python -m http.server 3000 --directory frontend
```

บันทึก Server ที่เปิดใช้งาน:

| ระบบ | URL | Port | สถานะ |
|---|---|---:|---|
| Backend | `http://localhost:8000` | 8000 | ☐ ทำงาน ☐ ไม่ทำงาน |
| FastAPI Docs | `http://localhost:8000/docs` | 8000 | ☐ เปิดได้ ☐ เปิดไม่ได้ |
| Frontend | `http://localhost:3000` | 3000 | ☐ เปิดได้ ☐ เปิดไม่ได้ |

- Backend Command: ______________________________________________________
- Frontend Command: _____________________________________________________
- Frontend Document Root: _______________________________________________
- ยืนยันว่าไม่ได้ Serve จาก Project Root: ☐ ยืนยันแล้ว ☐ ต้องแก้ไข
- Frontend เรียก Backend สำเร็จ: ☐ ใช่ ☐ ไม่ใช่

ทดสอบ Baseline Regression:

| Test Flow | Test Data / ขั้นตอนย่อ | Expected Result | Actual Result | ผลทดสอบ |
|---|---|---|---|---|
| เปิด Ticket List | __________________ | แสดงรายการตามข้อมูลปัจจุบัน | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Filter by Status | __________________ | แสดงเฉพาะสถานะที่เลือก | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| สร้าง Ticket | __________________ | สร้างสำเร็จและ Refresh List/Summary | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Update Status | __________________ | เปลี่ยนตาม Workflow และ Refresh ข้อมูล | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Summary Counts | __________________ | จำนวนตรงกับ Ticket ทั้งหมด | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Validation Error | __________________ | ไม่สร้างข้อมูลและแสดง Feedback | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| API Error | __________________ | UI ไม่ค้างและแจ้งข้อผิดพลาด | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| Active Filter | __________________ | Filter เดิมคงอยู่หลัง Mutation สำเร็จ | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |

ทดสอบ Feature ใหม่จาก PRD:

| AC ID | Scenario / Test Data | Expected Result จาก PRD | Actual Result | ผลทดสอบ |
|---|---|---|---|---|
| AC-____ | __________________ | __________________ | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| AC-____ | __________________ | __________________ | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |
| AC-____ | __________________ | __________________ | __________________ | ☐ ผ่าน ☐ ไม่ผ่าน |

ปัญหาที่พบและผล Retest:

| ปัญหา | Root Cause | Code / Test ที่แก้ | Focused + Full Tests | ผล Manual Retest |
|---|---|---|---|---|
| __________________ | __________________ | __________________ | __________________ | __________________ |
| __________________ | __________________ | __________________ | __________________ | __________________ |

## ชิ้นงานที่ต้องส่ง

- Source Code ที่แก้ภายใต้ `apps/`
- Frontend ที่แก้ภายใต้ `frontend/`
- Unit และ Integration Tests ที่แก้หรือเพิ่มภายใต้ `tests/`
- `docs/requirements.md`, `docs/system-design.md` และ `docs/test-plan.md` ที่สอดคล้องกับพฤติกรรมใหม่
- แผน Implementation ที่ตรวจสอบแล้ว
- รายงาน Focused Tests และ Full Test Suite
- รายงาน Manual Testing ของ Baseline Flow และ Acceptance Criteria ใหม่
- สรุป Bug Fix และผล Retest หากพบปัญหา

## เกณฑ์ผ่าน

- ☐ Implementation ทุกส่วนตรวจสอบย้อนกลับไปยัง Issue #1 และ PRD ได้
- ☐ Backend ภายใต้ `apps/` รองรับพฤติกรรมใหม่ตาม PRD
- ☐ Frontend ภายใต้ `frontend/` รองรับพฤติกรรมใหม่และคง Accessibility/Feedback States
- ☐ Tests ภายใต้ `tests/` ครอบคลุม Positive, Negative, Edge Cases และ Failed Mutation Invariants
- ☐ Requirement, System Design, Test Plan, PRD, Code และ Tests สอดคล้องกัน
- ☐ รักษา Architecture, Thread Safety, Defensive Copies และ App-instance Isolation
- ☐ รักษา API Error Envelope และ Escape ข้อมูลจาก API ใน Frontend
- ☐ Focused Tests ผ่าน
- ☐ Full Test Suite ผ่านด้วย `python -m pytest -q`
- ☐ Backend ทำงานที่ `http://localhost:8000` และหน้า `/docs` เปิดได้
- ☐ Frontend ทำงานที่ `http://localhost:3000` โดยใช้ `frontend/` เป็น Document Root
- ☐ Baseline Flow เดิมผ่าน Manual Testing และไม่เกิด Regression
- ☐ Acceptance Criteria ใหม่จาก PRD ผ่าน Manual Testing
- ☐ Validation, API Error, Summary และ Active Filter ทำงานถูกต้อง
- ☐ ไม่มี Authentication, Database, Delete, Pagination หรือ Scope อื่นที่ไม่ได้มาจาก Issue/PRD
