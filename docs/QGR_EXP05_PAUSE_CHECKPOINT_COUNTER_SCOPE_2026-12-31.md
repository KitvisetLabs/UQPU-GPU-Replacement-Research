# Pause checkpoint counter scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R102 segment scope](QGR_EXP05_FRAGMENTED_PAUSE_SEGMENT_SCOPE_2026-12-31.md) exact 1b31a2d99afa8bb9f1647b2ecc7e46484d3f0b0c. Simulated first segment two pauses, checkpoint binds offset+prefix digest+counter. Correct global cap3 denies resume, independent expected checkpoint digest denies counter reset; self-rehashed reset may admit exact T2 despite actual four pauses. No protected counter, physical I/O or strict inverse relaxation. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_pause_checkpoint_counter_scope.py`. Actual immutable CPU CI52803763396 passed: checkpoint44B counter2, correct resume cap3 denies at4, independent digest denies reset; self-rehashed reset false accepts exact T2 despite actual four pauses. Protected counter null, simulated only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-pause-checkpoint-counter-scope-2026-12-31.json).
