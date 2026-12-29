# UACE-001-T01 — Baseline Workload and Cost Ledger

**Status:** protocol ready; inventory and measurements not yet performed.

## Starter workload suite

| ID | Task | Acceptance test | Purpose |
|---|---|---|---|
| W01 | Deterministic utility (conversion, arithmetic, parsing) | Exact output | Test whether AI is unnecessary |
| W02 | Retrieval + grounded Q&A | Correctness and grounding/citation checks | Separate retrieval from generation |
| W03 | Summarization | Human rubric and key-fact coverage | Common token-heavy workload |
| W04 | Translation | Reference test set plus human review | Multilingual quality |
| W05 | Structured extraction | Exact schema and field accuracy | Small-model candidate |
| W06 | Coding/repair | Unit/hidden tests and security checks | Measure tool/agent overhead |
| W07 | Image understanding (optional) | Task-specific rubric | Multimodal path |
| W08 | Speech/audio (optional) | WER or task completion | Multimodal path |

Begin with public or synthetic data. Record license, source, version/hash, language, split, privacy class and contamination controls. Never upload private data without authorization.

## Platform inventory

Record only inspected devices: phone/mobile SoC, consumer PC/workstation, edge server, cloud instance. For each, capture exact CPU/SoC, GPU/NPU, RAM/VRAM, storage, OS/kernel, driver/runtime, power limits, cooling, network and telemetry access. Unknown stays unknown.

## Full cost boundary

Include acquisition and depreciation, electricity, power conversion, cooling/facility overhead, utilization/idle capacity, cloud/API/storage/egress charges, licenses, operations, maintenance, support, data/model preparation, training amortization, failures and retries. Report provider-side total cost separately from observed end-user price.

## Baseline procedure

1. Freeze workload, data, model/configuration and acceptance tests.
2. Inventory hardware/software and measurement availability.
3. Run correctness tests before timing.
4. Measure cold start and warm steady state separately.
5. Run single-request and representative concurrency profiles.
6. Start with at least five independent runs; increase repetitions to characterize variance.
7. Report p50/p95/p99, throughput, failure rate, quality, memory, bytes moved, energy (if measured), thermals and cost.
8. Publish privacy-safe logs, commands, manifests and commit hashes.

## Required artifacts

- Experiment record validated against the UACE JSON Schema.
- Workload manifest and acceptance tests.
- Hardware/software inventory.
- Raw logs or privacy-safe derived artifacts and analysis script.
- Summary table with variance, uncertainty and limitations.
- Reproduction instructions.

## Open questions

Which devices can contributors measure? Which tasks represent actual demand? Which costs are measured versus estimated? What quality threshold applies to each workload?

## 2026-12-29 correctness increment
[UACE-W01-001](../../research_lanes/A_quantum_programming_runtime/uace_w01/README.md) adds a fixed 12-case synthetic fixture, exact deterministic runner, and schema-validated experiment record. Actual 60/60 acceptance over five repetitions; no performance or price measurements yet.
