# Ordered index-value scope (2026-12-30 ICT)
Research owner: Kanutsanan Pongpanna.

[R93 transient scope](QGR_EXP05_PACKED_OPERATOR_TRANSIENT_SCOPE_2026-12-30.md) exact 5d8909e4e9d5759973a0a5bee9c9df152d7ea442. Equal-value index swap and duplicate may leave value-stream digest and exact total unchanged. Test separate index+value transcript digest and full coverage check; 2B index adds 2B per record, generation/verification workspace not bounded. Arithmetic schedule versus spatial identity and independent expected pin remain distinct; no strict inverse relaxation or hardware claims. Conditional adverse controls.

Run `python benchmarks/experiments/qgr_exp05_ordered_index_value_scope.py`. Actual immutable CPU CI52785217163 passed: equal-value swap and duplicate preserve T2 and value digest; index+value digest denies both, full coverage permits swap but rejects duplicate. Transcript14→28B, fixture-only expected pin and preparation cost unbounded; strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-ordered-index-value-scope-2026-12-30.json).
