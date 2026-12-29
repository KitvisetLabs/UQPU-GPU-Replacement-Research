# QGR-EXP-001 / EXP-00 — independent exact-reference packet

Date: 2026-12-29 | Lane A owner; cross-lane A/C/F software contract, B key-convention interface. **Status: partial EXP-00 software controls passed; target/SDK/QAOA and all physical/performance gates remain open.** [Starting main](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/1c78a3b63e168655a32d070a362a9c6723654ecb).

## Actual execution

An independent rational oracle using Python Fraction recomputed the exact signed objective, complete degeneracy/argmax and normalized-regret threshold. Compared direct, QUBO and Ising score forms from existing `compile_signed_maxcut` against that independent reference, then compared actual repository parity encoding/decoding against the independently enumerated feasible edge set, with all impossible edge strings rejected. Explicit single-register bit-order controls distinguish vertex0-left and qubit0-right; no live SDK adapter was executed.

- 10 existing frozen graphs, same 4/3/3 split; **688 logical assignments** checked.
- **7,072 physical edge strings** checked; **6,728 infeasible decodes rejected**; 344 feasible roundtrips. 32 enumerated logical states pass normalized regret <= 0.05; this is a count over all states, not algorithm success rate.
- Exact optimum and full reference argmax matched on all 10. Six independent hand-calculated positive controls and seven deliberately malformed controls passed/rejected as expected. Floating implementation comparisons use declared 1e-12 absolute tolerance; the independent rational scores are exact.

[Reproducible packet and per-case result](../benchmarks/results/qgr-exp00-exact-packet-2026-12-29.json); [runner](../benchmarks/experiments/qgr_exp00_exact_packet.py); [all 28 A–H pair review, selected multi-lane and blockers](../integration/INT-20261229-EXP00-EXACT-PACKET.json).

## Reproduction

```sh
PYTHONPATH=software/uqpu-prototype python benchmarks/experiments/qgr_exp00_exact_packet.py
```

Exact proposed Python code and pinned source modules and assets executed in memory on CPython 3.12.16 in the available read-only environment. The checkout invocation above loads the same source; no paid job or external inference. Reported SHA-256 checks bind manifest/reference; each per-case result preserves ID, split, full argmax and evidence label.

## Sources, credits and rights

Research direction/owner Kanutsanan Pongpanna; existing KitvisetLabs contributors and source artifacts (project Apache-2.0 only where original rights allow; [LICENSE](../LICENSE)): [Batch 146 contract](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/docs/BATCH_146_QGR_EXP001_EXECUTION_CONTRACTS.md), [frozen manifest](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json), [exact references](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/benchmarks/references/qaoa-parity-exact-references-2026-10-30.json) from 2026-10-30. Existing [signed objective](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/software/uqpu-prototype/uqpu/signed_maxcut_objective.py), [parity encoding](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/software/uqpu-prototype/uqpu/parity_encoding.py) and [SDK convention](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1c78a3b63e168655a32d070a362a9c6723654ecb/software/uqpu-prototype/uqpu/sdk_signed_maxcut.py) were used as implementation-under-test and convention reference, not duplicated. Python Software Foundation and CPython contributors' [Fraction](https://docs.python.org/3.12/library/fractions.html), [JSON](https://docs.python.org/3.12/library/json.html), [PSF license](https://docs.python.org/3.12/license.html): Python 3.12 API accessed 2026-12-29; no external code copied or vendored.

## Evidence and next gate

Scope re-audit preserved software-first current quantum-cloud target and all A–H; the integration record captures actual A/C/F semantics, B local interface partial, D/E/G resource blockers and H strategic constraints, FND/EQN review without fake equation/discovery. No hardware, model, real QPU, QAOA optimizer, performance, energy, price or physical phone compression demonstrated. Next: actual target/SDK measurement decoding and parity-QAOA energy certificate under the same frozen inputs; then EXP-01 matched CPU/GPU accepted-task baseline, and EXP-05 structured matrix only within evidence and authorization. All 28 pair statuses are reviewed here, not all advanced; blocked lanes require real data. Related open PRs #148, #149, #150 and #156 inspected for file scope; v2 or pending SDK work not duplicated, not merged, and inaccessible/unreviewed branch debt not claimed resolved.
