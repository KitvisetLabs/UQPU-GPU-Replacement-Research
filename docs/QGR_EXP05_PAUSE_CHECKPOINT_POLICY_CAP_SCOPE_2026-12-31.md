# Pause checkpoint policy cap scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R103 checkpoint counter](QGR_EXP05_PAUSE_CHECKPOINT_COUNTER_SCOPE_2026-12-31.md) exact 0da2e8b9bae66ee0f2742db0fe0c8ad2b8212e76. Legacy 44B counter/prefix pin does not bind external pause cap; same checkpoint cap3 denies and cap4 admits. Tagged QPC2 includes cap+full wire digest+prefix+offset+counter; independent expected cap3 denies cap replacement, self/co-replacement revives. Toy simulated stream, no protected policy or physical I/O, strict inverse unchanged. Conditional adverse method.

Run `python benchmarks/experiments/qgr_exp05_pause_checkpoint_policy_cap_scope.py`. Actual immutable CPU CI52805133964 passed: legacy44B same pin cap3 deny/cap4 accept; scoped80B independent cap pin denies substitution, co-replacement revives. Protected source null, simulated stream only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-pause-checkpoint-policy-cap-scope-2026-12-31.json).
