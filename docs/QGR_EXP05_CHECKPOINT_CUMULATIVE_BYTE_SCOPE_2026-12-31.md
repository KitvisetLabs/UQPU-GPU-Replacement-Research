# Checkpoint cumulative requested-byte scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R104 checkpoint policy scope](QGR_EXP05_PAUSE_CHECKPOINT_POLICY_CAP_SCOPE_2026-12-31.md) exact 40b680dfe3b0320b99b9da5af833cf2394f469e7. Two segments each requesting59B including pauses and EOF; full requested budget117 excludes final EOF. Checkpoint QBC1 binds cumulative requested count, cap and digests; independent expected pin denies reset, self-rehash may admit exact T2 despite118 actual requested bytes. Simulated stream, no protected policy or physical I/O, strict inverse unchanged. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_checkpoint_cumulative_byte_scope.py`. Proposed until immutable CI.
