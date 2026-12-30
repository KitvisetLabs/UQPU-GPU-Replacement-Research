# Research continuity / แนวทางสืบทอดงานวิจัย

Owner-directed scope, 2026-12-30: enable independent human and AI-agent continuation. Read existing repository guidance first; preserve its domain and history.

## Workflow / ขั้นตอน
- Maintain a dated roadmap, hypotheses, sources, experiment configurations, negative results, limitations and next steps. Distinguish evidence from speculation; never fabricate results.
- Track NVIDIA, Alibaba, Qwen, DeepSeek and Wan official releases, including variants, in a versioned model registry with upstream URL, revision, license, access restrictions, hardware and evaluation status. Prefer pinned upstream references over copying weights. Open weights do not necessarily mean open source. Apply models only where relevant to this repository.
- Evaluate against reproducible baselines with fixed datasets, seeds, environment and metrics; document cost, accuracy, safety and failure modes. Mark unexecuted experiments as proposed.
- Love-Money-AI-GPTs is the intended central conversation dataset hub. Import only authorized, privacy-reviewed exports; remove secrets and third-party personal data before public release. Preserve provenance, schema, dataset version and license; never claim complete coverage without an export inventory.
- Review upstream releases regularly, deduplicate entries, record changes, and leave a handoff for the next researcher. Prefer reviewable changes and preserve existing files.

## หลักการภาษาไทย
ให้มนุษย์และ AI Agent อื่นศึกษาต่อยอดได้โดยอิสระ บันทึกหลักฐาน สมมติฐาน วิธีทดลอง ผลลัพธ์ทั้งสำเร็จและล้มเหลว ข้อจำกัด และงานถัดไป ตรวจรุ่นโมเดลและใบอนุญาตจากต้นทางสม่ำเสมอ ไม่เผยแพร่ข้อมูลส่วนตัวหรืออ้างผลทดลองที่ยังไม่ได้ทำ และรักษาขอบเขตเฉพาะของแต่ละ repo
