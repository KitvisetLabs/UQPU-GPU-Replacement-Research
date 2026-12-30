# Fragmented transcript request scope (2026-12-30 ICT)
Research owner: Kanutsanan Pongpanna.

[R98 early EOF admission](QGR_EXP05_TRANSCRIPT_EARLY_EOF_ADMISSION_2026-12-30.md) exact a19eedf14b85f31ab64f46e70c993e97dd8aee9b. Host BytesIO fixture intentionally returns at most4 bytes per request, so requested-byte allowance differs from returned length even before EOF. Compare retry-wide and ≤4-byte reads with cap101, verify exact same T2 and digest when complete. Buffered materialization and actual OS I/O unbounded; simulated fragmentation only, strict inverse unchanged. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_fragmented_transcript_request_scope.py`. Actual immutable CPU CI52796246400 passed: wide cap101 requests72/returns4 and holds; ≤4B chunk cap101 requests101/returns100 in26 calls T2; wide cap1000 requests797/returns100 in26 calls, T2. Simulated stream only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-fragmented-transcript-request-scope-2026-12-30.json).
