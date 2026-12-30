# Checkpoint semantic counter scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R106 dual checkpoint](QGR_EXP05_DUAL_CHECKPOINT_COUNTER_SCOPE_2026-12-31.md) exact 38b07ead19924ea4c2993aca81defcc0d7131307. QDC1 checkpoint at completed50B segment implies at least51 logical requested bytes including EOF. Zero/offset-only counters semantically impossible, but plausible undercount51 and pause0 passes lower bound, self-rehashed toy result T2. Independent expected pin rejects. No protected counter or physical I/O, strict inverse unchanged. Conditional adverse test.

Run `python benchmarks/experiments/qgr_exp05_checkpoint_semantic_counter_scope.py`. Proposed until immutable CI.
