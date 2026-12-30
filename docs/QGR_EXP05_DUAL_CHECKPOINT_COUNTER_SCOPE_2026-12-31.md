# Dual checkpoint counter scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R105 cumulative bytes](QGR_EXP05_CHECKPOINT_CUMULATIVE_BYTE_SCOPE_2026-12-31.md) exact 4ef85152980e5a512a53a90f7a851c52807d3c59. Joint cumulative requested-byte cap117 and pause cap3, first segment59 bytes/two pauses. Check independent and co-reset counters: single reset still other cap denies, both reset/self-rehash may admit. Exact expected checkpoint pin binds both counters, caps, prefix and full wire, no protected state claimed. Simulated only no physical I/O, strict inverse unchanged. Conditional adverse checks.

Run `python benchmarks/experiments/qgr_exp05_dual_checkpoint_counter_scope.py`. Actual immutable CPU CI52808482148 passed: dual88B checkpoint correct pause denial, byte reset still pause deny, pause reset byte deny, co-reset+self-rehash admits T2; independently expected pin rejects all resets. Protected counters null, simulated stream only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-dual-checkpoint-counter-scope-2026-12-31.json).
