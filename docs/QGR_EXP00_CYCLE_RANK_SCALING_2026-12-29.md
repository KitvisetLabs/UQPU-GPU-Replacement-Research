# Cycle-syndrome DP controlled rank/output scaling — 2026-12-29

Staged actual host diagnostic after [observed cycle-syndrome DP](QGR_EXP00_CYCLE_SYNDROME_DP_2026-12-29.md). Separate synthetic cactus graph controls, **not new frozen benchmark or holdout**: r edge-disjoint all-positive triangles share root0; signed alternating tail adds vertices without cycle rank. Each triangle max2 cut with three root-fixed choices; tail exact positive count, global complement => exact score 2r+ceil(tail/2), full argmax count2·3^r. Test r0/1/2/4/6 and tail0/16/64, verify every returned logical optimum, rank peak2^r and transitions≤2m2^r; full-output resident timing 11×5 repetitions with raw data. Controlled rank and output-degeneracy growth distinguish why small low-rank examples favor classical DP and why arbitrary larger graph is different. No physical target, heldout, optimized GPU/native/QPU advantage or universal polynomial claim. [runner](../benchmarks/experiments/qgr_graph_cycle_rank_scaling.py) via pinned CPU graph CI.

Sources Kanutsanan Pongpanna/KitvisetLabs [cycle DP exact source](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/d1cde8b15d091de8252c9e53d36049813cc6b5b0/benchmarks/experiments/qgr_graph_cycle_syndrome_dp.py), original Apache-2.0; CPython/PSF [time](https://docs.python.org/3.12/library/time.html), [PSF license](https://docs.python.org/3.12/license.html), Python3.12.16. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT rank, vertices and output multiplicity distinct; YA increasing rank vs fixed rank extension, exact analytic conditions; DS no transfer of synthetic timing to target QPU. Common corpus map contextual only, no source instructions; strict inverse unchanged. Next preregister larger high-cycle-rank task with accepted single-sample vs full-argmax output and matched resources; EXP01 physical baseline open.

## Observed actual synthetic diagnostic

[Run 52513761130](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52513761130), job 162465687135, SUCCESS on exact [6b0c6e5036962523588bad487cd8aae0227782bd](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/6b0c6e5036962523588bad487cd8aae0227782bd); [raw JSON](../benchmarks/results/qgr-exp00-cycle-rank-scaling-2026-12-29.json). Eight synthetic cactus/tail cases all match analytic optimum and complete argmax, verify every output. Actual resident DP medians (µs) include full output reconstruction:

| Rank | Tail | Vertices | Peak states | Transitions | Exact argmax count | Median µs |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 17 | 1 | 32 | 2 | 34.863 |
| 1 | 0 | 3 | 2 | 10 | 6 | 20.290 |
| 2 | 0 | 5 | 4 | 34 | 18 | 63.230 |
| 4 | 0 | 9 | 16 | 218 | 162 | 732.037 |
| 6 | 0 | 13 | 64 | 1146 | 1458 | 8990.979 |
| 2 | 16 | 21 | 4 | 162 | 18 | 213.699 |
| 2 | 64 | 69 | 4 | 546 | 18 | 766.143 |
| 4 | 64 | 73 | 16 | 2266 | 162 | 6871.666 |

At fixed rank2, adding64 tail vertices retains 4 states and18 outputs; transitions grow with edges. Raising rank2→6 at tail0 grows peak4→64 and full optima18→1458, distinct complexity. This explains why small low-rank frozen graphs have strong classical path, not a universal polynomial solver or a quantum comparison. Next preregister higher rank/different structures and output-aware accepted budget without modifying frozen split. No test/GPU/QPU.
