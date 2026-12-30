# Sampled read history scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R113 restored file history](QGR_EXP05_EVENT_RESTORED_FILE_HISTORY_SCOPE_2026-12-31.md) exact a0e582a28b9a16bbab3f663112297136f3354849. Actual temp file 50B, fixed 10B prefix/suffix sample vs temporary unsampled-range change then restore. Pre/post identity and sample match, independently expected full consumed digest denies. Sample not full history, no protected source/physical I/O or strict inverse relaxation. Conditional adverse test.

Run `python benchmarks/experiments/qgr_exp05_sampled_read_history_scope.py`. Actual immutable CPU CI52822632400 passed: 50B payload, 10B fixed sample misses transient positions20–26 mutation, pre/post identity digest matches; independent full consumed digest rejects. Protected read source null, ephemeral only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-sampled-read-history-scope-2026-12-31.json).
