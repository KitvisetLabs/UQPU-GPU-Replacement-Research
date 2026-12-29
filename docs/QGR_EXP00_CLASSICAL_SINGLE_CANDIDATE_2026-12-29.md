# EXP00 objective-only single-candidate CPU control — 2026-12-29

Staged actual host results pending. Previous [sample quality](QGR_EXP00_SAMPLE_ACCEPTANCE_OPTIMUM_2026-12-29.md) establishes single accepted/optimal probability ≠ full argmax. Distinct CPU task: 128 fixed seeds per method per seven train/validation cases. Same random bit initial mask, uniform candidate vs exact-integer greedy local improvement (max positive single-flip signed gain, minimum vertex tie, stop at local optimum). No optimum input or acceptance threshold in algorithm; only audit after candidate generated against frozen exact certificate. Time candidate generation + scoring with resident graph, not full accepted-task latency; raw per-seed time/score/acceptance/optimum/flip counts retained. Verify nondecreasing score and final local optimum for every greedy candidate. Descriptive fixed-seed empirical outcomes, not population probability or matched physical QPU work. No test, physical sampling or hardware advantage. [runner](../benchmarks/experiments/qgr_graph_classical_candidate.py) via pinned graph workflow.

Sources Kanutsanan Pongpanna/KitvisetLabs [integer exact comparator source](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/959be386f3bc7436d14593090b77f3fca4dc9997/benchmarks/experiments/qgr_graph_cpu_baseline.py), original [Apache-2.0](../LICENSE); Python/PSF [random](https://docs.python.org/3.12/library/random.html), [time](https://docs.python.org/3.12/library/time.html), [PSF license](https://docs.python.org/3.12/license.html), pinned Python3.12.16. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT objective-only initialization and gain conditions, YA local optimum can be non-global, DS separate quality audit and candidate timing instead of false comparable speed claim. Common corpus [map](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/0a433f7fa593c65ada43f6f09d9f82108b690d48/research/LM-COMMON-CORPUS-29-R01.md) LM003 evidence and budget discipline, LM028/016 method contextual only. Next predeclare comparable accepted-task cost and larger frozen graph cases before heldout. A/F actual shared CPU if observed, rest empirical hardware blocked; strict inverse unchanged.

## Observed actual CPU single-candidate diagnostic

[Run 52510582520](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52510582520), job 162455053862, SUCCESS on exact [64bbf3fcdb3b1b964930ae5406c7efe83713fd63](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/64bbf3fcdb3b1b964930ae5406c7efe83713fd63); [raw per-seed JSON](../benchmarks/results/qgr-exp00-classical-single-candidate-2026-12-29.json). Actual shared host x86_64, Python 3.12.16, 896 monotone-improvement/local-optimum controls. Per 128 seeds, accepted/optimum counts and candidate-only median microseconds:

| Case | Uniform accepted/optimum | Greedy accepted/optimum | Uniform median µs | Greedy median µs |
|---|---:|---:|---:|---:|
| train-star5 | 6/6 | 128/128 | 5.558 | 13.085 |
| train-cycle4 | 14/14 | 128/128 | 5.528 | 10.055 |
| train-path6 | 3/3 | 74/74 | 5.639 | 14.442 |
| train-branch6 | 4/4 | 85/85 | 5.708 | 15.043 |
| validation-grid2x4 | 5/0 | 128/72 | 6.095 | 24.606 |
| validation-prism6 | 8/5 | 102/102 | 6.009 | 17.260 |
| validation-k23 | 15/15 | 128/128 | 5.728 | 11.627 |

Grid greedy 128/128 accepted yet only72/128 optimum; path74/128 and branch85/128 reached optimum, retaining local-stall adverse cases. Strong objective-only classical baseline without reference selection; no claim comparable full accepted-task timing, QPU sample execution or universal superiority. Next matched target accepted-task cost and larger prespecified graph families, exact full argmax remains scoring reference; heldout untouched.
