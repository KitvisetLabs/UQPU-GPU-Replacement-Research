# Matched support residual cost — 2026-12-30 ICT
Research owner: Kanutsanan Pongpanna.

[R73 same-support exact dyadic controls](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/tree/0e68067f0e944838637c86f77139be5ed8bdd9c4) falsified predicted division count variation while all errors zero. Keep same N128 sparse RHS and one existing nonzero output coordinate, perturb by fixed dyadic delta0,2^-44,2^-42,2^-39. Identical input/output support and byte lengths. Independent exact math gives residual infinity2delta and forward infinity delta. Observe guarded division count and cap3000 separate from quality (residual1e-3, forward1e-12). No hypothesis forced; actual variation observed or not, preserve negative. No physical memory or hardware claim.

Proposed until immutable CI. Run `python benchmarks/experiments/qgr_exp05_matched_support_residual_cost.py`. Raw after actual execution. Canonical held-out unchanged; all lanes retained. Abhidhamma conditional lens: error and resource conditions distinct; retain R73 falsification, test controlled departure. Doctrine not proof. Next: independent residual support/size pairs to build conservative resource screening.
