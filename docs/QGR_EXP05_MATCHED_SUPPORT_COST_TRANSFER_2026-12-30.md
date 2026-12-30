# Matched support counts and exact work transfer — 2026-12-30 ICT
Research owner: Kanutsanan Pongpanna.

[R72 matched shape guard](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/tree/8fd8eddb7acefa6ec525f4a825bff910bf8b4193) separated input/output support. Now five independent N128 exact dyadic outputs with eight separated impulses and RHS24 nonzeros, identical reference520/vector1032B; vary signs, amplitudes and locations. Exact Green solve and binary64 recover output with zero errors. Observe guarded Euclidean division counts and predeclared cap3000; count equality alone cannot imply work equality. No hardware, physical memory or timing measurement.

Proposed until immutable CI. Run `python benchmarks/experiments/qgr_exp05_matched_support_cost_transfer.py`. Raw after actual execution. All canonical quality gates/held-out unchanged; all lanes retained. Abhidhamma conditional lens: isolate values and position with equal support, preserve adverse outcomes, doctrine not proof. Next: derive and validate conservative pre-read work envelope distinct from observed exact counts.
