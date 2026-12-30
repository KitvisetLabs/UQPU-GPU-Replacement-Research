# Fragmented pause segment scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R101 pause streak](QGR_EXP05_FRAGMENTED_PAUSE_STREAK_SCOPE_2026-12-31.md), exact 90791470e18e76cc8a3acbbb828d7f47ae11460a. Simulated two independently opened 50B segments of original wire, two pauses each; local reset cap2 does not establish aggregate pause cap3. Retained global counter denies, cap4 full digest and T2. Each segment EOF distinct. No actual transport/clock, no physical workspace or I/O claim, strict inverse unchanged. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_fragmented_pause_segment_scope.py`. Actual immutable CPU CI52801399224 passed: local reset and global4 T2, 4 pauses/118 requested/100 returned/2 segments; global3 denies on fourth pause at71 requested/54 returned/1 complete segment. Simulated stream only; strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-fragmented-pause-segment-scope-2026-12-31.json).
