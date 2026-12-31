# Original UQ EXP05 W02 — paired host harness controls

Research owner: Kanutsanan Pongpanna. สายเดิม UQ: แยกเวลาโจทย์จำลองกับเวลาเครื่องมือทดสอบ ไม่ใช่การเทียบ GPU

New seven exact frozen tasks (strict JSON integer, sorting, mean, conversion, subtraction, counting, whitespace). Five paired cold task/no-op subprocess runs and warm task/no-op 100-repeat batches. No-op boundary measures interpreter/runner control, not a valid subtraction estimator or matched model benchmark; acceptance separate. Reject bool-as-int, string-as-int, noninteger list, unknown operation, wrong expectation. Actual host CPU wall only; no GPU/QPU/model/device comparison, cost or energy telemetry. Original queue distinct from SCM and Kit. Actual CPU CI [52961328196](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52961328196) passed. [Raw packet](../benchmarks/results/qgr-exp05-w02-harness-acceptance-2026-12-31.json). Next: vary batch sizes and separately record digest overhead.
