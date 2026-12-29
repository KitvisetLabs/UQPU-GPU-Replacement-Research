# EXP00 one-witness exact syndrome DP vs complete argmax output — 2026-12-29 18:50 TH

Staged actual CPU control. Prior [cycle rank scaling](QGR_EXP00_CYCLE_RANK_SCALING_2026-12-29.md) retains every maximizing parity assignment; full-output degeneracy grows exponentially even for small cactus graphs. Distinct accepted-task goal is **one exact optimum witness**, not complete argmax. Keep one deterministic first maximizing mask per syndrome, not all ties; same number of state transitions and peak score states, but never materialize other maximizing outputs. Verify witness score/feasibility and membership in exact full argmax for seven frozen train/validation plus eight separate synthetic cactus cases, analytic synthetic optimum/count. Measure both resident scopes on same shared host with 11×5 raw batch means; note witness vs full output different tasks, no equivalence/quantum speed claim. Single-witness exact optimum is stronger quality than one near-optimal accepted sample but not full argmax, and classical resource still depends exponentially on cycle rank. No holdout/physical target/full EXP01. [runner](../benchmarks/experiments/qgr_graph_single_witness_dp.py) via pinned graph CI.

Sources Kanutsanan Pongpanna/KitvisetLabs [cycle DP](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/b38193581e97bf2f7481c944ca19ec8bd35234a2/benchmarks/experiments/qgr_graph_cycle_syndrome_dp.py), [synthetic scaling](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/b38193581e97bf2f7481c944ca19ec8bd35234a2/benchmarks/experiments/qgr_graph_cycle_rank_scaling.py), original Apache-2.0; CPython/PSF [time](https://docs.python.org/3.12/library/time.html), [PSF license](https://docs.python.org/3.12/license.html), pinned CI3.12.16. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT output contract and cycle constraints, YA same score/one witness ≠ all ties, DS do not use expensive full-output classical baseline to exaggerate quantum sample advantage. Common corpus map pinned, LM003 evidence/cost context not physical proof, strict inverse unchanged. Next gauge satisfiable signed-edge structure even high rank and workload selection/freeze, actual target/GPU pending.

## Observed actual same-host output-scope diagnostic

[Run 52514857125](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52514857125), job 162469383648, SUCCESS on exact [94e153b2c492c86437acd8aeccb7bf4ea0ab3fed](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/94e153b2c492c86437acd8aeccb7bf4ea0ab3fed); [raw JSON](../benchmarks/results/qgr-exp00-single-witness-dp-2026-12-29.json). All15 exact one-witness membership and score checks, same state transitions/peak as full DP. Actual resident medians µs per distinct output scope:

| Case | Full optimal assignments | Full-output DP | Single-witness DP |
|---|---:|---:|---:|
| train-star5 | 2 | 9.798 | 8.687 |
| train-cycle4 | 2 | 11.006 | 9.438 |
| train-path6 | 2 | 11.157 | 9.885 |
| train-branch6 | 2 | 11.076 | 9.945 |
| validation-grid2x4 | 2 | 39.379 | 30.960 |
| validation-prism6 | 2 | 45.884 | 33.458 |
| validation-k23 | 4 | 22.489 | 14.816 |
| synthetic-cactus-r0-tail16 | 2 | 26.540 | 23.775 |
| synthetic-cactus-r1-tail0 | 6 | 15.333 | 7.910 |
| synthetic-cactus-r2-tail0 | 18 | 50.076 | 13.815 |
| synthetic-cactus-r4-tail0 | 162 | 603.336 | 46.433 |
| synthetic-cactus-r6-tail0 | 1458 | 6982.329 | 190.574 |
| synthetic-cactus-r2-tail16 | 18 | 162.714 | 44.288 |
| synthetic-cactus-r2-tail64 | 18 | 562.836 | 153.805 |
| synthetic-cactus-r4-tail64 | 162 | 5272.136 | 447.931 |

Rank6 synthetic cactus: 1458 exact optima, full output about6.98ms vs exact one witness0.191ms (~36.6× different task cost). Frozen grid 39.38 vs30.96µs. This demonstrates why matching a quantum sample to classical full-optima cost is unfair; use one-witness and accepted-task baseline as appropriate, not measured QPU speed claim. No GPU/heldout or complete EXP01. Next sign preference consistency can make even high-rank graphs easy, workload stratification needed.
