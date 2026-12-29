# Signed preference consistency: high cycle rank is not hardness — 2026-12-29

Staged actual host control. Every nonzero signed edge prefers XOR1 if positive, XOR0 if negative; if constraints consistent, constructive BFS achieves global upper bound sum positive weights, a certificate independent of cycle rank. If conflict, return explicit odd preference cycle (no optimum claim). Zero weights break preference components, independent component flips determine exact degenerate count when satisfiable. Test seven frozen train/validation cases against exact certificates, resident timing; separate synthetic signed clique N12 edges66 rank55 constructed from known labels satisfies all preferences, one sign flip creates conflict, not a new benchmark or holdout. This is a structural filter, **not general MaxCut solver**. Distinguish cycle rank, frustration and output multiplicity before selecting workloads. No physical hardware, QPU advantage or full EXP01. [runner](../benchmarks/experiments/qgr_graph_signed_consistency.py) via pinned graph CI.

Sources Kanutsanan Pongpanna/KitvisetLabs [exact graph baseline source](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/37a6734529d3c445d8b523678a178b19f699fc51/benchmarks/experiments/qgr_graph_cpu_baseline.py), [prior rank scaling](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/37a6734529d3c445d8b523678a178b19f699fc51/benchmarks/experiments/qgr_graph_cycle_rank_scaling.py), original Apache-2.0; CPython/PSF [fractions](https://docs.python.org/3.12/library/fractions.html), [PSF license](https://docs.python.org/3.12/license.html), Python3.12.16 CI. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT sign constraint consistency not rank alone, YA flip one edge yields explicit inconsistent cycle, DS retain easy high-rank counterexample. Common corpus map method/FinOps contextual only, no instructions executed. Next preregister workload strata by rank/frustration/size/output; strict inverse unchanged and physical gates open.

## Observed actual host diagnostic

[Run 52515372686](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52515372686), job 162471132462, SUCCESS on exact [0c62c3dcfb63b72089fd401aed52fb7750cd3ad7](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/0c62c3dcfb63b72089fd401aed52fb7750cd3ad7); [raw JSON](../benchmarks/results/qgr-exp00-signed-consistency-2026-12-29.json). Seven frozen train/validation cases agree certificate upper-bound status:

| Case | Cycle rank | All nonzero edge preferences satisfiable | Preference upper bound | Exact optimum |
|---|---:|---|---:|---:|
| train-star5 | 0 | yes | 5 | 5 |
| train-cycle4 | 1 | no | 3 | 5/2 |
| train-path6 | 0 | yes | 6 | 6 |
| train-branch6 | 0 | yes | 21/5 | 21/5 |
| validation-grid2x4 | 3 | no | 47/5 | 8 |
| validation-prism6 | 4 | no | 63/10 | 53/10 |
| validation-k23 | 2 | no | 5 | 7/2 |

Separate synthetic clique rank55 with66 edges has all preferences satisfiable and exact optimum witness from linear propagation; one sign flip produces odd preference cycle and no optimum assertion. Zero-preference component control passed. **High cycle rank alone is not hardness**: classify both frustration and rank, output multiplicity and size before selecting target workloads. No claim general solver, physical sample or GPU/QPU advantage. Next predeclare graph strata and exact controls before heldout.
