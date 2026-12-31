# Original UQ EXP05 W03 — batch compute versus verification/digest boundary

Research owner: Kanutsanan Pongpanna. สายเดิม UQ: วัดเวลา host แยกการคำนวณและตรวจคำตอบของโจทย์จำลองในขนาด batch ต่างกัน

Six new fixed exact-output W03 tasks (median, gcd, JSON keys, affine unit conversion, division, strict bool). Five independent warm repetitions of batch sizes1,16,64, record actual execution wall and verification/digest wall separately. Accepted tasks count, external expected values and batch SHA-256, five invalid controls. No cold comparison, no hardware/model/energy/memory/cost measurement, no speedup or GPU replacement assertion. Original queue distinct from SCM and Kit. Actual CPU CI [52962484757](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52962484757) passed. [Raw packet](../benchmarks/results/qgr-exp05-w03-batch-digest-boundary-2026-12-31.json). Next: independently fixed manifest acceptance across variable-width batches.
