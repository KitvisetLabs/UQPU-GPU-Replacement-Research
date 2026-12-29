# Batch 146 — QGR-EXP-001 execution contracts and first workload freeze

**Date:** 2026-11-27  
**Starting main:** `0764c3e720daafaf0a3b1e778357dfb3821c5cc2` (reported at the end of Batch 145)  
**Status:** CONTRACTS FROZEN FOR IMPLEMENTATION; NO EXPERIMENT RUN CLAIMED  
**Evidence class:** SOFTWARE_CONTRACT / THEORY / MODEL_ONLY as explicitly separated below.

## Purpose

Move QGR-EXP-001 from a portfolio-level preregistration to executable, falsifiable first-stage contracts. This batch defines the exact acceptance boundary for EXP-00 and EXP-01 and selects a deliberately simple structured matrix family for the first EXP-05 feasibility study. It does not claim a quantum speedup, measured GPU result, simulator result, or QPU result.

## 1. EXP-00 — semantic and exact-reference control

### Frozen control workload

Reuse the existing signed-Max-Cut held-out fixtures and exact-reference assets already maintained by the repository. Do not create a second dataset, alter the train/validation/test split, or use test instances for tuning.

For every fixture, the canonical input is the signed weighted graph plus its frozen split/family metadata. The accepted classical reference is exhaustive enumeration for these small instances, including the complete set of maximizing assignments—not just one optimum.

### Required independent checks

1. Recompute the objective from canonical edges and a candidate bit assignment without calling the implementation under test.
2. Verify the declared sign convention and edge-weight convention using hand-calculated two- and three-vertex controls.
3. Verify bit order, vertex-to-qubit mapping, endianness and measurement-string decoding with basis-state controls.
4. Verify direct QUBO and edge-parity encodings represent the same logical objective after decoding.
5. Verify parity-cycle feasibility and reject infeasible bitstrings (fail closed; never silently repair).
6. Recompute optimum score and the full argmax set independently; preserve degeneracy.
7. Verify that every accepted output satisfies the frozen feasibility and normalized-regret contract.
8. Hash-bind the input manifest and exact-reference assets in every result record.

### Pass/fail rule

EXP-00 passes only if all controls agree exactly on all frozen fixtures and every deliberately malformed encoding/bit-order/decoder control is rejected. Any mismatch blocks all quantum-vs-classical performance comparisons. The existing Batch 143/144 artifacts provide useful controls, but their existence is not a claim that the new unified execution runner has passed.

### Outputs to implement

- machine-readable case manifest referencing existing immutable fixture IDs and hashes;
- independent reference evaluator;
- encoding/decoding cross-checks;
- positive and negative unit tests;
- per-case JSON result with evidence class and provenance.

## 2. EXP-01 — optimized classical/GPU baseline contract

EXP-01 must establish a trustworthy classical baseline before any QPU comparison. The benchmark harness must report two distinct scopes:

- **Kernel scope:** timed compute only, with inputs resident in the target memory; report this separately and never use it as the sole end-to-end result.
- **Accepted-task scope:** input generation/transfer, preprocessing, compute, synchronization, result extraction, validation and retries required to produce an accepted output.

For each run, record GPU model and architecture, CPU/host, RAM and VRAM, operating system, driver, runtime, compiler, library versions, precision mode, clock/power policy where accessible, batch size, warm-up, repetitions, synchronization method, input hash, output hash, correctness/quality, median and tail latency, throughput, peak memory, energy measurement method (or null with reason), and full software command/environment.

### Fairness and statistics

- Compare the same frozen workload, input, output contract, precision and acceptance threshold.
- Use a tuned, documented implementation appropriate to the GPU; include a CPU reference and a GPU implementation. Add multi-GPU only where the workload and scaling policy make it relevant.
- Separate compilation/JIT from steady-state execution and report both cold-start and warm measurements.
- Use paired inputs and fixed seeds; publish all repetitions, not only the best run.
- Report median, p95 and uncertainty intervals; do not infer a performance win from a single timing.
- Do not compare FLOP/s or TOPS against gate counts. Compare accepted useful tasks.
- No GPU hardware is presumed available in this workflow. If no physical GPU can be measured, mark the result DATA_BLOCKED and retain only a clearly labelled MODEL_ONLY or externally sourced baseline.

### Pass/fail rule

EXP-01 passes only when correctness is independently validated, the environment and commands are reproducible, and the baseline is sufficiently optimized and fully accounted. Missing hardware, energy telemetry or software provenance must be explicit; missing values are null, never fabricated.

## 3. EXP-05 first structured matrix candidate

### Candidate: one-dimensional Dirichlet Poisson operator

For dimension (N=2^m), define the real symmetric tridiagonal matrix

`A_N = tridiag(-1, 2, -1)`

with Dirichlet boundary conditions and a normalized right-hand side `b=e_1`. The accepted output is the single scalar

`z_N = b^T A_N^{-1} b = N/(N+1)`.

This is a compact-observable task, not a request to output the full solution vector. The exact scalar is an analytic reference and can be independently checked with a classical tridiagonal solve.

### Why this is the first candidate

- Sparse, structured and exactly specified matrix family.
- Closed-form reference makes semantic mistakes visible.
- The input/state preparation for `e_1` is simple and must be reported honestly.
- The observable is scalar, so the comparison does not pretend that a measured quantum state yields a full classical vector.
- It is intentionally a hard falsification baseline: classical tridiagonal algorithms are highly efficient, so no quantum advantage is presumed.

### Required quantum-side accounting

For every (N), report logical qubits, physical-qubit estimate separately, block-encoding normalization, oracle/query model and its construction cost, state-preparation cost, QSVT polynomial degree, controlled/reflection operations, gate count, two-qubit count, depth, ancillas, connectivity/routing, precision/error bound, shots or coherent estimation repetitions, measurement and postprocessing, QEC assumptions, and classical host work. If the access model assumes an oracle, its implementation cost cannot be set to zero without an explicitly justified hardware primitive.

### Classical comparator

Use a stable tridiagonal direct solver as the primary algorithmic baseline; include a dense solver only as a diagnostic, not as the deliberately weak comparator. Measure the scalar output and residual/forward error under the same precision target. Report input construction and complete accepted-task time separately from resident-kernel timing.

### Initial size sweep

Use (N in {16, 32, 64, 128, 256, 512, 1024}) for analytic and classical controls. Quantum resource estimation may extend to larger (N) only if the access model and precision are explicit. These are study points, not a claim that the QPU can run them.

### Falsification criteria

The candidate fails to show a useful crossover if state preparation/oracle construction, QSVT degree, precision, measurement, QEC, or host costs dominate the tridiagonal classical solve throughout the tested range. A negative result is retained and informs workload selection; it is not replaced with a more favorable problem after observing results without a new preregistration.

## 4. Cross-lane work opened

- **A:** reference evaluator, semantic IR and QSVT resource contract.
- **B:** provider-neutral capability metadata only; no job submission.
- **C:** state preparation, sparse-oracle construction, output bandwidth and host-memory boundary.
- **D:** logical-to-physical mapping, native gates and QEC assumptions.
- **E:** control/cooling/energy boundary; no unmeasured energy claim.
- **F:** baseline reproducibility, uncertainty, acceptance contract and cost-per-task.
- **G:** packaging/connectivity constraints only where supported by a target architecture.
- **H:** preserve the full GPU-replacement objective while clearly labelling this as one narrow workload.

## 5. Immediate implementation order

1. Implement EXP-00 independent reference and negative controls against the existing frozen fixtures.
2. Implement the EXP-05 analytic Poisson reference and classical tridiagonal baseline.
3. Add EXP-01 benchmark metadata/result schema and capture a physical GPU baseline only on a known available device.
4. Produce ideal-circuit and resource estimates only after the semantic contract passes.
5. Consider noisy simulation after ideal correctness; consider real QPU execution only after explicit user approval, credentials, a bounded budget and the preregistered gates.

## 6. Evidence and authorization boundary

This batch freezes contracts and a candidate mathematical workload. It does **not** report that EXP-00, EXP-01, or EXP-05 has been executed. No simulator, GPU benchmark, QPU job, energy measurement, hardware purchase or external spend is authorized or claimed. Paid QPU work and any external expenditure still require explicit user approval.

## 7. Handoff

The next agent should implement the independent EXP-00 evaluator and tests first, then the exact Poisson scalar reference and classical baseline. Preserve all frozen fixture hashes and test/holdout boundaries. Update this batch with actual commands, environment, outputs and failures only after running them.

## 2026-12-29 execution increment
[Partial EXP-00 exact reference packet](QGR_EXP00_EXACT_REFERENCE_PACKET_2026-12-29.md) now executes independent rational reference and existing signed-objective/parity controls on canonical v1 fixtures; 688 logical and 7,072 physical strings checked. Actual target/SDK-specific measurement and QAOA energy gates remain open. The original historical preregistration status is preserved above; this software packet does not establish quantum performance.

## 15:00 TH execution increment
[EXP-05 classical scalar reference](QGR_EXP05_POISSON_REFERENCE_2026-12-29.md) passes seven frozen sizes and six negative controls without hardware timing. Null resource fields prevent unsupported cost/qubit claims. EXP00 SDK/QAOA and EXP01 remain open; no quantum comparison.

[EXP05 exact signed-permutation LCU algebra](QGR_EXP05_POISSON_LCU_2026-12-29.md) verifies alpha=4 term identity on 2,032 columns; not PREP/SELECT construction or actual quantum resource estimate.

[Exact ideal PREP/SELECT block extraction](QGR_EXP05_IDEAL_PREP_SELECT_2026-12-29.md) verifies abstract A/4 block, 2,032 frozen columns/14 defect controls, not native synthesis, QSVT inverse or measured scalar.

[Abstract reversible SELECT synthesis](QGR_EXP05_REVERSIBLE_SELECT_2026-12-29.md) gives 22..46 high-level conditioned operations, not native gate count; 16,256 basis/inverse checks and all 2,032 composed block columns.

[Logical clean-ancilla SELECT](QGR_EXP05_CLEAN_ANCILLA_SELECT_2026-12-29.md) verified exact primitive X/Z/CCX operation lists; native decomposition, full QSVT and comparative timing remain open.

[Classical inverse residual polynomial candidate](QGR_EXP05_CHEBYSHEV_RESIDUAL_2026-12-29.md) seven spectral diagnostics under declared illustrative residual ε=0.001; not comparative precision freeze, QSVT degree or phase synthesis.

[Bounded odd inverse family](QGR_EXP05_BOUNDED_ODD_INVERSE_2026-12-29.md) satisfies parity and analytic bound but severe candidate degree/scale, negative feasibility retained. No realized QSVT degree or physical result.

[Revised bounded odd Chebyshev family](QGR_EXP05_BOUNDED_ODD_CHEBYSHEV_2026-12-29.md) improves candidate degree relative to geometric negative finding; analytic bound, 7 diagnostic sizes and 14 defects; no realized QSVT or hardware comparison.

[Conditional readout budget](QGR_EXP05_CONDITIONAL_READOUT_2026-12-29.md) derives conservative sufficient independent-binary trials for two prior scales; not measured shots, actual estimator or universal lower bound.

[Restricted iid necessary bound](QGR_EXP05_IID_READOUT_LOWER_BOUND_2026-12-29.md) conditional on two unknown-mean hypotheses, independent binary trials; prior sufficient JSON exact integers corrected, no actual resource claim.

[EXP00 portable phase/mixer controls](QGR_EXP00_PORTABLE_QAOA_CONTROL_2026-12-29.md): actual repository provider-neutral abstract statevectors matched independent model on seven training/validation fixtures, test untouched, actual SDK decoding pending.

[Abstract feasible star mixer control](QGR_EXP00_STAR_MIXER_CONTROL_2026-12-29.md) demonstrates quotient support conditional on feasible initial preparation; actual target SDK, prep/compilation cost and optimized comparison still open.

[Explicit clean parity prep](QGR_EXP00_CLEAN_PARITY_PREP_2026-12-29.md) verifies abstract gauge-fixed H/CNOT preparation and logical scratch uncompute, no SDK hardware or measured comparison.

[Composed abstract H/RZ/CX star circuit](QGR_EXP00_COMPOSED_STAR_GADGETS_2026-12-29.md) verifies full modeled prep/phase/mixer and actual logical gate-list counts, without SDK/native/physical claim or test tuning.

[Actual pinned Qiskit ideal control](QGR_EXP00_PINNED_QISKIT_CONTROL_2026-12-29.md) run 52490437749 PASS; seven train/validation composed fixtures and 14 key/inverse defects. SDK ideal evidence, not physical target or full heldout EXP00 completion.

[Actual SDK fixed-angle acceptance](QGR_EXP00_QISKIT_ACCEPTANCE_CONTRAST_2026-12-29.md) seven train/validation/18 controls, feasible star not consistently better accepted quality. No equal-budget performance or heldout test conclusion.

[Matched ideal evaluation-count grid](QGR_EXP00_MATCHED_IDEAL_GRID_2026-12-29.md): 32 identical points per method per case, exact training/validation optimum scoring, unequal logical gate counts; not matched physical work or heldout conclusion.

[Equal abstract gate cap replay](QGR_EXP00_EQUAL_GATE_CAP_REPLAY_2026-12-29.md) 28 order cases, stored ideal results only; not matched target execution or equal physical resource contract.

[Actual synthetic-basis transpilation control](QGR_EXP00_SYNTHETIC_BASIS_CONTROL_2026-12-29.md) verified 14 ideal equivalent circuits and 14 negative controls under no coupling map. Resource counts synthetic unrouted, not native physical costs or equal-budget winner.

[Actual all-angle synthetic Qiskit proxy](QGR_EXP00_ALL_ANGLE_BASIS_PROXY_2026-12-29.md): 448 translations, 14 selected-point SDK equivalence/score and 84 cap checks; no target map/native cost or final comparison.

[17:10 EXP00 static synthetic line routing](QGR_EXP00_STATIC_LINE_ROUTING_2026-12-29.md) staged; no actual hardware or holdout; expect layout-aware controls and routing counts.

Observed 52498434153 SDK success; 14 equivalences, all star fixed-angle synthetic line CX larger, actual hardware and heldout absent.

[Equal allocated synthetic width topology](QGR_EXP00_EQUAL_WIDTH_TOPOLOGY_2026-12-29.md) staged; no actual target or heldout.

Observed equal allocated width SDK control 52499132358 passed, adverse star CX all7 line/ring, added connectivity not uniform improvement; real target and EXP01 pending.

[Archive-induced static CZ topology](QGR_EXP00_ARCHIVED_CZ_TOPOLOGY_2026-12-29.md) staged; no live target or physical execution.

Observed 52500060698 pinned SDK archived topology success; all7 star routed CZ larger at fixed angles, raw JSON retained, no live target/physical result.

[Archive initial placement sensitivity](QGR_EXP00_ARCHIVED_PLACEMENT_2026-12-29.md) staged; no physical target or heldout.

Observed actual 52500532174 archive placement success, 42 exact controls and adverse star CZ 21/21; no actual target/heldout.

[Archive static CZ all-grid proxy](QGR_EXP00_ARCHIVED_CZ_GRID_PROXY_2026-12-29.md) staged; no physical cost or holdout.

Observed 52501880091 archive-grid SDK success, CZ1/5/10 star higher24/22/17 of28, eight no evaluation at CZ10. No native target or execution.

[Archive cap sensitivity](QGR_EXP00_ARCHIVED_CAP_SENSITIVITY_2026-12-29.md) actual derived 336 comparisons, no universal win; no target/heldout.

[EXP05 bounded ideal block SDK control](QGR_EXP05_PINNED_SDK_BLOCK_2026-12-29.md) staged, no QSVT or physical claim.

Observed EXP05 52503523619 SDK success; 22 projected columns, four negative and two selected decomposition checks; QSVT phase and physical baseline pending.

[Independent label product](QGR_EXP05_INDEPENDENT_LABEL_PRODUCT_2026-12-29.md) staged; no QSVT or native synthesis.

Observed 52503881970 SDK B² control all16 independent labels correct, all16 repeated shared labels incorrect. Dense representation not gate synthesis or QSVT.

[Bounded cubic ideal LCU](QGR_EXP05_CUBIC_LCU_CONTROL_2026-12-29.md) staged; normalize p(B)/2, no QSVT/native result.

Observed actual 52505095876 normalized cubic p(B)/2 all16 correct; missing sign/unscaled all16 defects each; no QSVT/native/inverse solver claim.

[Cubic inverse residual counterexample](QGR_EXP05_CUBIC_INVERSE_RESIDUAL_2026-12-29.md) actual minimax residual near1, correct cubic not useful uniform inverse; no phase/hardware.

[Observable-specific cutoff budget](QGR_EXP05_OBSERVABLE_CUTOFF_2026-12-29.md) staged, strict .001 unchanged; no phase/native claim.

Observed actual 52506577643 observable cutoff strict .001 q0 all7, no degree benefit; relaxed sensitivity only, no phase/native.

[EXP05 shared-host CPU scalar diagnostic](QGR_EXP05_HOST_CPU_SCALAR_BASELINE_2026-12-29.md) staged; GPU/complete EXP01 still blocked.

Observed 52507227069 actual host EXP05 CPU scalar diagnostic, seven sizes/resident+accepted scopes, raw timing and correctness; full EXP01 GPU remains DATA_BLOCKED.

[Conditional iid readout vs CPU budget](QGR_EXP05_IID_READOUT_CPU_BUDGET_2026-12-29.md) staged; no universal query bound or actual QPU throughput.

Observed actual 52508357615 conditional iid CPU budget arithmetic, N1024 Cheby >3.18e19 trials/s zero overhead; not hardware comparison; strict target unchanged.

[EXP00 shared-host graph CPU comparator](QGR_EXP00_HOST_CPU_GRAPH_BASELINE_2026-12-29.md) staged; no heldout or full EXP01.

Observed 52509023971 actual shared CPU graph exact comparator seven train/validation; full EXP01 GPU remains blocked, no quantum comparison.

[Sample acceptance vs full optimum coverage](QGR_EXP00_SAMPLE_ACCEPTANCE_OPTIMUM_2026-12-29.md) staged; no physical samples, complete argmax distinct.

Observed 52510005857 sample acceptance/optimum/coverage diagnostic; complete exact argmax distinct; no physical sample or heldout.

[Objective-only CPU single candidate](QGR_EXP00_CLASSICAL_SINGLE_CANDIDATE_2026-12-29.md) staged; quality audit after generation, no heldout.

Observed 52510582520 objective-only CPU single candidates, actual raw quality and candidate timing, not full accepted-task equivalence; no heldout/GPU/QPU.

[Exact greedy basin controls](QGR_EXP00_EXACT_GREEDY_BASINS_2026-12-29.md) staged; no actual sample/hardware comparison.

Observed 52511937758 exact greedy basins, 528 starts and 896 prior seed checks, eight nonglobal terminal masks; conditional restart quality not equivalent work.

[Constructive signed-tree comparator](QGR_EXP00_SIGNED_TREE_EXACT_2026-12-29.md) staged; structure-specific exact baseline, no heldout.

Observed 52512425147 actual three-tree exact CPU, four non-tree controls; structure-specific accepted output baseline, no GPU/QPU.

[Cycle-syndrome exact DP](QGR_EXP00_CYCLE_SYNDROME_DP_2026-12-29.md) staged; complexity cycle rank/output, no heldout/hardware.

Observed 52513186608 exact cycle-syndrome CPU comparator 7/7, actual states/timing, four invalid chord controls; no GPU/QPU or full EXP01.

[Separate synthetic cycle-rank scaling](QGR_EXP00_CYCLE_RANK_SCALING_2026-12-29.md) staged; no altered frozen data/heldout.

Observed actual 52513761130 separate synthetic rank scaling 8/8, state/output growth adverse, frozen split unchanged, no hardware.

[One exact witness DP](QGR_EXP00_SINGLE_WITNESS_SYNDROME_DP_2026-12-29.md) staged; not full argmax, no hardware comparison.

Observed 52514857125 actual 15 one-witness/full-output cases, separate output work, no hardware/heldout.

[Signed preference consistency](QGR_EXP00_SIGNED_CONSISTENCY_CONTROL_2026-12-29.md) staged; separate synthetic high-rank satisfiable/one flip conflict, frozen split unchanged.

Observed 52515372686 signed consistency 7 frozen train/validation and rank55 separate synthetic controls; workload classification rank+frustration/output, no holdout or hardware.

[Exact branch-bound](QGR_EXP00_BRANCH_BOUND_2026-12-29.md) actual CI52516424198 and [uniform clique](QGR_EXP00_CLIQUE_STRUCTURE_2026-12-29.md) actual CI52516751073 structural comparator. Observed actual 52516751073 uniform clique: 7 analytic witnesses, Gray independent 5 sizes, 5 structure defects refused. N64 rank1953 optimum3072, exact combinatorial multiplicity1832624140942590534, resident median584.457µs one witness/count only. High rank+frustration still not hardness, no heldout or hardware.

[Fixed nonuniform graph strata](QGR_EXP00_NONUNIFORM_STRATA_2026-12-29.md) actual CI52517739057, [output budget](QGR_EXP00_OUTPUT_RESOURCE_ADMISSION_2026-12-29.md) actual CI52518022903 exact representation arithmetic; no hardware, full EXP01 or heldout.

[Exact accepted output](QGR_EXP00_ACCEPTED_OUTPUT_VALIDATION_2026-12-29.md) actual52519526944 and [streamed output](QGR_EXP00_STREAMING_OUTPUT_2026-12-29.md) actual52519829912, count/digest and correct output mode distinct from actual memory or external sink. No heldout/hardware/full EXP01.

[Matched output file sink](QGR_EXP00_OUTPUT_SINK_RESOURCE_2026-12-29.md) actual52521135373 and [batch sizes](QGR_EXP00_SINK_BATCHING_2026-12-29.md) actual52521432289, host resource and verified fsync/readback, no full EXP01/paid QPU/heldout or native.

[Graph output visibility receipt](QGR_EXP00_ARTIFACT_RECEIPT_2026-12-29.md) actual52522803936 and [scoped reconciliation](QGR_EXP00_SCOPED_SINK_RECONCILIATION_2026-12-29.md) actual52523079566; host sync visibility not crash durability, no physical GPU/QPU or full EXP01.

[Graph path identity](QGR_EXP00_SINK_PATH_IDENTITY_2026-12-29.md) actual52524484105 and [bounded consumed-byte gate](QGR_EXP00_CONSUMED_BYTES_GATE_2026-12-29.md) actual52524778294; no physical peak or full EXP01/heldout.

[Indexed output chunk commitment](QGR_EXP00_INDEXED_CHUNK_COMMITMENT_2026-12-29.md) actual52526085472 and [private staged whole receipt](QGR_EXP00_CHUNK_STAGING_RECEIPT_2026-12-29.md) actual52526414121, host-only method, no peak/full EXP01/heldout/hardware.

[Independent manifest provenance](QGR_EXP00_MANIFEST_PROVENANCE_2026-12-29.md) actual52527816820 and [scoped resume](QGR_EXP00_SCOPED_CHECKPOINT_RESUME_2026-12-29.md) actual52528166237; host fixture only, no trusted production publisher, hardware, heldout or full EXP01.

[Resumed sync uncertainty](QGR_EXP00_RESUMED_PUBLICATION_SYNC_2026-12-29.md) actual52529570550 and [checkpoint freshness](QGR_EXP00_CHECKPOINT_FRESHNESS_BOUNDARY_2026-12-29.md) actual52529877626; no production trust/actual crash/physical or heldout/full EXP01.

[Independent checkpoint anchor](QGR_EXP00_INDEPENDENT_CHECKPOINT_ANCHOR_2026-12-29.md) actual52531744416 and [fresh attempt](QGR_EXP00_FAIL_CLOSED_FRESH_ATTEMPT_2026-12-29.md) actual52532090829; host fixture only, no protected head/authority or hardware/heldout/full EXP01.

[One-use challenge](QGR_EXP00_ONE_USE_CHALLENGE_2026-12-29.md) actual52533063198 and [sealed anchor capability](QGR_EXP00_SEALED_ANCHOR_CAPABILITY_2026-12-29.md) actual52533391278; actual host integrity versus current selector, no protected head/physical/full EXP01/heldout.

[Local selector IPC](QGR_EXP00_LOCAL_SELECTOR_CHALLENGE_2026-12-29.md) actual52534914918 and [corrected selector restart](QGR_EXP00_SELECTOR_RESTART_REVOCATION_2026-12-29.md) actual52535443510; no protected selector/authority/physical/full EXP01/heldout.

[Persistent selector ledger](QGR_EXP00_PERSISTENT_SELECTOR_LEDGER_2026-12-29.md) actual52536872176 and [separate final permit](QGR_EXP00_INDEPENDENT_FINAL_PERMIT_LEDGER_2026-12-29.md) actual52537229037; ordinary persistence not protected freshness, no QPU/GPU/heldout/full EXP01.

[Fail-closed capability](QGR_EXP00_PROTECTED_CAPABILITY_FAIL_CLOSED_2026-12-29.md) actual52538479391 and [read-only receipt](QGR_EXP00_READONLY_RECEIPT_EVIDENCE_2026-12-29.md) actual52538812756; audit evidence not authority, no protected native freshness/QPU/GPU/heldout/full EXP01.

[Actual host CG](QGR_EXP05_CG_SCALAR_VS_RESIDUAL_2026-12-29.md) actual52540280471 and [exact rational truncation](QGR_EXP05_CG_TRUNCATION_EXACT_CONTROL_2026-12-29.md) actual52540644359; scalar acceptance is not full residual/forward, strict inverse unchanged. No hardware/heldout/full EXP01.

[Exact manufactured error bound](QGR_EXP05_MANUFACTURED_EXACT_ERROR_BOUND_2026-12-29.md) actual52543888547 and [input precision ladder](QGR_EXP05_INPUT_PRECISION_LADDER_2026-12-29.md) actual52544243466, input fidelity vs solve precision distinction, strict frozen inverse unchanged.

[Fixed-grid RHS quantization](QGR_EXP05_RHS_FIXED_GRID_QUANTIZATION_2026-12-29.md) actual52545602776 and [ideal scaled RHS](QGR_EXP05_RHS_SCALED_QUANTIZATION_2026-12-29.md) actual52545942257, separate synthetic manufactured input representation sensitivity, no strict inverse/physical/heldout claim.

[Finite serialized scale](QGR_EXP05_SERIALIZED_SCALE_PRECISION_2026-12-29.md) actual52547898264 and [grouped finite payload](QGR_EXP05_GROUPED_SCALE_PAYLOAD_2026-12-29.md) actual52548296273, strict joint residual/forward unchanged; no QPU/GPU/full EXP01/heldout.

- 22:10 TH Research owner: Kanutsanan Pongpanna. [Grouped wire](QGR_EXP05_GROUPED_WIRE_CODEC_2026-12-29.md) actual52549355759; [Sparse grouped wire](QGR_EXP05_SPARSE_GROUP_WIRE_2026-12-29.md) actual52549627321. Observed actual52549627321 36 localized synthetic controls. Dipole group64 code8 strict passes wire208/336B vs global544/1056B (N512/1024); fractional two-region code8/32 all fail strict, code56 passes. Best tested fractional N512 group16 752B, N1024 group64 1168B vs global3616/7200B. QGR1 zero group rejects, QGR2 omits code bytes while retaining index and explicit zero scale; truncation/trailing reject. Shape dependence preserved, no general block compression or hardware advantage. Next independently predeclare sparse and dense mixed shapes and verify oracle/setup and trusted stream digest costs; all A–H and FND/EQN/BIO/FUS/FIN constraints unchanged, B–E/G/H physical evidence unknown.

- 22:20 TH Research owner: Kanutsanan Pongpanna. [Mixed wire](QGR_EXP05_MIXED_WIRE_PREPARATION_2026-12-29.md), [Indexed lookup](QGR_EXP05_WIRE_INDEX_LOOKUP_2026-12-29.md); Observed actual52551564774 12 indexed controls; four query values agree with decoded stream. Sparse group64 selected7B but full digest1040/2064B (N512/1024), setup+digest medians8346/14681ns; dense selected28B, global full digest3616/7200B, setup5270/7521ns. Unqueried tamper fails trusted digest while unaffected value still agrees; no universal optimization. Next predeclare signed mixed-shape task acceptance and independently budget trusted loading; all frozen A–H and FND/EQN/BIO/FUS/FIN constraints unchanged.

- 22:30 TH Research owner: Kanutsanan Pongpanna. [Actual new control](QGR_EXP05_AUTHENTICATED_TASK_BUDGET_2026-12-29.md). Observed actual52553630765 16 controls and 64 adverse gate assertions: code32 loaded but all strict joint fail; code56 passes. Mixed group64 full wire+manifest+tag1246/2271B vs global3823/7409B (N512/1024), dense global3827/7413B vs group64 3938/7651B. Actual load includes HMAC, manifest equality, digest and decode; scope mismatch/tamper/short/unknown denied. Public HMAC fixture only, not trusted owner signature. Next independently compare predeclared task fixture with externally pinned authoritative digest and full output receipt costs; strict gate and all A–H, FND/EQN/BIO/FUS/FIN constraints unchanged.

- 22:40 TH Research owner: Kanutsanan Pongpanna. [Full output receipt](QGR_EXP05_FULL_OUTPUT_RECEIPT_2026-12-29.md), [Scalar diagnostic](QGR_EXP05_SCALAR_QUERY_CONTRACT_2026-12-29.md); Observed actual52555457504 eight scalar controls direct Green row agrees exactly with full solver coordinate. Code32 N512 mixed scalar fails1.7508e-12, other three code32 scalar pass (prior full all fail); code56 all scalar pass. N1024 mixed code56 scalar arithmetic median2.212005ms vs full8.266119ms, scalar exchange2420B vs prior full10606B. This is different output scope; reused full-vector input manifest is not independent scalar authorization or an accepted scalar task receipt. Next predeclare distinct scalar task envelope and benchmark only matched output comparisons, strict inverse and all A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 22:50 TH Research owner: Kanutsanan Pongpanna. [Scoped scalar envelope](QGR_EXP05_SCOPED_SCALAR_ENVELOPE_2026-12-29.md), [Matched scalar sparse](QGR_EXP05_MATCHED_SCALAR_SPARSE_2026-12-29.md); Observed actual52557120154 four matched exact scalar controls. Mixed N512/1024 sparse prep+query405782/815629ns versus dense1089285/2179130ns; dense shape prep+query1540393/3094007ns versus dense1508647/3008610ns, an adverse overhead. Verified input load remains392692/666007ns mixed and1308420/2637550ns dense; three medians, no speed/quantum generalization. Next predeclare multiple authorized coordinate requests with independently bound receipt and amortized prep, preserve strict inverse and all A–H/FND/EQN/BIO/FUS/FIN gates.

- 23:00 TH Research owner: Kanutsanan Pongpanna. [Multiquery budget](QGR_EXP05_MULTIQUERY_BUDGET_2026-12-29.md), [Prefix query](QGR_EXP05_PREFIX_QUERY_CONTROL_2026-12-29.md); Observed actual52559446601 12 prefix exact controls. For N1024 mixed query1 prefix total3.412ms slower than direct2.205ms, query4/16 prefix3.427/3.448ms vs direct7.095/26.849ms. Dense N1024 query1 prefix6.340ms vs direct4.312ms; query4/16 prefix6.174/6.437ms vs direct11.204/39.092ms. Three medians, components summed not joint latency, all identical exact outputs. Next compare prefix against sparse/full within same single benchmark and actual bounded retained-memory setup; strict inverse and A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 23:10 TH Research owner: Kanutsanan Pongpanna. [End-to-end query routes](QGR_EXP05_END_TO_END_QUERY_ROUTES_2026-12-29.md), [Traced memory budget](QGR_EXP05_QUERY_MEMORY_BUDGET_2026-12-29.md); Observed actual52560854290 eight traced allocation cases. N1024 mixed16 direct46942B, sparse56158B, prefix273326B, full420560B; dense16 direct147814B, sparse178090B, prefix436350B, full580732B. Prefix fastest prior16 but higher traced peak; Python-only, input built before tracing, not native memory/RSS. Next predeclare explicit host memory-latency selection budget and compare matched task routes without physical claims; all strict inverse and A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 23:20 TH Research owner: Kanutsanan Pongpanna. [Pareto budget](QGR_EXP05_QUERY_PARETO_BUDGET_2026-12-29.md), [Streamed batch](QGR_EXP05_STREAMED_COORDINATE_BATCH_2026-12-29.md); Observed actual52562717192 four matched streamed/prefix cases. N1024 mixed1 stream1.839ms/44555B vs prefix3.469ms/271067B; mixed16 stream4.449ms/46102B vs prefix3.324ms/273326B. Dense1 stream3.842ms/145387B vs prefix5.935ms/434091B; dense16 stream7.692ms/147106B vs prefix5.952ms/436350B. Same receipt/output; stream lower traced peak but slower at16. Next include streaming in same measured Pareto comparison and predeclared strict exact response; all A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 23:30 TH Research owner: Kanutsanan Pongpanna. [Actual new control](QGR_EXP05_STREAM_PRESSURE_PARETO_2026-12-29.md). Observed actual52564782099 four strict matched 16-coordinate scenarios; Pareto prefix and stream each. Mixed cap524288 no retained prefix4.855ms/273382B; retained stream6.221ms/308239B vs prefix4.709ms/535527B exceeds. Dense no retained prefix8.233ms/436342B; retained stream10.618ms/409307B vs prefix8.249ms/698551B exceeds. Mixed cap131072 no pressure stream; under pressure none. Exact scalar errors mixed6.51e-17/dense6.46e-19 and identical receipt. Observed diagnostic caps only, not enforced memory. Next independently bound route selection and unknown capacity, strict inverse and all A–H/FND/EQN/BIO/FUS/FIN constraints unchanged.

- 23:40 TH Research owner: Kanutsanan Pongpanna. [Actual new control](QGR_EXP05_PAIRED_ROUTE_UNCERTAINTY_2026-12-29.md). Observed actual52566270006 four scenarios, seven alternating pairs each: prefix faster in all28 paired trials. Median stream-minus-prefix mixed0/retained1.760/1.808ms; dense0/retained2.550/2.802ms. Worst of three traced peaks under retained buffer prefix535527/698551B exceeds524288, stream308303/409307B fits. No pressure cap524288 prefix, retained cap stream; cap131072 under retained none. Strict errors6.51e-17/6.46e-19 same receipt. Finite observed samples not confidence or hard cap. Next distinct predeclared route admission and independently observed capacity constraints, strict inverse and all A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 23:50 TH Research owner: Kanutsanan Pongpanna. [Cap replication](QGR_EXP05_CAP_CHOICE_REPLICATION_2026-12-29.md), [New shape calibration](QGR_EXP05_CAP_MARGIN_SHAPE_CONTROL_2026-12-29.md); Observed actual52568439249 four distinct manufactured shape controls. Mixed-half no pressure stream79734B vs prefix328226B, retained341879/590347B; dense-nonperiodic no pressure147154/437614B and retained409299/699759B. Prior mixed quarter stream calibrated46158B no pressure, does not bound new mixed-half. Same strict scalar outputs, no advance admission by old shape calibration. Next predeclare separate admissibility envelope and independently observed capacity, all strict inverse and A–H/FND/EQN/BIO/FUS/FIN unchanged.

- 2026-12-30 00:00 ICT Research owner: Kanutsanan Pongpanna. [Actual new control](QGR_EXP05_SCOPED_CAP_ADMISSION_2026-12-30.md). Observed actual52569915332 four scenarios ×3 traces, all within predeclared R28 peak+8192B ceilings. Mixed0 46158<=54350B; mixed retained308303<=316495; dense0 147162<=155754; dense retained409307<=417499. 24 negative assertions altered bytes/index/shape/pressure or unknown/short cap deny before controlled execute. Strict scalar errors6.51e-17/6.46e-19. Generated scope digest not external calibration pin, no physical enforcement. Next archive explicit input digest and independent pin route, preserve strict inverse and A–H/FND/EQN/BIO/FUS/FIN gates.

- 2026-12-30 00:10 ICT Research owner: Kanutsanan Pongpanna. [Observed input pin](QGR_EXP05_INPUT_OBSERVATION_PIN_2026-12-30.md), [Independent admission](QGR_EXP05_INDEPENDENT_DIGEST_ADMISSION_2026-12-30.md); Observed actual52572115828 four independent pinned digest cases ×3 traces, wire/manifest literal matches all. Max mixed0 46334<=54350B, retained308303<=316495; dense0 147162<=155754, retained409307<=417499. 20 altered wire/manifest/short-unknown cap/pressure negatives denied. Strict errors6.51e-17/6.46e-19; no hard memory or external authority. Next explicit cap scope policy for independently observed new shapes, all strict inverse and A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 2026-12-30 00:20 ICT Research owner: Kanutsanan Pongpanna. [Archive pin provenance](QGR_EXP05_ARCHIVE_PIN_PROVENANCE_2026-12-30.md), [Archive gate cost](QGR_EXP05_ARCHIVE_GATE_COST_2026-12-30.md); Observed actual52574030466 four matched archive/literal gate route costs: exact3010B archive read each trial, mixed0 4.740/4.701ms, mixed retained4.737/4.682ms, dense0 8.171/8.050ms, dense retained8.086/8.041ms median archive/literal. Identical output and receipt; filesystem cache uncontrolled and no network timing, no trust-equivalence or QPU claim. Next predeclare changed scope or independent archive trust cost, all A–H/FND/EQN/BIO/FUS/FIN gates preserved.

- 2026-12-30 00:30 ICT Research owner: Kanutsanan Pongpanna. [Generic compression control](QGR_EXP05_WIRE_COMPRESSION_CONTROL_2026-12-30.md). Observed actual52575899810 six zlib1.3.1 controls and30 adverse assertions. Mixed wire2064B compresses175/159/157B levels1/6/9; dense7440B compresses254/217/214B. Existing manifest+tag included level9 transfer438/499B excludes new codec framing; expanded limits2064/7440B unchanged. Level9 actual encode63.995/82.142us and bounded decode+digest4.617/9.705us median, exact pinned bytes/output receipt. Unknown/short cap, trailing/truncated/wrong digest deny. No general compressor or physical advantage. Next actual canonical format framing and distinct compression shape variability; strict inverse and all A–H/FND/EQN/BIO/FUS/FIN unchanged.

- 2026-12-30 00:40 ICT Research owner: Kanutsanan Pongpanna. [Codec envelope](QGR_EXP05_CODEC_ENVELOPE_2026-12-30.md), [Chunked codec](QGR_EXP05_CHUNKED_CODEC_BUDGET_2026-12-30.md); Observed actual52577555127 six chunked controls +24 adverse assertions. Mixed128/512/2048 chunk counts17/5/2, modeled framed bytes1291/448/193; dense59/15/4,4757/1455/504B. Max per-chunk expanded128/512/2048; whole2064/7440 retained, exact digest/output receipt; short/missing/reordered deny. Framing cost modeled from actual compressed chunks, no serialized chunk header/native memory claim. Next actual framed stream parser and expanded sink cost; strict inverse and all A–H/FND/EQN/BIO/FUS/FIN unchanged.

- 2026-12-30 00:50 ICT Research owner: Kanutsanan Pongpanna. [Serialized chunk frame](QGR_EXP05_SERIALIZED_CHUNK_FRAME_2026-12-30.md), [Chunk sink](QGR_EXP05_CHUNK_SINK_STREAM_2026-12-30.md); Observed actual52579403350 six actual exclusive staged file controls+18 negatives. Mixed staged2064B and dense7440B; largest decoded chunk128/512/2048, same exact whole digest. Late malformed re-signed trailing removes owned stage, short cap deny, unowned collision preserved. Input frame retained; not full memory peak, no durability/native claim. Next actual strict receipt after file close and sync, separate storage budget. All A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 2026-12-30 01:00 ICT Research owner: Kanutsanan Pongpanna. [Staged wire consumption](QGR_EXP05_STAGED_WIRE_CONSUMPTION_2026-12-30.md). Observed actual52581233090 two actual staged file routes: mixed2064B and dense7440B wire fully consumed, largest parser read16B, 16 selected exact coordinates, receipt identical to prior reference. Short cap and altered staged byte denied; consuming parser no retained decoded vector, fixture still holds original wire and no measured total memory peak. Next actual bounded consumed-byte latency/traced allocation against full route; all strict inverse and A–H/FND/EQN/BIO/FUS/FIN unchanged.

- 2026-12-30 01:10 ICT Research owner: Kanutsanan Pongpanna. [Staged route benchmark](QGR_EXP05_STAGED_ROUTE_BENCHMARK_2026-12-30.md), [Staged weighted scan](QGR_EXP05_STAGED_WEIGHTED_SCAN_2026-12-30.md); Observed actual52582967621 two actual staged weighted scans: mixed2064B direct read14.205ms vs weighted5.107ms median, dense7440B direct56.568ms vs weighted8.329ms. Exact same output16 coordinates; saved16 prefix pairs, altered staged byte denies. Stage prebuilt, no total memory or performance advantage across hardware. Next matched end-to-end weighted staged route including sink and receipt, strict inverse/all A–H/FND/EQN/BIO/FUS/FIN constraints unchanged.

- 2026-12-30 01:20 ICT Research owner: Kanutsanan Pongpanna. [Weighted staged end-to-end](QGR_EXP05_WEIGHTED_STAGED_E2E_2026-12-30.md), [Staged exchange storage](QGR_EXP05_STAGED_EXCHANGE_STORAGE_2026-12-30.md); Observed actual52584821994 six retained storage cases. Mixed actual source1372+stage2064+output receipt367=3803B logical; dense4838+7440+367=12645B. Exact cap stages and writes result, short/unknown zero new stage/output bytes (source retained). Actual same st_dev, no physical capacity claim. Next jointly measure actual compressed/expanded storage and independent source lifetime. Strict inverse and all A–H/FND/EQN/BIO/FUS/FIN constraints unchanged.

- 2026-12-30 01:30 ICT Research owner: Kanutsanan Pongpanna. [Staged candidate budget](QGR_EXP05_STAGED_PUBLICATION_BUDGET_2026-12-30.md). Observed actual52586699852 six controls: mixed retained compressed+stage3436B, hardlink candidate path sum5500B but unique3436B; copy unique5500B, 1B short denies. Dense hardlink unique12278B vs path sum19718B; copy unique19718B, short denies. Exact candidate digest verified, no actual publication permission or physical allocation. Next stage mutation identity/link lifetime before permission; strict inverse and all A–H/FND/EQN/BIO/FUS/FIN gates unchanged.

- 2026-12-30 01:40 ICT Research owner: Kanutsanan Pongpanna. [Staged alias mutation](QGR_EXP05_STAGED_ALIAS_MUTATION_2026-12-30.md), [Alias open descriptor](QGR_EXP05_ALIAS_OPEN_DESCRIPTOR_2026-12-30.md); Observed actual52588339501 four controls: stage path unlink does not revoke retained writable descriptor. Subsequent descriptor write mutates hardlink candidate and consumed gate rejects; independent copy exact still accepts. No actual publication. Next independent sealed or protected capability if available, else fail closed; exact inverse and all A–H/FND/EQN/BIO/FUS/FIN constraints unchanged.

- 2026-12-30 01:50 ICT Research owner: Kanutsanan Pongpanna. [Sealed wire snapshot](QGR_EXP05_SEALED_WIRE_SNAPSHOT_2026-12-30.md), [Seal live map](QGR_EXP05_SEAL_LIVE_MAPPING_2026-12-30.md); Observed actual52590174788 two host controls: writable map forces strong seal EBUSY; transient mutation rejects consumed digest; restore, close map, seal mask15 and exact pinned consumption succeed. No protected selector or physical capability. Next actual read-only map vs writable access receipt; strict inverse and all A–H/FND/EQN/BIO/FUS/FIN constraints unchanged.
