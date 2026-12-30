# Fragmented pause streak scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R100 pause EOF](QGR_EXP05_FRAGMENTED_PAUSE_EOF_SCOPE_2026-12-31.md), exact 4752f2763f83705a3d2e732d0f5c2291d0001f39. Simulated three spread vs three consecutive None pauses, total cap3, consecutive cap2/3 and total2. Both controls distinct; fixed overall read/call budgets. No actual network/clock, busy-wait recommendation, or physical I/O, strict inverse unchanged. Conditional adverse method.

Run `python benchmarks/experiments/qgr_exp05_fragmented_pause_streak_scope.py`. Actual immutable CPU CI52799574198 passed: spread3 total3/consecutive2 and burst3 consecutive3 both T2 (29 calls/113 requested/100 returned); burst consecutive2 denies3 calls/12B/0 returned; spread total2 denies5 calls/20B/8 returned. Simulated stream only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-fragmented-pause-streak-scope-2026-12-31.json).
