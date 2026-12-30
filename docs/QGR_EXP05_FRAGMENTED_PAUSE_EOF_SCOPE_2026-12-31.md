# Fragmented pause/EOF scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R99 fragmented request scope](QGR_EXP05_FRAGMENTED_TRANSCRIPT_REQUEST_SCOPE_2026-12-30.md) exact 43090fc409e8ddb51f819972c78905080d441e47. Simulated BytesIO max4B fragment and explicit None pause (not EOF), bounded retry request and call limits. Test byte101 vs106, call27 vs28, no retry, short/trailing. No nonblocking network or OS credential access, physical I/O/workspace unbounded, strict inverse unchanged. Conditional adverse method.

Run `python benchmarks/experiments/qgr_exp05_fragmented_pause_eof_scope.py`. Actual immutable CPU CI52798262975 passed: byte101 holds at100 requested/96 returned/25 calls; byte106+28 calls T2 (106 requested/100 returned, two pauses); call27 holds after105 requested/100 returned. No retry, short and trailing deny. Simulated stream only; strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-fragmented-pause-eof-scope-2026-12-31.json).
