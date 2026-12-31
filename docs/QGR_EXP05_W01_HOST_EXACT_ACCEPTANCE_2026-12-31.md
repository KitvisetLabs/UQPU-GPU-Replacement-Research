# Original UQ EXP05/W01 — isolated host exact-acceptance baseline R151

Research owner: Kanutsanan Pongpanna. สายงานเดิม UQ: การวัดเวลาประมวลผลบน host ด้วยโจทย์จำลองที่มีคำตอบตายตัว แยกจาก SCM และ Kit

Separate original UQ task, based on canonical W01 conversion/arithmetic/parsing baseline. Six predeclared exact-output tasks; five cold interpreter-process launches and five warm in-process batches of 100 repetitions. Record wall_ns boundaries separately, accepted counts, malformed/wrong-output controls and deterministic output digest. Synthetic CPU host timing only, not a general benchmark; cold includes interpreter and stdout capture; warm includes Python validation. No matched GPU/LLM/QPU run, no energy/memory/cost telemetry and no replacement speedup claim. Not double credited to SCM or Kit. Actual CPU source CI pending. Next: separate task correctness, harness overhead, and matched permitted model runtime when available.
