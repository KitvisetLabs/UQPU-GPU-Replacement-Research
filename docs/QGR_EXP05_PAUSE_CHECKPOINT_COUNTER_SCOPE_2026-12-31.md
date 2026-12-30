# Pause checkpoint counter scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R102 segment scope](QGR_EXP05_FRAGMENTED_PAUSE_SEGMENT_SCOPE_2026-12-31.md) exact 1b31a2d99afa8bb9f1647b2ecc7e46484d3f0b0c. Simulated first segment two pauses, checkpoint binds offset+prefix digest+counter. Correct global cap3 denies resume, independent expected checkpoint digest denies counter reset; self-rehashed reset may admit exact T2 despite actual four pauses. No protected counter, physical I/O or strict inverse relaxation. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_pause_checkpoint_counter_scope.py`. Proposed until immutable CI.
