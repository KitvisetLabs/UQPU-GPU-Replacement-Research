# EXP00 exact greedy basins and conditional restarts — 2026-12-29 18:30 TH

Staged actual exact host enumeration. Prior [128-seed single-candidate](QGR_EXP00_CLASSICAL_SINGLE_CANDIDATE_2026-12-29.md) showed high accepted quality but local stalls. Enumerate every starting mask on seven frozen train/validation graphs under same deterministic objective-only max-positive-flip greedy, record terminal basins with exact signed scores; verify complement symmetry, local optimality and all previously measured seeded outcomes match final mask/score/flips. Audit only after candidate generation using exact certificates, not used by algorithm. Derive exact uniform-start accepted/optimum mass and conditional independent restart probabilities at budgets1/2/4/8/16/32; not actual sampled QPU, measured target work or matched optimizer budget. Explicit nonglobal terminal basins falsify global optimality. No test split, physical target or full EXP01. [runner](../benchmarks/experiments/qgr_graph_exact_greedy_basins.py) in pinned graph CI.

Sources Kanutsanan Pongpanna/KitvisetLabs [prior greedy source](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/976b1628d93bc3000d8c0b2b7d4ace39929d4640/benchmarks/experiments/qgr_graph_classical_candidate.py), original [Apache-2.0](../LICENSE); CPython/PSF [fractions](https://docs.python.org/3.12/library/fractions.html), [PSF license](https://docs.python.org/3.12/license.html), Python3.12.16 CI. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT basin/initial state and deterministic tie rule, YA complement and non-global terminal controls, DS retain stalls and distinguish exact conditioned restart mass from real hardware execution. Shared [common corpus map](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/0a433f7fa593c65ada43f6f09d9f82108b690d48/research/LM-COMMON-CORPUS-29-R01.md) LM003 cost governance, LM028/016 method analog only, no historical instructions executed; strict inverse unchanged. Next exploit tree-specific exact structure and fair accepted-output budget; A/F exact software, empirical hardware lanes blocked.

## Observed actual exact enumeration

[Run 52511937758](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52511937758), job 162459611515, SUCCESS on exact [5108534e8cc033df594f3d5d56ed3fa7eeb0ad59](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/5108534e8cc033df594f3d5d56ed3fa7eeb0ad59); [raw JSON](../benchmarks/results/qgr-exp00-exact-greedy-basins-2026-12-29.json). All 528 starting masks and complement/local-optimum controls, 896 prior actual seed outcomes reproduced exactly; eight nonglobal terminal masks, exact conditional restart mass:

| Case | Terminals | Nonglobal | Accepted | Optimum | 95% starts accepted/optimum |
|---|---:|---:|---:|---:|---:|
| train-star5 | 2 | 0 | 1 | 1 | 1/1 |
| train-cycle4 | 2 | 0 | 1 | 1 | 1/1 |
| train-path6 | 4 | 2 | 9/16 | 9/16 | 4/4 |
| train-branch6 | 4 | 2 | 11/16 | 11/16 | 3/3 |
| validation-grid2x4 | 4 | 2 | 1 | 75/128 | 1/4 |
| validation-prism6 | 4 | 2 | 23/32 | 23/32 | 3/3 |
| validation-k23 | 4 | 0 | 1 | 1 | 1/1 |

Grid exact greedy accepted mass1 but optimum75/128; path9/16 and branch11/16 local stalls. Conditional independent restarts alter exact mass, not matched physical work or empirical sample data. Three tree cases particularly easy structurally despite local stalls; pursue direct tree constraint propagation rather than use greedy as weak classical baseline; no heldout/GPU/QPU/full EXP01 or strict inverse change.
