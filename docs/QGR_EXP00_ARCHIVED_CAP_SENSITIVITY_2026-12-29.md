# EXP00 archive CZ cap coverage sensitivity — 2026-12-29 17:36 TH

Actual derived reanalysis of [observed archived CZ grid](QGR_EXP00_ARCHIVED_CZ_GRID_PROXY_2026-12-29.md). Execute same ECMAScript packet kernel directly in hosted V8 (engine version not exposed; no Node CLI claim), bind all 84 prior prefix records bit-for-bit semantically, calculate four cap factors (half, same, twice, quadruple), 336 comparisons; verify exact first common evaluation cap and cap-minus-one for both methods, 168 boundary checks. Retain all first grid-best prefix cap thresholds. Common cap at factor1 is minimum of both full-grid translated proxy costs; no favorable angle selection and no heldout. Missing evaluation remains null.

| CZ weight | Factor | star higher | ordinary higher or tie | star no evaluation |
|---:|:---|---:|---:|---:|
| 1 | 1/2 | 23 | 5 | 0 |
| 1 | 1/1 | 24 | 4 | 0 |
| 1 | 2/1 | 28 | 0 | 0 |
| 1 | 4/1 | 28 | 0 | 0 |
| 5 | 1/2 | 15 | 5 | 8 |
| 5 | 1/1 | 22 | 6 | 0 |
| 5 | 2/1 | 26 | 2 | 0 |
| 5 | 4/1 | 28 | 0 | 0 |
| 10 | 1/2 | 12 | 4 | 12 |
| 10 | 1/1 | 17 | 3 | 8 |
| 10 | 2/1 | 24 | 4 | 0 |
| 10 | 4/1 | 26 | 2 | 0 |

At CZ10 half cap star unable to evaluate 12/28; ordinary higher/tie4; quadruple cap still two ordinary higher/tie; star win not universal even there. Different proxy weights/resources and order matter; no measured physical cost, hardware advantage or real QPU. [Actual raw record](../benchmarks/results/qgr-exp00-archived-cap-sensitivity-2026-12-29.json); reproduce with `node benchmarks/experiments/qgr_exp00_archived_cap_sensitivity.mjs --check` (Node wrapper provided, not independently run in this packet; exact same pure kernel executed), wrapper verifies grid SHA256 against actual SDK record. No runtime dependencies.

Sources Kanutsanan Pongpanna/KitvisetLabs exact [SDK raw record](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/c312c8ed9e92b5dbbc50250b96aea8bdf9c6134d/benchmarks/results/qgr-exp00-archived-cz-grid-proxy-2026-12-29.json), [grid](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/c312c8ed9e92b5dbbc50250b96aea8bdf9c6134d/benchmarks/results/qgr-exp00-matched-ideal-grid-2026-12-29.json), original [Apache-2.0](../LICENSE), historical external sources and Qiskit rights in archive-grid document. [Abhidhamma method](ABHIDHAMMA_RESEARCH_BRIDGE.md): PT explicit cap/order/weights, YA boundary cap minus one and adverse case, DS retain missing as unknown and resist universal inference. A/B/C/D/F derived static SDK data reanalysis only; E/G/H empirical/process/economic inputs blocked; FND/EQN/BIO/FUS/FIN independent. Next predeclare acceptable coverage and resources rather than optimize on heldout; real target and measured EXP01 baseline open.
