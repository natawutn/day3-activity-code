# Activity 4: เชื่อมต่อ GitHub วิเคราะห์ Issue และสร้าง PRD ด้วย ChatGPT

**เวลา:** 30 นาที  
**เครื่องมือ:** Codex Desktop, GitHub Plugin และ ChatGPT

## ผลลัพธ์การเรียนรู้

เมื่อจบ Lab นี้ คุณต้องสามารถติดตั้งและเชื่อมต่อ GitHub Plugin กับ Codex Desktop ใช้ Plugin เข้าถึงและ Clone Repository อ่าน GitHub Issue โดยไม่แต่งข้อมูลเพิ่มเติม ใช้ ChatGPT แยกข้อเท็จจริง สมมติฐาน และคำถามที่ต้องชี้แจง แล้วจัดทำ Product Requirements Document (PRD) ที่ตรวจสอบย้อนกลับไปยัง Issue ต้นทางได้

## สิ่งที่จะทำ

Lab นี้ครอบคลุมกระบวนการต่อเนื่อง 5 ส่วน:

1. ติดตั้งและ Authorize GitHub Plugin ใน Codex Desktop
2. Clone Repository `natawutn/day3-activity-code`
3. อ่านและสรุป Issue #1 ด้วย GitHub Plugin
4. ใช้ ChatGPT ชี้แจง Issue Description
5. สร้าง PRD จาก Issue โดยใช้ Template ที่กำหนด

## กติกา

- ใช้ Repository `natawutn/day3-activity-code` เท่านั้น
- ต้องอ่าน Issue #1 จาก GitHub โดยตรงผ่าน Plugin ที่ Authorize แล้ว
- ห้ามเดาเนื้อหา Issue จากชื่อ Repository, ชื่อ Template หรือความรู้เดิม
- แยก `Fact`, `Assumption` และ `Open Question` ออกจากกันอย่างชัดเจน
- Clarified Issue Description ต้องรักษาเจตนาของ Issue เดิม และห้ามเพิ่ม Feature ใหม่
- PRD ต้องใช้หัวข้อทั้งหมดจาก `worksheets/templates/prd-template.md`
- Acceptance Criteria ต้องตรวจสอบได้ และอ้างอิงกลับไปยังข้อมูลใน Issue หรือ Clarified Issue Description ได้
- ใน Lab นี้ยังไม่แก้ไข Production Code ภายใต้ `apps/` หรือ `frontend/` และยังไม่แก้ไข Test ภายใต้ `tests/`
- หาก GitHub Plugin ไม่สามารถเข้าถึง Repository หรือ Issue ได้ ให้หยุดและแก้สิทธิ์การเชื่อมต่อก่อน ห้ามใช้ข้อมูลที่คาดเดาขึ้นมาแทน

## ขั้นตอน

### Part 11: ติดตั้งและเชื่อมต่อ GitHub Plugin

เปิดหน้าจัดการ Plugin หรือ Marketplace ใน Codex Desktop ค้นหา `GitHub` แล้วติดตั้ง Plugin จากนั้นทำขั้นตอน Sign in หรือ Authorize ตามที่แอปแสดง ชื่อเมนูหรือตำแหน่งปุ่มอาจแตกต่างกันตามเวอร์ชันของ Codex Desktop

ระหว่างการ Authorize ให้เลือกบัญชี GitHub ที่มีสิทธิ์อ่าน Repository `natawutn/day3-activity-code` และอนุญาตการเข้าถึง Repository ตามนโยบายของบัญชีหรือองค์กร

ตรวจสอบการติดตั้ง:

- พบ GitHub Plugin ในรายการ Plugin: ☐ พบ ☐ ไม่พบ
- Plugin อยู่ในสถานะ Enabled หรือพร้อมใช้งาน: ☐ ใช่ ☐ ไม่ใช่
- Sign in / Authorize GitHub สำเร็จ: ☐ ใช่ ☐ ไม่ใช่
- บัญชี GitHub ที่เชื่อมต่อ: _____________________________________________
- Plugin มองเห็น Repository ที่กำหนด: ☐ ใช่ ☐ ไม่ใช่
- Plugin สามารถอ่าน Issues ได้: ☐ ใช่ ☐ ไม่ใช่

หาก Plugin เข้าถึง Repository ไม่ได้ ให้ตรวจตามลำดับ:

1. ยืนยันว่า Plugin ติดตั้งและ Enabled แล้ว
2. ตรวจว่าบัญชี GitHub ที่ Authorize ถูกต้อง
3. ตรวจสิทธิ์ Repository และนโยบายของ GitHub Organization
4. Refresh หรือเปิด Codex Desktop ใหม่ตามคำแนะนำที่แอปแสดง
5. ทดสอบการเข้าถึง Repository ซ้ำก่อนดำเนินการต่อ

ปัญหาที่พบและวิธีแก้:  
________________________________________________________________________

### Part 12: Clone Repository ด้วย GitHub Plugin

สร้าง Task ใหม่ใน Codex Desktop แล้วสั่งให้ GitHub Plugin ค้นหาและ Clone Repository ลงใน Workspace ใหม่

เปิดหน้า Chat ใหม่ โดยยังใช้โครงการเดิม ใช้ Codex ด้วย Prompt:

> ใช้ GitHub Plugin ที่เชื่อมต่ออยู่ค้นหา Repository `natawutn/day3-activity-code` แล้ว Clone ลงใน Workspace ใหม่
>
> หลัง Clone เสร็จ ให้ตรวจสอบและรายงาน:
> - ชื่อ Repository และ Owner
> - ตำแหน่ง Workspace ที่เปิดอยู่
> - Current Branch
> - Git Remote URL
> - ไฟล์ `AGENTS.md`
> - โฟลเดอร์ `apps/`, `frontend/`, `tests/`, `docs/` และ `worksheets/`
> - ไฟล์ `worksheets/templates/prd-template.md`
>
> ขั้นตอนนี้ห้ามแก้ไขไฟล์ ห้ามสร้าง Branch และห้าม Commit หรือ Push

บันทึกผลการ Clone:

- Repository: ___________________________________________________________
- Workspace Path: _______________________________________________________
- Current Branch: _______________________________________________________
- Remote URL: ___________________________________________________________
- Clone สำเร็จและเปิดเป็น Workspace แล้ว: ☐ ใช่ ☐ ไม่ใช่

ตรวจโครงสร้างที่จำเป็น:

| รายการ | ผลการตรวจ | หมายเหตุ |
|---|---|---|
| `AGENTS.md` | ☐ พบ ☐ ไม่พบ | __________________ |
| `apps/` | ☐ พบ ☐ ไม่พบ | __________________ |
| `frontend/` | ☐ พบ ☐ ไม่พบ | __________________ |
| `tests/` | ☐ พบ ☐ ไม่พบ | __________________ |
| `docs/` | ☐ พบ ☐ ไม่พบ | __________________ |
| `worksheets/templates/prd-template.md` | ☐ พบ ☐ ไม่พบ | __________________ |

### Part 13: อ่าน Issue #1 จาก GitHub

ให้ Codex ใช้ GitHub Plugin อ่าน Issue #1 โดยตรง 

ใช้ Prompt:

> ใช้ GitHub Plugin อ่าน Issue #1 จาก Repository `natawutn/day3-activity-code`
>
> รายงานข้อมูลต่อไปนี้โดยอ้างอิงเฉพาะ Title, Description, Comments, Labels และ Metadata ที่อ่านได้จาก GitHub แล้วทำการบันทึกแผนลงใน `docs/issues/001-issue.md` ด้วยรูปแบบ Markdown format
> 
> ห้ามเติม Requirement หรือสรุปข้อมูลที่ไม่มีหลักฐานใน Issue หากหา Issue ไม่พบหรือไม่มีสิทธิ์อ่าน ให้รายงานข้อจำกัดและหยุดโดยไม่คาดเดา


บันทึกข้อมูล Issue:

- Issue URL: ____________________________________________________________
- Title: ________________________________________________________________
- State: __________________________ Labels: ______________________________
- Problem: ______________________________________________________________
- User / ผู้ได้รับผลกระทบ: _____________________________________________
- User Impact: __________________________________________________________
- Expected Behavior: ____________________________________________________
- Constraints: __________________________________________________________
- Acceptance Criteria เดิม: ____________________________________________

จำแนกข้อมูล:

| ประเภท | รายการ | หลักฐานจาก Issue / Comment |
|---|---|---|
| Fact | ______________________________ | ______________________________ |
| Fact | ______________________________ | ______________________________ |
| Assumption | _________________________ | ยังไม่มีหลักฐาน / ต้องยืนยัน |
| Open Question | ______________________ | ข้อมูลที่ต้องขอเพิ่ม |
| Open Question | ______________________ | ข้อมูลที่ต้องขอเพิ่ม |

ยืนยันว่าไม่มีการแต่งข้อมูลเพิ่ม: ☐ ยืนยันแล้ว ☐ ต้องตรวจใหม่

### Part 14: ใช้ ChatGPT ชี้แจง Issue Description

เปิด ChatGPT แยกจาก Codex Desktop แล้วให้ ChatGPT ช่วยวิเคราะห์ความชัดเจนของ issue เพื่อสร้าง clarification file โดยไม่ให้ ChatGPT เข้าถึงหรือแก้ไข Source Code

ต้องเข้า /plan mode ก่อน แล้วจึงใช้ Prompt ใน ChatGPT:

> คุณคือ Product Manager ที่กำลังชี้แจง GitHub Issue ก่อนส่งให้ทีมพัฒนา
>
> วิเคราะห์ Issue Description ที่ระบุใน `docs/issues/001-issue.md` โดยรักษาเจตนาและ Scope เดิม:
>
> ให้ตอบเป็น 4 ส่วน:
> 1. `Facts` — ข้อมูลที่ Issue ระบุชัดเจน
> 2. `Assumptions` — ข้อสันนิษฐานที่ยังไม่มีหลักฐาน ห้ามเปลี่ยนเป็น Requirement
> 3. `Open Questions` — คำถามที่คำตอบจะมีผลต่อ Scope, API, Data Model, UI, Validation หรือ Acceptance Criteria
> 4. `Clarified Issue Description` — เขียน Issue ใหม่ให้ชัดเจน โดยใช้เฉพาะ Facts และคำตอบที่ได้รับการยืนยันแล้ว
>
> 
> หากข้อมูลไม่พอ ให้สอบถามในจุดนั้น พร้อมเสนอทางเลือกที่เหมาะสม ห้ามคิด Feature, Business Rule, ค่า Enum, API Contract หรือพฤติกรรมใหม่ขึ้นเอง
> 
> ให้บันทึกผลการวิเคราะห์ลงในไฟล์ `docs/issues/001-clarification.md` ในรูปแบบ Markdown

ตรวจผลจาก ChatGPT:

- Facts ตรงกับ Issue ต้นทาง: ☐ ใช่ ☐ ไม่ใช่
- Assumptions ถูกแยกออกจาก Requirement: ☐ ใช่ ☐ ไม่ใช่
- Open Questions มีผลต่อการตัดสินใจจริง: ☐ ใช่ ☐ ไม่ใช่
- ไม่มี Feature หรือ Rule ใหม่ที่ Issue ไม่ได้ระบุ: ☐ ใช่ ☐ ไม่ใช่
- จุดที่ยังต้องยืนยันถูกทำเครื่องหมาย: ☐ ครบ ☐ ไม่ครบ

คำถามสำคัญที่ต้องชี้แจง:

| ลำดับ | คำถาม | เหตุผลที่ต้องถาม | คำตอบ / สถานะ |
|---:|---|---|---|
| 1 | ______________________________ | ______________________________ | __________________ |
| 2 | ______________________________ | ______________________________ | __________________ |
| 3 | ______________________________ | ______________________________ | __________________ |

สรุป Clarified Issue Description:  
________________________________________________________________________  
________________________________________________________________________

### Part 15: สร้าง PRD ด้วย ChatGPT

ให้ ChatGPT ใช้ Clarified Issue Description และ Template ใน `worksheets/templates/prd-template.md` สร้าง PRD โดยไม่ขยาย Scope จาก Issue แล้วนำผลลัพธ์กลับมาบันทึกใน Repository

ต้องเข้า /plan mode ก่อน แล้วจึงใช้ Prompt ใน ChatGPT:

> คุณคือ Product Manager จัดทำ PRD สำหรับการเปลี่ยนแปลงในระบบ IT Ticket Tracker
>
> Input:
> -  `docs/issues/001-issue.md`
> - `docs/issues/001-clarification.md`
> - เนื้อหาจาก `worksheets/templates/prd-template.md`
>
> สร้าง PRD โดยใช้หัวข้อและลำดับจาก Template ครบทุกหัวข้อ:
> - Problem and Evidence
> - Users and Jobs
> - Goal / Success Metric
> - In Scope
> - Out of Scope
> - Functional Requirements
> - Non-functional Requirements
> - Acceptance Criteria
> - Risks and Assumptions
> - Rollback / Disable Strategy
>
> กติกา:
> - รักษา Scope ของ Issue และ Clarified Issue Description
> - แยก Requirement ออกจาก Assumption
> - Acceptance Criteria ต้องเขียนในรูป Given / When / Then และมีรหัส `AC-xx`
> - Evidence/Test ต้องระบุวิธีตรวจที่เป็นไปได้ โดยยังไม่เขียน Test Code
> - ห้ามเพิ่ม Authentication, Role, Database, Delete, Pagination, Sorting หรือ Feature อื่นที่ Issue ไม่ได้ร้องขอ
> - หากข้อมูลยังไม่ได้รับการยืนยัน ให้ระบุเป็น Assumption หรือ Open Risk แทนการกำหนดเป็น Requirement
>
> ส่งผลลัพธ์เป็น Markdown ที่พร้อมบันทึกเป็น `docs/issues/001-prd.md`
> ก่อนเขียนไฟล์ ให้ตรวจว่า PRD ใช้ Template ครบทุกหัวข้อ สอดคล้องกับ Issue และไม่มี Scope ใหม่ หลังเขียนไฟล์ให้รายงานเฉพาะผลการตรวจและ Path ของไฟล์ ห้ามแก้ Production Code หรือ Tests
>

ตรวจความครบถ้วนของ PRD:

| หัวข้อ | มีข้อมูล | ตรวจสอบกับ Issue แล้ว |
|---|---|---|
| Problem and Evidence | ☐ | ☐ |
| Users and Jobs | ☐ | ☐ |
| Goal / Success Metric | ☐ | ☐ |
| In Scope | ☐ | ☐ |
| Out of Scope | ☐ | ☐ |
| Functional Requirements | ☐ | ☐ |
| Non-functional Requirements | ☐ | ☐ |
| Acceptance Criteria | ☐ | ☐ |
| Risks and Assumptions | ☐ | ☐ |
| Rollback / Disable Strategy | ☐ | ☐ |

ตรวจ Traceability:

| Issue Fact / Evidence | Clarified Requirement | PRD Functional Requirement | Acceptance Criteria |
|---|---|---|---|
| __________________ | __________________ | FR-____ | AC-____ |
| __________________ | __________________ | FR-____ | AC-____ |
| __________________ | __________________ | FR-____ | AC-____ |

- Requirement ทุกข้อย้อนกลับไปยัง Issue หรือคำตอบที่ยืนยันแล้วได้: ☐ ใช่ ☐ ไม่ใช่
- Acceptance Criteria ทุกข้อผูกกับ Functional Requirement: ☐ ใช่ ☐ ไม่ใช่
- มี Assumption ถูกเขียนเป็น Requirement โดยไม่ได้ยืนยัน: ☐ ไม่มี ☐ มี
- มี Scope ที่เกินจาก Issue #1: ☐ ไม่มี ☐ มี โปรดระบุ: ________________

## ชิ้นงานที่ต้องส่ง

- Repository `natawutn/day3-activity-code` ที่ Clone และเปิดเป็น Workspace แล้ว
- ผลตรวจการติดตั้งและ Authorize GitHub Plugin
- `docs/issues/001-issue.md`
- `docs/issues/001-clarification.md`
- `docs/issues/001-prd.md`
- ตาราง Traceability ระหว่าง Issue, Clarified Description, Requirements และ Acceptance Criteria

## เกณฑ์ผ่าน

- ☐ GitHub Plugin ติดตั้ง Enabled และ Authorize ด้วยบัญชีที่เข้าถึง Repository ได้
- ☐ Clone Repository `natawutn/day3-activity-code` สำเร็จ
- ☐ ตรวจ Current Branch, Remote และโครงสร้าง Workspace ครบ
- ☐ อ่าน Issue #1 ผ่าน GitHub Plugin โดยตรง
- ☐ แยก Facts, Assumptions และ Open Questions ชัดเจน
- ☐ Clarified Issue Description รักษาเจตนาและ Scope ของ Issue เดิม
- ☐ PRD ใช้หัวข้อจาก `prd-template.md` ครบทุกหัวข้อ
- ☐ Acceptance Criteria ตรวจสอบได้และเขียนเป็น Given / When / Then
- ☐ Traceability ย้อนกลับจาก Acceptance Criteria ไปยัง Issue ได้
- ☐ ไม่มีการแก้ไข Production Code หรือ Tests ใน Lab นี้
- ☐ ไม่มี Feature หรือ Business Rule ที่เกินจาก Issue #1
