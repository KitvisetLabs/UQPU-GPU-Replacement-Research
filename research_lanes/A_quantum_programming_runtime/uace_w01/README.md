# UACE-W01-001 — deterministic utility correctness baseline

Date: 2026-12-29. **Evidence: SOFTWARE_TEST; correctness only.** Primary lane A; potential interfaces C (memory), E (energy), F (economics). The protocol is [UACE-001-T01](../../../docs/benchmarks/UACE-001_T01_BASELINE_AND_COST_LEDGER.md), [source main before experiment](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/40af3134d23a0faf9e00defac8cb697010b5fd0b). No model, GPU, QPU or smartphone was tested.

## What was tested

- 12 original, synthetic and non-private fixture cases: exact decimal add/multiply, Celsius/Fahrenheit and km/metre conversions, JSON extraction with Thai and JSON rejection for bad input. Five deterministic repetitions of the fixed suite.
- **Actual result: 60/60 exact expected outputs, 0 mismatches.** This includes two expected error responses. A schema check against the repository's [Draft 2020-12 record](../../../schemas/uace-experiment.schema.json) succeeded and deliberate invalid status and negative failed-task count were rejected. This test uses CPython 3.12.16 and installed jsonschema 4.26.0. Exact proposed script/functions and fixture/record were executed from memory in the accessible read-only environment; the following entrypoint reproduces the same code from a checked-out tree.

## Reproduction

```sh
# Python 3.12; use an existing environment with jsonschema==4.26.0
python research_lanes/A_quantum_programming_runtime/uace_w01/run_w01.py
```

Expected output: 12 cases × 5 repetitions, 60 accepted, zero failed, then schema validation and two negative schema checks. [Machine-readable experiment record](experiment-record.json), [fixture](w01-synthetic-v1.json), [runner](run_w01.py). Fixture SHA-256: `ed79a062aedc61d0fc6fa97d6e5aef48c06e35bbbc21eff6c340048484f673b0`.

## External references and rights (at point of use)

- Decimal arithmetic and JSON parsing use Python's standard library, Python Software Foundation and CPython contributors: [Decimal](https://docs.python.org/3.12/library/decimal.html), [JSON](https://docs.python.org/3.12/library/json.html), Python 3.12 API; [PSF license statement](https://docs.python.org/3.12/license.html), accessed 2026-12-29. No source copied.
- Schema validation uses [python-jsonschema](https://github.com/python-jsonschema/jsonschema/tree/a7277432b0f7bcd0551f6e589d30457017125df4), Julian Berman and contributors, v4.26.0 (tag dated 2026-01-07), commit `a7277432b0f7bcd0551f6e589d30457017125df4`; [MIT license](https://github.com/python-jsonschema/jsonschema/blob/a7277432b0f7bcd0551f6e589d30457017125df4/COPYING). It is an external development/testing dependency, not vendored or relicensed. The fixed fixture and runner are original project contributions.

## Cold-start next action

UACE-001-T01 is still open: this increment completes a correctness fixture, not full cost or hardware benchmark. Next acquire actual consented device inventory (see [T02](../../../docs/benchmarks/UACE-001_T02_HARDWARE_PROFILING_PROTOCOL.md)), define independent holdout cases and compatible permitted model baseline, measure matched cold/warm quality and system costs separately. Record latency, energy, memory and total-cost boundary only when available; null currently means unmeasured. Any correctness or quality regression falsifies equivalence; no lower-cost claim yet. No paid compute, private data, deployment, or empirical measurement is authorized by this artifact.
