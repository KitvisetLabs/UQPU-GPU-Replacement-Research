# EXP00 signed-tree constructive exact CPU comparator — 2026-12-29

Staged actual shared-host timing. Prior exact greedy basins show local stalls in path and branch trees, but tree MaxCut with signed edges admits all desired edge XORs simultaneously. For a connected tree, positive weights want XOR1, negative XOR0, zero unconstrained; propagate root-relative bits through nonzero edge components, reconstruct complements and all degenerate solutions, exact score sum positive. Constraint propagation linear before unavoidable output enumeration; only three frozen train tree graphs. Reject four non-tree train/validation graphs, zero-edge degeneracy synthetic check, positive triangle synthetic conflict (edge upper sum3 unattainable, brute optimum2). Exact integer/Fraction score and full argmax against certificate and independent brute. 31×20 timings via existing host comparator, resident vs accepted prep/validation. No test, native GPU/QPU or claimed universal classical advantage; demonstrates benchmark structure must not be hidden behind weak generic baseline. [runner](../benchmarks/experiments/qgr_graph_tree_exact.py) via pinned graph workflow.

Source Kanutsanan Pongpanna/KitvisetLabs [exact CPU comparator](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/2816b060be2cb2fa49cc7652dcece58d1cf6b5fe/benchmarks/experiments/qgr_graph_cpu_baseline.py), [prior exact greedy basins](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/2816b060be2cb2fa49cc7652dcece58d1cf6b5fe/benchmarks/results/qgr-exp00-exact-greedy-basins-2026-12-29.json), Apache-2.0; CPython/PSF [fractions](https://docs.python.org/3.12/library/fractions.html), [PSF license](https://docs.python.org/3.12/license.html), Python3.12.16. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT tree/no conflicting cycle, YA zero edges and triangle adverse, DS preserve strong structured classical solver. Common corpus map retained, LM003 capacity/evidence context only. Next non-tree graph methods distinct, larger preregistered workloads, no heldout. Strict inverse unchanged, physical target/EXP01 GPU blocked.

## Observed actual host diagnostic

[Run 52512425147](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52512425147), job 162461247606, SUCCESS on exact [4f7caf25a897696fddfa8d4519603227cefe39e8](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/4f7caf25a897696fddfa8d4519603227cefe39e8); [raw JSON](../benchmarks/results/qgr-exp00-signed-tree-exact-2026-12-29.json). Three frozen train trees exact complete optimum/argmax verified; four non-tree rejects, zero-edge degeneracy4 and positive triangle conflict controls. Actual median timing microseconds per call, raw batch measurements retained:

| Case | Exact optimum | Full argmax | Resident tree | Accepted tree |
|---|---:|---:|---:|---:|
| train-star5 | 5 | 2 | 4.932 | 12.494 |
| train-path6 | 6 | 2 | 5.495 | 14.460 |
| train-branch6 | 21/5 | 2 | 5.523 | 14.717 |

Constructive tree solves all three exactly, unlike local greedy traps. Strong structure-specific classical comparator must be retained; not general non-tree solver, hardware or QPU speed claim; test split untouched. Next non-tree cycle/general exact solver and larger preregistered workloads, full EXP01 remains blocked.
