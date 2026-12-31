# Original UQ EXP05 W04 — manifest acceptance versus actual task boundary

Research owner: Kanutsanan Pongpanna. สายเดิม UQ: ตรวจรายการงานที่ประกาศไว้ก่อน แยกเวลาอนุมัติรายการ คำนวณ และตรวจคำตอบบน host

Six new exact tasks, fixed ordered IDs/inputs and predeclared manifest hash plus expected answers. Reject truncated/trailing/duplicate/reordered/changed input before running tasks. Five warm repetitions of batch sizes1/8/32, separate manifest admission, task execution and output verification/digest wall times. Record actual accepted count and outputs. Host fixture only; no GPU/QPU/native model comparison, energy/memory or cost. Original queue distinct from SCM, Kit. Actual CPU CI [52963869166](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52963869166) passed. [Raw packet](../benchmarks/results/qgr-exp05-w04-manifest-acceptance-2026-12-31.json). Next: independent batch/frame manifest versions and cost-relevant descriptor overhead.
