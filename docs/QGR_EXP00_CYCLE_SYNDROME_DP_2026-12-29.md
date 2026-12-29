# EXP00 exact cycle-syndrome dynamic program — 2026-12-29 18:40 TH

Staged actual shared CPU timing. Tree signed MaxCut direct constraints solve rank0; non-tree graphs require cycle feasibility. Build independent spanning tree, fundamental cycles (each chord unique syndrome bit), then DP over 2^r syndromes, maximizing exact scaled integer signed edge score and preserving all maximizing parity masks at each syndrome. Decode parity only if all edges agree with tree assignment, reconstruct global complements; verify full optimum/degenerate argmax against frozen certificates and independent brute. Actual state transitions/peak states and resident vs accepted prepare/solve/validate timing; all seven train/validation, nonzero-rank single-chord infeasible defection rejected; synthetic zero edge and odd positive triangle. Complexity depends on cycle rank and output degeneracy, **not a universal polynomial MaxCut solver**. No holdout, actual target/GPU/QPU or full EXP01. [runner](../benchmarks/experiments/qgr_graph_cycle_syndrome_dp.py) via pinned graph CI.

Source Kanutsanan Pongpanna/KitvisetLabs [exact host graph source](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/f274139403a0173e2268b63ff96b801bddb19f6a/benchmarks/experiments/qgr_graph_cpu_baseline.py), [tree exact result](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/f274139403a0173e2268b63ff96b801bddb19f6a/benchmarks/results/qgr-exp00-signed-tree-exact-2026-12-29.json), original Apache-2.0; CPython/PSF [fractions](https://docs.python.org/3.12/library/fractions.html), [PSF license](https://docs.python.org/3.12/license.html), Python3.12.16 CI. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT cycle constraints/rank independent of graph labels; YA corrupt chord, zero edge and odd cycle; DS retain classical strong baseline, no hardware extrapolation. Common [corpus map](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/0a433f7fa593c65ada43f6f09d9f82108b690d48/research/LM-COMMON-CORPUS-29-R01.md) contextual method/FinOps only; no source instructions. Next controlled different-rank synthetic scaling and preregistered hard workload, no heldout tuning. A/F CPU, other physical/economic lanes blocked, strict inverse unchanged.

## Observed actual shared CPU diagnostic

[Run 52513186608](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52513186608), job 162463792092, SUCCESS on exact [1d5e70bf457d1a4b8de149381167f2c611304072](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/1d5e70bf457d1a4b8de149381167f2c611304072); [raw JSON](../benchmarks/results/qgr-exp00-cycle-syndrome-dp-2026-12-29.json). All seven train/validation exact full optima/argmax agree independent brute and frozen certificates; four non-tree chord-parity invalid controls, zero-edge and odd-cycle controls. Actual state transitions and median host microseconds:

| Case | Cycle rank | Peak states | State transitions | Resident DP median µs | Accepted median µs |
|---|---:|---:|---:|---:|---:|
| train-star5 | 0 | 1 | 8 | 6.611 | 17.476 |
| train-cycle4 | 1 | 2 | 14 | 7.470 | 18.486 |
| train-path6 | 0 | 1 | 10 | 7.589 | 20.370 |
| train-branch6 | 0 | 1 | 10 | 7.622 | 20.655 |
| validation-grid2x4 | 3 | 8 | 106 | 26.407 | 48.837 |
| validation-prism6 | 4 | 16 | 134 | 31.111 | 51.674 |
| validation-k23 | 2 | 4 | 38 | 15.379 | 30.688 |

Cycle rank 0–4 here; exact DP states remain bounded by 2^r and reconstruct complete optima. This is a stronger classical constraint-exploiting comparator for low-rank graphs, not universally efficient when rank/output grows. Compare rank-controlled synthetic scaling next; no actual QPU/GPU/heldout or full EXP01. Strict inverse unchanged.
