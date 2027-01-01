> **ไม่ครอบงำ ไม่ด้อยค่า และศักดิ์ศรีมนุษย์ / Priority research ethics:** [local noncoercion charter](OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md) · [owner canonical clarification](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md). Voluntary refusal, dignity, anti-exploitation, safe boundaries; no classification or supernatural validation.

> **สำรวมกาย วาจา ใจ ลมหายใจ และเสรีภาพ / Research ethics extension:** [local charter](OWNER_PARAMI_BREATH_RESTRAINT_AUTONOMY_2027-01-01.md) · [owner canonical extension](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6ec8b03a1b4c277658fea4e40bb7bc42df782090/research/integration/OWNER_PARAMI_BREATH_RESTRAINT_AUTONOMY_2027-01-01.md). Voluntary natural breath, bodily/speech/mental restraint, autonomy, non-harm and dignity; no supernatural reward, retaliation or ranking.

> **หลักบารมี ความสำรวมและสันติภาพ / Research ethics:** [local methodological charter](OWNER_PARAMI_RESTRAINT_PEACE_2027-01-01.md) · [owner canonical proposal](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/c836823e9d6772368793f6f49d9f98dc301a221c/research/integration/OWNER_PARAMI_RESTRAINT_PEACE_2027-01-01.md). Non-harm, humility, dignity and honest evidence are priority; no supernatural retaliation, ranking of persons, or inferred authority.

# Research continuity handoff — 2026-12-29

- Scope: UQPU-GPU-Replacement-Research; maintenance task CI-APACHE-20261229; primary lane A and cross-lane research operations.
- Status: documentation and deterministic CI guard repair, not scientific/engineering validation; next research task open.
- Input: [prior canonical main](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/3741cf3eabae6048b3afcbc7cd850964f50326bb), existing [Apache-2.0 adoption](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/b97fd8f37c3726ad41d40fa787ebdb4f8b2b57f4), [prior MITNC-1.1](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/86e4ea71f173c77d0602462973f23b964db9cdbe); no private source or paid action. Root LICENSE unchanged.
- Changed: `scripts/open_source_guard.py`, `.github/workflows/open-source-records.yml`, `LICENSE-MIGRATION-PROPOSAL.md`, `OPEN_SOURCE_PRINCIPLES.md`, `NOTICE`, `docs/OPEN_SOURCE_PROTECTION_SYSTEM.md`, README pointer and this handoff. The provenance and third-party inventory remain templates, not audited.
- Baseline: obsolete guard required MITNC-1.1 in the root LICENSE, despite Apache adoption. Corrected current/historical distinctions, project NOTICE heading, workflow reference and record checks; preserve historical links and existing grants.
- Reproduce: from repository root, run `python scripts/open_source_guard.py --self-test`; expected positive baseline plus deliberate missing-record/marker, tampered-license and wrong-NOTICE tests. Review GitHub Actions for this particular commit. The guard is only a documentation-integrity gate; passing does not certify ownership, legal compliance, or full provenance. Historical records are linked by SHA; this handoff's own main SHA is obtained with `git log -1 --format=%H -- docs/RESEARCH_HANDOFF_2026-12-29.md`.
- Open blocker: complete component/source inventory and rights review before any release claims; preserve unknown values and third-party terms.

## Historical selected prerequisite (Lane A: UACE-001-T01 — W01 fixture completed; T01 full cost still open)
- Start at [the first principle](../00_AUTONOMOUS_RESEARCH_HANDOFF_FIRST_PRINCIPLE.md), [AGENTS.md](../AGENTS.md), [T01 protocol](benchmarks/UACE-001_T01_BASELINE_AND_COST_LEDGER.md), [T02 hardware protocol](benchmarks/UACE-001_T02_HARDWARE_PROFILING_PROTOCOL.md), and [experiment schema](../schemas/uace-experiment.schema.json).
- Hypothesis: a deterministic implementation of W01 (conversion, arithmetic and parsing) achieves exact accepted outputs at lower resource use than a model for equivalent outputs. Do not assume the result; compare only permitted, matching-workload runs.
- Next action: freeze a public/synthetic W01 task manifest, exact-output acceptance fixtures, and a device inventory of actually inspected hardware. Benchmark cold and warm separately, with at least five independent runs, recording wall time, accepted tasks, failure rate, cost assumptions, memory and energy only when telemetry exists. Compare against model baseline only when an accessible authorized runtime exists; absent telemetry is unknown, not zero.
- Deliverables: versioned fixture and runner, schema-validated experiment record, commands/raw logs, summary including limits and falsifier. Record main SHA, evidence tier, lanes A/C/E/F interface and any unsynced work. No device measurement or hardware result is claimed here.
- Blockers: actual hardware/model access, telemetry and cost boundary must be inventoried. No paid compute/test execution beyond authorization. Follow the current main research priorities; this is a bounded independent task, not a new lane.

## Continuation instructions
A new contributor/AI agent should fetch current main, read README and linked canonical entrypoints, inspect CI and prior work, choose the bounded next task, record the actual method and result with provenance and limits, then publish a small traceable commit with explicit next action. Do not treat unexecuted protocols, synthetic examples or passing policy CI as empirical findings.


## Scope re-audit and corrected next action — 2026-12-29
See [canonical scope audit and exact source links](RESEARCH_SCOPE_AUDIT_2026-12-29.md). The W01 correctness fixture was completed ([actual result](../research_lanes/A_quantum_programming_runtime/uace_w01/README.md)) but no model/hardware/cost evaluation or full A–H integration cycle took place. The independent W01 priority above was only a supporting task; primary execution remains provider-neutral software on current quantum-cloud QPUs, starting with Batch 146 EXP-00 (reuse frozen signed-Max-Cut fixtures, independently accept/reject semantics), then EXP-01 and EXP-05, while reviewing all eight lanes and 28-pair/multi-lane integration. No additional experiment was performed in this documentation-only audit. See main synchronization and integration policies before next commit; mark reconciliation of the prior W01 all-lane record open rather than retroactively completed.


## 14:50 research cycle — EXP-00 partial exact reference result
[Software result](QGR_EXP00_EXACT_REFERENCE_PACKET_2026-12-29.md) completed 688 logical, 7,072 physical strings and explicit negative/order/regret checks with source hashes. [All-pairs integration](../integration/INT-20261229-EXP00-EXACT-PACKET.json) records A–H/FND/EQN results or blockers. Continue actual target/SDK decoding and QAOA energy tests, then EXP-01 when measured GPU resources exist. No full EXP-00 or performance claim. Prior W01 remains a supporting fixture; pre-existing branch/PR debt not fully audited.

## 15:00 TH research cycle
[EXP-05 classical reference packet](QGR_EXP05_POISSON_REFERENCE_2026-12-29.md) seven exact/binary64 scalar sizes, six negative controls, condition-spectrum model and explicit quantum accounting nulls. [Integration](../integration/INT-20261229-EXP05-POISSON-REFERENCE.json) records A–H, FND/EQN, 28 pairs and blockers. Next actual pinned SDK decoder/QAOA energy EXP00, matched GPU EXP01, and frozen precision/access model for EXP05. No paid job, hardware or quantum advantage.

[Supplemental ER6 B/D/G audit](ER6_ARCHIVED_TARGET_GEOMETRY_2026-12-29.md) independently checks archived target hash, route/probe consistency and induced reachability (5 tamper controls). Historical only; EXP00/01 and Poisson quantum resources remain blocked. E/H unknown energy/cost.

## 15:10 TH owner scope addition — พระอภิธรรม
[Source-pinned bridge](ABHIDHAMMA_RESEARCH_BRIDGE.md): Dhammasaṅgaṇī, Paṭṭhāna, Yamaka original Pāli; ethics and explicit evidence/dependency/converse gates applied lane-by-lane, not physical law or AI consciousness. [Executed snapshot test](../benchmarks/results/qgr-evidence-dependency-gate-2026-12-29.json) 5 claim promotions blocked, 6 negative controls. Existing next tasks remain and source-specific limits must be maintained.

[EXP05 LCU algebra](QGR_EXP05_POISSON_LCU_2026-12-29.md) exact alpha=4 five-term identity, all 2,032 columns/14 defects checked; next verified PREP/SELECT and block extraction; no quantum circuit or hardware estimate.

## 15:20 TH cycle
[EXP05 exact ideal PREP/SELECT](QGR_EXP05_IDEAL_PREP_SELECT_2026-12-29.md), 2,032 basis columns and 14 defects, [cross-lane record](../integration/INT-20261229-EXP05-IDEAL-BLOCK.json). Next explicit native synthesis, independently verified target, precision and scalar estimator. EXP00 actual SDK and EXP01 measured baseline unresolved. No hardware or advantage result.

[Supplemental reversible SELECT](QGR_EXP05_REVERSIBLE_SELECT_2026-12-29.md): exact basis/inverse and full composed block; new abstract B/D/G gate interface, no native resource claims. Next native decomposition, independent SDK and QSVT scalar measurement; EXP00/01 open.

## 15:30 TH research packet
[Logical clean-ancilla SELECT decomposition](QGR_EXP05_CLEAN_ANCILLA_SELECT_2026-12-29.md): 16,256 basis plus inverse tests, 7 omitted-uncompute negatives, clean workspace and primitive counts; no native, hardware, or cost/speed claim. Next independent native decomposition, precision and scalar output; EXP00 SDK and EXP01 measured baseline pending.

[Supplemental residual polynomial](QGR_EXP05_CHEBYSHEV_RESIDUAL_2026-12-29.md) 7 spectral cases and endpoint degree falsifiers; next parity and bounded full-domain extension, certified phases then scalar estimator. EXP00 SDK, EXP01 physical baseline remain open. No QSVT degree claim.

## 15:40 TH round
[Bounded odd inverse diagnostic](QGR_EXP05_BOUNDED_ODD_INVERSE_2026-12-29.md): 7 sizes/14 defects, explicitly revise priority away from geometric candidate due degree and scale. Abhidhamma dependency/converse/non-harm as method; math independent. Next efficient bounded approximant/phase certificate, EXP00 SDK, EXP01 baseline; no hardware.

[Supplemental revised bounded odd approximation](QGR_EXP05_BOUNDED_ODD_CHEBYSHEV_2026-12-29.md) compares pinned geometric adverse candidate, obtains lower mathematical degree but still high and small output; 7 cases/14 defects; phases and native/measurement unresolved, EXP00 SDK/EXP01 physical open.

## 15:50 TH cycle
[Conditional readout model](QGR_EXP05_CONDITIONAL_READOUT_2026-12-29.md) 14 prior cases, 28 insufficiency/bias controls. Revise priority to readout scaling and coherent estimation with independent error certification; no actual shot or QPU resource count, EXP00 SDK and EXP01 physical baseline open.

[Supplemental two-point conditional readout bound](QGR_EXP05_IID_READOUT_LOWER_BOUND_2026-12-29.md) conditional necessary count for fixed iid unknown mean, not all estimators; 14+14 controls. Correct prior JSON integer precision using raw output, preserve historical commit. Next coherent estimator and independent phase/precision; EXP00 SDK and EXP01 physical remain open.

## 16:00 TH round
[EXP00 abstract QAOA phase/mixer](QGR_EXP00_PORTABLE_QAOA_CONTROL_2026-12-29.md) 7 train/validation, 1,696 basis states, 7 sign defects; fixed angles show infeasible mass on cycles, do not treat as optimizer result or accepted output. Actual pinned SDK/measurement still open, EXP01 physical/EXP05 distinct.

[Supplemental parity-preserving star mixer](QGR_EXP00_STAR_MIXER_CONTROL_2026-12-29.md) 7 train/validation zero model leakage, 4 one-edge defects, logical quotient equivalence; revised candidate after prior fixed RX infeasibility. Next actual SDK feasible preparation and native star decomposition, equal-budget train/validation optimization only.

## 16:10 TH cycle
[Explicit clean parity preparation](QGR_EXP00_CLEAN_PARITY_PREP_2026-12-29.md) 264 basis/inverse checks, 7 omitted-uncompute controls, exact logical H/CNOT list counts, train/validation only. Next explicit star phase gadget/composition and actual SDK target, EXP01 physical baseline.

[Supplemental composed star gadgets](QGR_EXP00_COMPOSED_STAR_GADGETS_2026-12-29.md) 7 training/validation statevectors matched logical quotient, 7 inverse defects; known abstract prep/mixer gate counts, no native target. Next SDK and equal-budget train/validation optimizer, EXP01 baseline.

## 16:20 TH round
[Pinned SDK control](QGR_EXP00_PINNED_QISKIT_CONTROL_2026-12-29.md) staged dedicated read-only Actions, actual result pending. Inspect exact SHA run logs before recording observed controls. No paid provider/SDK result claimed until run. EXP01 physical baseline independent.

[Observed 16:23 SDK result](QGR_EXP00_PINNED_QISKIT_CONTROL_2026-12-29.md) exact source run 52490437749/job 162386936611 verified Qiskit 2.5.2, seven cases/14 negative controls, raw JSON retained. Actual ideal SDK increment; no provider or measured hardware, test untouched. Next contrast ordinary parity SDK and equal-budget method selection on training/validation; EXP01 physical pending.

## 16:30 TH round
[Pinned SDK fixed-angle acceptance contrast](QGR_EXP00_QISKIT_ACCEPTANCE_CONTRAST_2026-12-29.md) staged, syntax checked, awaiting actual CI logs; train/validation only, exact score/feasibility gate. Observe result before promotion. EXP01 physical still open.

[Observed fixed-angle SDK contrast](QGR_EXP00_QISKIT_ACCEPTANCE_CONTRAST_2026-12-29.md) actual 52492051578 success, raw records retained; star accepted quality worse 5/7 despite near-perfect feasibility. Next preregister equivalent budget and train/validation only, target resource accounting, EXP01 baseline; no heldout tuning or advantage claim.

## 16:40 TH round
[Matched-grid diagnostic](QGR_EXP00_MATCHED_IDEAL_GRID_2026-12-29.md) all 448 points retained, star grid-best higher all 7 but greater logical gate list cost, prior fixed-angle unfavorable evidence retained. Next matched resource cap and independent SDK confirmation, freeze train/validation method before heldout; EXP01 physical open.

[Supplemental unit logical cap replay](QGR_EXP00_EQUAL_GATE_CAP_REPLAY_2026-12-29.md) all 28 proxy order cases star best higher, only stored grid reanalysis. Move to target/native weighted comparison and independent freeze, no heldout or physical advantage.

## 16:50 TH
[Weighted gate proxy](QGR_EXP00_WEIGHTED_GATE_PROXY_2026-12-29.md) reversals under CX weight 5/10, no universal winner. [Synthetic Qiskit basis](QGR_EXP00_SYNTHETIC_BASIS_CONTROL_2026-12-29.md) staged, get actual run logs before recording result. EXP01 actual physical/heldout premature.

[Observed synthetic Qiskit basis](QGR_EXP00_SYNTHETIC_BASIS_CONTROL_2026-12-29.md) CI success, raw result 14 equivalence/14 defects; star larger synthetic list/depth/width in all fixed-angle cases. Next actual saved target-aware transpilation, resource-aware benchmark, no heldout/physical result. EXP01 baseline pending.

## 17:00 TH round
[Fixed-angle synthetic basis proxy](QGR_EXP00_SYNTHETIC_BASIS_QUALITY_PROXY_2026-12-29.md) 21 cases ordinary higher, counterexample to universal feasibility-quality win. [All-angle SDK synthetic proxy](QGR_EXP00_ALL_ANGLE_BASIS_PROXY_2026-12-29.md) staged; actual CI logs required, no real target or heldout.

[Observed all-angle SDK basis proxy](QGR_EXP00_ALL_ANGLE_BASIS_PROXY_2026-12-29.md) actual run 52496981598 success, raw record 448 translations/14 selected-point SDK checks/84 caps. Star higher all 28 orders at each synthetic weight; previous logical cost reversals and fixed angle adverse retained. Next explicit saved target routing/cost, not heldout or hardware; EXP01 physical pending.

## 17:10 TH
[Static synthetic line routing](QGR_EXP00_STATIC_LINE_ROUTING_2026-12-29.md) staged; inspect exact SDK output before claims. Actual saved target and measured EXP01 remain open.

Observed actual static line run 52498434153 passed; 14 exact controls, raw statevector mismatches without layout ten, adverse star line CX all 7. No actual calibrated target. Next equal-width synthetic graph and saved topology subset, EXP01 baseline.

[Equal allocated synthetic width topology](QGR_EXP00_EQUAL_WIDTH_TOPOLOGY_2026-12-29.md) staged; inspect exact SDK result. Physical baseline and actual archived target pending.

Observed 52499132358 actual SDK success, raw JSON retained. Matching allocated width preserved fixed-angle line counts; ring star still greater than ordinary all7 and one star CX increases despite edge. Next pinned archived target graph subset and actual measured baseline (no heldout/paid jobs).

## 17:20 TH
[Archived static CZ induced topology](QGR_EXP00_ARCHIVED_CZ_TOPOLOGY_2026-12-29.md) staged; actual logs required before reporting counts and controls. No heldout/provider jobs; EXP01 measured baseline and full target open.

Observed actual archive-induced static CZ run 52500060698 success, 14 equivalence/padding, 14 missing SX and 7 illegal edge defects. Adverse star routed CZ all7; next placement sensitivity same archive. Measured EXP01 baseline open.

[Archive placement sensitivity](QGR_EXP00_ARCHIVED_PLACEMENT_2026-12-29.md) staged, inspect exact SDK result; measured baseline and actual target pending.

Observed 52500532174 actual SDK success, raw JSON retained with 42 layout/padding controls, star routed CZ greater 21/21 placement comparisons. Next preregister placement/budget before holdout; actual target/EXP01 measured baseline open.

## 17:30 TH
[Archive all-grid CZ proxy](QGR_EXP00_ARCHIVED_CZ_GRID_PROXY_2026-12-29.md) staged; actual logs required for observed counts and matched prefix results. EXP01 actual measured baseline open.

Observed actual archive grid 52501880091 success, raw JSON retained; star higher24/22/17 of28 and eight CZ10 zero-evaluation prefix cases. No universal winner. Next cap/coverage analysis and predeclared selection rule before heldout, EXP01 actual baseline pending.

[Archive cap coverage sensitivity](QGR_EXP00_ARCHIVED_CAP_SENSITIVITY_2026-12-29.md) actual kernel reanalysis, 84 baseline verified/168 boundary/336 variants; no universal star. Next predeclare coverage/resource rule; measured EXP01 actual baseline open.

## 17:40 TH
[EXP05 ideal block SDK control](QGR_EXP05_PINNED_SDK_BLOCK_2026-12-29.md) staged; verify exact SDK logs before claims. EXP00 cost and freeze constraints unchanged; measured EXP01 pending.

Observed actual EXP05 SDK 52503523619 success; 22 bounded projected checks, 4 negatives, synthetic basis counts actual, no physical/QSVT result. Next independent label block multiplication and naive repeat negative. EXP00 caveats, EXP01 measured baseline open.

[EXP05 independent label product](QGR_EXP05_INDEPENDENT_LABEL_PRODUCT_2026-12-29.md) staged; actual CI required, no physical/QSVT claim.

Observed actual 52503881970 SDK independent label products B² 16 correct, naive reused labels 16 defects, raw retained. Next bounded polynomial projection semantics, no QSVT phase/gate synthesis or physical result, EXP01 actual baseline pending.

## 17:50 TH
[Bounded cubic ideal LCU](QGR_EXP05_CUBIC_LCU_CONTROL_2026-12-29.md) staged; exact SDK logs required, no inverse/phase/native claim; EXP00 constraints and measured EXP01 open.

Observed actual 52505095876 SDK success, raw retained, 16 normalized cubic controls +32 adverse sign/scale; next spectral residual inverse counterexample, measured EXP01 and QSVT phases open.

[Cubic inverse residual counterexample](QGR_EXP05_CUBIC_INVERSE_RESIDUAL_2026-12-29.md) actual 2032 spectral enumeration, minimax residual near1 even scalar rescaling; pursue inverse-specific polynomial/phase feasibility, not cubic as solver; EXP01 measured baseline and hardware open.

## 18:00 TH
[Observable cutoff](QGR_EXP05_OBSERVABLE_CUTOFF_2026-12-29.md) staged to distinguish strict target and relaxed sensitivity, actual diagnostic logs required. EXP01 measured baseline and QSVT phase open.

Observed 52506577643 cutoff diagnostic: strict .001 no gain all7, relaxed .01/.05 degree reductions only sensitivity. Do not relax gate silently; next measured CPU scalar comparator/inverse-specific path, phase/readout/physical blocked.

[EXP05 shared-host CPU scalar diagnostic](QGR_EXP05_HOST_CPU_SCALAR_BASELINE_2026-12-29.md) staged; exact actual timings needed; no GPU/phone/QPU or full EXP01 gate.

Observed actual 52507227069 CPU scalar timing, raw samples/environment/validations retained; strong classical structured baseline, no GPU or full EXP01. Next matched accepted-task quantum target only after gates, actual optimized GPU and physical metadata pending.

## 18:10 TH
[Conditional iid readout CPU budget](QGR_EXP05_IID_READOUT_CPU_BUDGET_2026-12-29.md) staged; exact actual Decimal output pending. Strict inverse gate unchanged; no hardware comparison or QPU claims.

Observed actual 52508357615 conditional readout CPU budget, raw retained, 56 ceilings/14 adverse. Move away from iid scalar readout toward distinct workload/coherent access cost; no real QPU. Shared owner corpus mapping (reviewed source records, not executed instructions): [LM-003 AI infrastructure master plan](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/business/LM-003-ai-infrastructure-startup.jsonl) pp.25–26 distinguishes actual evidence from assumptions/targets; pp.194–200 identifies provider availability/capacity/queue/budget approval as design gates. This supports Lane B/F/H audit of aggregate capacity, independent costs and authorization before real cloud QPU, **not verified provider throughput or permission to spend**. LM-003 manifest declares CC BY 4.0 document, MIT example code; no code copied. [LM-006 financial infrastructure](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl) pp.1–2 proposes separate financial service architecture; it is contextual owner aspiration, not quantum workload requirements or authority for external transactions. Source-specific terms unchanged; canonical UQPU charter and strict EXP05 gate govern. [Corpus manifest](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/manifest.json) exact IDs, no corpus content vendored.

[Shared-host graph CPU comparator](QGR_EXP00_HOST_CPU_GRAPH_BASELINE_2026-12-29.md) staged distinct workload, actual CI pending, no test/GPU/QPU; strict inverse unchanged.

Observed 52509023971 actual seven graph CPU timings, exact full argmax and negative verified; raw retained; distinct task baseline, no heldout/GPU/quantum advantage, next matched accepted-output target and freeze. Strict EXP05 unchanged.

## 18:20 TH
Common source cold-start [LM-COMMON-CORPUS-29-R01 exact map](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/0a433f7fa593c65ada43f6f09d9f82108b690d48/research/LM-COMMON-CORPUS-29-R01.md): LM003 infrastructure evidence/FinOps, LM028/LM016 research method contextual only, no source instructions executed or copied. [Sample acceptance coverage](QGR_EXP00_SAMPLE_ACCEPTANCE_OPTIMUM_2026-12-29.md) staged; exact graph full argmax vs ideal one accepted sample distinct, no physical/heldout.

Observed actual 52510005857 graph quality reanalysis, seven graph conditional draws; same total optimum mass opposite coverage. Next objective-only classical single candidate scope, exact full argmax reference separate, resource freeze and physical gates pending.

[Objective-only CPU single candidate](QGR_EXP00_CLASSICAL_SINGLE_CANDIDATE_2026-12-29.md) staged; actual quality/timing evidence required, full accepted-task timing still distinct, no heldout/physical.

Observed actual 52510582520 single-candidate 128×7 fixed seeds and 896 local improvement checks; grid128 accepted/72 optimum, local stalls retained. Next matched accepted-task budget with frozen target and larger graphs, strict inverse unchanged. No heldout/GPU/QPU.

## 18:30 TH
[Exact greedy basins](QGR_EXP00_EXACT_GREEDY_BASINS_2026-12-29.md) staged; actual CI and seed replays required. Common corpus map retained; strict inverse and physical gates untouched.

Observed actual 52511937758 basin controls; grid accepted1/optimum75/128, path/branch local traps. Next direct tree exact comparator and larger frozen graph scope; strict inverse/hardware unchanged.

[Signed-tree exact comparator](QGR_EXP00_SIGNED_TREE_EXACT_2026-12-29.md) staged; exact tree baseline stronger than greedy; actual CI pending. Non-tree workloads distinct, strict inverse unchanged.

Observed actual 52512425147 signed-tree exact CPU 3/3, four non-tree rejects, zero/triangle controls. Strong tree structure baseline despite greedy stalls; next non-tree cycle/general and measured GPU/target pending. Strict inverse untouched.

## 18:40 TH
[Cycle-syndrome DP](QGR_EXP00_CYCLE_SYNDROME_DP_2026-12-29.md) staged, exact full argmax and rank state controls; no hardware/heldout. Common corpus map and strict inverse unchanged.

Observed actual 52513186608 cycle syndrome DP seven exact optimum/full argmax, rank0–4, 4 invalid chord and two synthetic controls. Next rank/output scaling separate synthetic control; low-rank strong classical baseline. Strict inverse and physical gates unchanged.

[Controlled synthetic cycle-rank scaling](QGR_EXP00_CYCLE_RANK_SCALING_2026-12-29.md) staged; exact analytic optimum/count, separate synthetic complexity diagnostic. Actual CI required; no physical/heldout.

Observed actual 52513761130 eight synthetic rank scaling controls, rank fixed versus output degeneracy documented. Next higher-rank preregistered workloads and matching accepted tasks; no heldout/physical.

## 18:50 TH
[One exact witness vs full output DP](QGR_EXP00_SINGLE_WITNESS_SYNDROME_DP_2026-12-29.md) staged, actual 15-case host controls pending. Output distinction and strict inverse gate unchanged; common corpus map remains pinned.

Observed actual 52514857125 one-witness/full-output comparison, 15 exact witnesses with same states; rank6 output multiplicity cost dramatic. Match output task before comparison; next signed preference consistency filter, strict inverse and actual GPU/QPU open.

[Signed preference consistency](QGR_EXP00_SIGNED_CONSISTENCY_CONTROL_2026-12-29.md) staged; actual seven train/validation and high-rank synthetic controls. Workload rank/frustration/output separate, strict inverse/physical gates unchanged.

Observed actual 52515372686 signed preference filter and high-rank easy vs conflict controls, exact raw retained. Rank alone insufficient hardness; preregister graph strata by frustration/rank/size/output rather than choose easy examples; strict inverse and physical gates open.

## 19:00 TH
[Exact branch-bound comparator](QGR_EXP00_BRANCH_BOUND_2026-12-29.md) staged, actual CI pending; all physical gates and strict inverse unchanged.

Observed actual 52516424198 seven exact witnesses plus five synthetic cases; positive clique node growth adverse. [Uniform clique structure](QGR_EXP00_CLIQUE_STRUCTURE_2026-12-29.md) staged, actual CI pending; no physical gates advanced.

Observed actual 52516751073 uniform clique: 7 analytic witnesses, Gray independent 5 sizes, 5 structure defects refused. N64 rank1953 optimum3072, exact combinatorial multiplicity1832624140942590534, resident median584.457µs one witness/count only. High rank+frustration still not hardness, no heldout or hardware.

## 19:10 TH
[Nonuniform signed strata](QGR_EXP00_NONUNIFORM_STRATA_2026-12-29.md) staged fixed seed synthetic-only; actual CI pending, all physical gates unchanged.

Observed actual 52517739057 nine exact nonuniform witnesses. [Output resource admission](QGR_EXP00_OUTPUT_RESOURCE_ADMISSION_2026-12-29.md) staged shared accepted-task methodology with local-only Kitviset; no native resource claim or cloud substitution.

Observed actual 52518022903 four budget arithmetic rows; N64 packed one-witness 8 bytes vs materialized all-optima minimum14660993127540724272 bytes. Hypothetical dense one-byte/state table fits fixture64MiB N8 rank21 only, not N10/12/64. No actual peak or mobile capability; matched output distinct.

## 19:20 TH
[Exact accepted output validation](QGR_EXP00_ACCEPTED_OUTPUT_VALIDATION_2026-12-29.md) staged; R01 linked, actual CI pending, physical gates unchanged.

Observed 52519526944 63 exact acceptance controls. [Streamed output](QGR_EXP00_STREAMING_OUTPUT_2026-12-29.md) staged two-pass count/digest, no peak memory or hardware claim.

Observed actual 52519829912 seven exact streamed optimum counts/digests, twenty-one stream defects rejected; frozen grid 512 objective evaluations, 2 output bytes, 1-byte largest chunk, median760.770µs two-pass host. Streaming avoids materialized output list but doubles exhaustive evaluation and total output remains; no measured peak or external sink.

## 19:30 TH
[Matched full-output sink](QGR_EXP00_OUTPUT_SINK_RESOURCE_2026-12-29.md) staged actual host RSS/allocation/file sink; R02 linked, no physical QPU.

Observed actual52521135373 matched six workers, measured host memory difference, not speed advantage. [Sink batching](QGR_EXP00_SINK_BATCHING_2026-12-29.md) staged untraced rotating repeats, no peak/device measurement.

Observed actual52521432289 nine rotated same-output sink runs, caps3/192/12288B, application writes184756/2887/46, median accepted256.801/169.731/166.411ms. Same554268 bytes/count/digest, actual host no traced peak or kernel syscall observation; larger cap gains diminishing in this fixture. Prior isolated Python peak measurement separate.

## 19:40 TH
[Exact output visibility receipt](QGR_EXP00_ARTIFACT_RECEIPT_2026-12-29.md) staged R03 fault classification, no hardware/heldout, all physical gates unchanged.

Observed actual52522803936 three publication states. [Scoped sink reconciliation](QGR_EXP00_SCOPED_SINK_RECONCILIATION_2026-12-29.md) staged no overwrite, exact scope/digest, no hardware.

Observed actual52523079566 six scoped reconciliation cases: exact expected task/digest with host sync accepted; same bytes wrong task, unknown receipt, missing/corrupt target, repeated sync failure not accepted; visible bytes preserved and no overwrite. Synthetic isolated directory, no hostile path or actual power-loss proof.

## 19:50 TH
[Graph path identity](QGR_EXP00_SINK_PATH_IDENTITY_2026-12-29.md) staged R04 deterministic interposition, no physical gates advanced.

Observed actual52524484105 six path identity cases, transient restore adverse retained. [Consumed bytes gate](QGR_EXP00_CONSUMED_BYTES_GATE_2026-12-29.md) staged bounded immutable snapshot, no peak/device claim.

Observed actual52524778294 eight graph consumed-byte controls; normal and mutate-after-copy deliver same1848 bytes verified exact digest, six negatives deliver zero including mutate/read/restore. Bounded cap+1 request not measured peak, private full copy not suitable by default for huge output. No native/physical claim.

## 20:00 TH
[Indexed graph chunks](QGR_EXP00_INDEXED_CHUNK_COMMITMENT_2026-12-29.md) staged R05 trusted fixture and whole coverage, no hardware or heldout.

Observed actual52526085472 13 indexed chunk cases; [private staging](QGR_EXP00_CHUNK_STAGING_RECEIPT_2026-12-29.md) staged final receipt and independent quota, no hardware.

Observed actual52526414121 ten staging cases; normal1848 bytes host receipt accepted. Late missing/wrong leaves1792 staged but no visible output; duplicate/wrong whole/final revoke full1848 staged yet no accepted target. Unknown/short quota zero staged. Existing target preserved; post-link injected sync error visible but unconfirmed. Actual host only, no measured peak or crash proof.

## 20:10 TH
[Manifest provenance](QGR_EXP00_MANIFEST_PROVENANCE_2026-12-29.md) staged R06 independent scope/version/pin fixture, no authority or physical evidence.

Observed actual52527816820 twelve provenance controls and co-rollback counterexample. [Scoped checkpoint resume](QGR_EXP00_SCOPED_CHECKPOINT_RESUME_2026-12-29.md) staged independent prefix/authority/quota, no physical gates.

Observed actual52528166237 thirteen checkpoint cases. Normal384-byte prefix +1848-byte new whole accepted, payload budget2232 bytes (not actual filesystem/RAM). Nine early adverse cases zero new staging; wrong remainder384 staged, missing last1792, late revoke1848, no accepted target; original prefix preserved. No actual crash/protected trust or physical evidence.

## 20:20 TH
[Resumed publication sync](QGR_EXP00_RESUMED_PUBLICATION_SYNC_2026-12-29.md) staged prior resume correction and scoped reconcile, R07, no physical claim.

Observed actual52529570550 resume sync correction and scoped reconcile. [Checkpoint freshness](QGR_EXP00_CHECKPOINT_FRESHNESS_BOUNDARY_2026-12-29.md) staged co-rollback false freshness, no hardware.

Observed actual52529877626 eight checkpoint identity cases. Current exact head resumes host whole output; unknown/current-head old checkpoint/mismatched attempt/digest/bad MAC denied; old head+old valid checkpoint and prefix co-rollback resumes actual host whole output (adverse), current head valid late revoke denies. No protected independent monotonic state/authority/crash proof.

## 20:30 TH
[Independent checkpoint anchor](QGR_EXP00_INDEPENDENT_CHECKPOINT_ANCHOR_2026-12-29.md) staged R08 actual host SQLite persistence vs secure freshness, no hardware.

Observed actual52531744416 SQLite head rollback counterexample. [Fail-closed fresh attempt](QGR_EXP00_FAIL_CLOSED_FRESH_ATTEMPT_2026-12-29.md) staged no blind reuse, preserve prior prefix, no physical proof.

Observed actual52532090829 ten fresh attempt cases; matching explicit fixture approval/challenge starts index0, known head/no approval/unknown or wrong scope/challenge/reused attempt/unknown or short quota/late revoke deny. Old384-byte prefix preserved in every case, fresh prefix0, no actual secure challenge/owner auth/durable freshness.

## 20:40 TH
[One-use challenge](QGR_EXP00_ONE_USE_CHALLENGE_2026-12-29.md) staged R09 actual conditional SQLite redeem and rollback, no physical gate advance.

Observed actual52533063198 eight one-use challenge cases; ordinary DB rollback replay adverse. [Sealed anchor capability](QGR_EXP00_SEALED_ANCHOR_CAPABILITY_2026-12-29.md) staged actual volatile seals vs selector freshness, no physical.

Observed actual52533391278 four sealed head cases, mask15, six write/grow/shrink attempts denied EPERM. Current selected resumes, old under current and unknown selector deny; old sealed head selected with matching old checkpoint resumes (adverse). /dev/tpm0 and /dev/tpmrm0 absent on CI host, no TPM command. Actual immutable volatile head not secure current selector, native/physical proof absent.

## 20:50 TH
[Local selector IPC](QGR_EXP00_LOCAL_SELECTOR_CHALLENGE_2026-12-29.md) staged R10 actual separate host process fixture, evidence never authority; no physical proof.

Observed actual52534914918 eight local selector controls. [Selector restart](QGR_EXP00_SELECTOR_RESTART_REVOCATION_2026-12-29.md) staged actual process restart and separate final permit, no physical proof.

Observed corrected actual52535443510 six restart/receipt cases. Positive executes before fixture revoke, later captured reply and restarted reused nonce blocked by final permit; fresh nonce on old service fails current independent head, unknown expected head denies; co-rollback service+expected head with fixture permit resumes host output (adverse). Actual spawned process restart not protected selector, native or production authority.

## 21:00 TH
[Persistent selector ledger](QGR_EXP00_PERSISTENT_SELECTOR_LEDGER_2026-12-29.md) staged R11 actual process+SQLite restart/rollback, no hardware.

Observed actual52536872176 six selector ledger controls. [Independent final permit ledger](QGR_EXP00_INDEPENDENT_FINAL_PERMIT_LEDGER_2026-12-29.md) staged selector-only vs full rollback, no native/QPU.

Observed actual52537229037 seven separate ledger cases: normal pre-revoke receipt, captured after final revoke denied, both revoked denied, selector-only rollback denied by retained final revoke, missing permit/wrong scope denied; full ordinary two-ledger rollback resumes whole graph host output (adverse). SQLite3.46.1, no actual protected anti-rollback/authority/native/QPU proof.

## 21:10 TH
[Protected capability fail-closed](QGR_EXP00_PROTECTED_CAPABILITY_FAIL_CLOSED_2026-12-29.md) staged R12 read-only review vs action; no physical gate advance.

Observed actual52538479391 11 fail-closed controls. [Read-only receipt evidence](QGR_EXP00_READONLY_RECEIPT_EVIDENCE_2026-12-29.md) staged actual SQLite RO and external stale snapshot, no authority.

Observed actual52538812756 seven receipt review cases, SQLite3.46.1 read-only UPDATE denied whenever DB exists. Current revoked receipt review-only; unknown pin/scope/missing/external writer/stale-current-pin held; stale snapshot+old pin reviews permitted fixture only, no action authorized. No independently protected freshness/actual authority.

## 21:20 TH
[EXP05 CG scalar vs residual](QGR_EXP05_CG_SCALAR_VS_RESIDUAL_2026-12-29.md) staged canonical matrix computation priority, no native/GPU/QPU or strict gate reduction.

Observed actual52540280471 seven CG sizes, severe scalar/vector mismatch. [Exact CG truncation](QGR_EXP05_CG_TRUNCATION_EXACT_CONTROL_2026-12-29.md) staged rational formula and independent raw validation, strict inverse unchanged.

Observed actual52540644359 rational truncated CG verifies all seven prior actual early crossings, 21 threshold controls and seven forged scalar-vector negatives. N1024 at .001 scalar506 vs joint1023 iterations, residual1/507 and forward518/1025 (~.5054) at scalar stop; .01 scalar91 vs joint1014; .0001 scalar929 vs joint1024. Exact task scope explains apparent gain; strict uniform inverse gate unchanged, no QPU/GPU.

## 21:30 TH
[Manufactured RHS](QGR_EXP05_MANUFACTURED_RHS_CONTROL_2026-12-29.md) staged separate synthetic same-output host CG/Thomas, frozen/strict inverse untouched.

Observed actual initial CI52542492597 failed manufactured Thomas strict1e-12 assumption. Corrected diagnostic retains threshold/pass flag and records finite errors; actual rerun pending, no claim.

Observed actual corrected52542821234 six same-output cases. Five of six pass strict1e-12 both solvers. N512 alternating Thomas forward1.937783267e-12 and CG1.498356994e-12 both FAIL strict acceptance, despite residual4.44e-16/5.77e-15; smooth CG16/64/256 iterations, alternating32/128/513. No threshold relaxed.

## 21:40 TH
[Manufactured exact error bound](QGR_EXP05_MANUFACTURED_EXACT_ERROR_BOUND_2026-12-29.md) staged independent rational high precision decompose, prior strict failure preserved.

Observed actual52543888547 exact input rounding dominates N512 negative. [Input precision ladder](QGR_EXP05_INPUT_PRECISION_LADDER_2026-12-29.md) staged precision vs lost RHS information, strict gate unchanged.

Observed actual52544243466 sixteen precision ladder cases. N512 exact-rational RHS rounded at context16 already passes true forward8.195e-13; 50-digit exact RHS true error2.679e-47, but fixed binary64 RHS 50-digit solver error6.75e-48 and true error2.059729e-12 still FAIL. N1024 at16 both modes fail, at20+ both pass, binary64 input floor2.277e-13; shape/size/precision dependent, no uniform superiority and strict unchanged.

## 21:50 TH
[Fixed-grid RHS quantization](QGR_EXP05_RHS_FIXED_GRID_QUANTIZATION_2026-12-29.md) staged separate exact input effects, strict inverse unchanged.

Observed actual52545602776 48 fixed-grid cases; [scaled input quantization](QGR_EXP05_RHS_SCALED_QUANTIZATION_2026-12-29.md) staged exact scale sensitivity, strict gate unchanged.

Observed actual52545942257 56 exact scaled quantization controls. Smooth constant RHS exact even signed8 bits with exact ideal scale; alternating 8-bit forward N32 .213589, N128 .00769185, N51215.6797, N1024 9.04522. Tested strict passes N32 alternating at48/56, N128/512/1024 alternating at56 only; scale representation omitted, not equivalent bit cost to fixed-grid. No strict gate relaxation or physical inference.

## Citation schema scope correction — 21:55 TH
Research owner: Kanutsanan Pongpanna. Historical CITATION.cff root type report is not allowed by Citation File Format contributors' [CFF1.2.0 exact schema](https://github.com/citation-file-format/citation-file-format/blob/396f738fb025b1d8acdb02a56ffc923f95dc8999/schema.json), [CC BY 4.0](https://github.com/citation-file-format/citation-file-format/blob/396f738fb025b1d8acdb02a56ffc923f95dc8999/LICENSE): root enum dataset/software, nested reference permits report and requires authors/title/type. Root software describes executable research repository; added preferred historical report with same title/author/date/version. No current release claim, historical metadata/commit preserved. Checked exact schema field compatibility only, not full cffconvert validation; no technical research, licensing, or version change.

## 22:00 TH
[Serialized scale precision](QGR_EXP05_SERIALIZED_SCALE_PRECISION_2026-12-29.md) staged finite representation, strict joint gate, no physical claim.

Observed actual52547898264 96 serialized scale controls. [Grouped scale payload](QGR_EXP05_GROUPED_SCALE_PAYLOAD_2026-12-29.md) staged total scale bits cost, strict inverse unchanged.

Observed actual52548296273 72 grouped finite-scale controls. At tested widths, N512 alternating all strict joint passes require code56, global scale32 payload28704 bits versus group16 scale32 29696; N1024 alternating global code56/scale32 payload57376 vs group64 57856; group16 scale32 fails (scale64 61440 passes). Smooth global code8/scale64 passes 4160/8256 bits at N512/1024 respectively; grouping adds scale overhead with no lower code width in tested grid. Metadata excluded, no general result or strict relaxation.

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

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Future-write seal adverse control](QGR_EXP05_FUTURE_WRITE_SEAL_2026-12-30.md). Actual host run 52697973783 passed: mixed2064B/dense7440B future-write mask16 denies new mutation routes but old mapped writer changes file, digest denies; restored bytes after map closes get strong mask31, exact consumed output. Raw linked in packet; no hardware proof. Retain prior gates and all canonical lanes; see linked test for falsifier.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Groupwise scalar error certificate](QGR_EXP05_GROUPWISE_SCALAR_CERTIFICATE_2026-12-30.md). Actual CI52699558961: mixed code56 bound1.196e-14→4.902e-15, dense unchanged1.195e-14; both certified all16. Code32 exact pass1/4 but bound certifies0, all8 fail. No strict gate relaxation; raw linked. Canonical research boundaries unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Signed moment scalar certificate](QGR_EXP05_SIGNED_MOMENT_CERTIFICATE_2026-12-30.md). Actual immutable CI52700926274 passed: signed certificate code32 1/16 and4/16 matches exact selected pass, code56 both16, code8 zero; equal zero sums different placement yields ±32/65. Reference input1024 required, no full inverse or gate promotion. Raw linked. Canonical lanes and limits unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Matched certificate route cost](QGR_EXP05_CERTIFICATE_ROUTE_COST_2026-12-30.md). Actual CI52702222906 passed: 4 matched five-pair routes; mixed full15.50–15.79ms→selected10.80–10.86ms, dense20.76–20.96→15.96–16.24ms including reference read/hash, wire digest/decode; reference bytes5249/8705; exact cert1/16,16/16,4/16,16/16. Both tamper controls denied; internal pins/cache limitations. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Packed reference codec](QGR_EXP05_PACKED_REFERENCE_CODEC_2026-12-30.md). Actual CI52703900666 passed: packed4104B vs JSON5249/8705B, same cert1/16,16/16,4/16,16/16, packed median12.97–13.02/19.57–19.89ms vs JSON14.66–14.67/21.42–21.58; malformed re-pinned and overflow denied. Full reference retained/cache uncontrolled. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Streamed packed reference certificate](QGR_EXP05_STREAMED_REFERENCE_CERTIFICATE_2026-12-30.md). Actual CI52704999984 passed: same cert1/16,16/16,4/16,16/16; 16B max parser read,16 saved moment sets, retained mixed198812–199808B/dense388972–392708B traced peak vs streamed19397–20357/20785–20997B; all12 negatives denied. Source buffers outside trace, no physical claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Streamed reference paired Pareto](QGR_EXP05_STREAMED_REFERENCE_PARETO_2026-12-30.md). Actual CI52706445387 passed: eight rows,3 paired repeats, identical selected output. Stream lower traced max all8 but slower instrumented median all8; at pressure262144B retained462286–662414B vs281510–283230B streamed. No universal winner, total physical/caches unknown. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Untraced reference tradeoff](QGR_EXP05_UNTRACED_REFERENCE_TRADEOFF_2026-12-30.md). Actual CI52708058874 passed: 5 paired untraced runs/3 traced controls each. Retained9.62–9.74/14.77–14.98ms vs streamed10.30–10.40/15.31–15.49ms; same certificates. Diagnostic300000B cap all4 streamed fit max281502–285070B, none retained462310–663686B. No cap enforcement or physical claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Selected-count cap transfer](QGR_EXP05_REFERENCE_CAP_SCOPE_TRANSFER_2026-12-30.md). Actual CI52709318983 passed: fresh N2048 half-active reference8200/wire7696B, all selected16/128/512 certify; streamed max282642/354558/609201B with cap300000 fit16 only; retained all fail. Confirms cap not transferable by parser read size alone. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Batched reference receipt](QGR_EXP05_BATCHED_REFERENCE_RECEIPT_2026-12-30.md). Actual CI52710967155 passed: batch16 128/512 selected8/32 scans, input127168/508672B, same exact receipts1152/4608B, traced290023/288174 fits both; batch32 peaks301022/299818 straddle300000 cap, not robust; wrong digest cleanup/collision preserved. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Two-pass reference receipt](QGR_EXP05_TWO_PASS_REFERENCE_RECEIPT_2026-12-30.md). Actual CI52712389271 passed: both128/512 selected two scans read31792B, exact receipts1152/4608B; traced278546/278489B fit diagnostic300000 under pressure262144, instrumented240/283ms. Between-scan mutation and wrong output digest cleanup. No physical claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Two-pass paired cost and observed pins](QGR_EXP05_TWO_PASS_PAIRED_COST_2026-12-30.md). Actual CI52714207925 passed: 3 matched untraced pairs, batch16 194.88/773.00ms vs two-pass42.28/54.70ms, same1152/4608B receipts, input127168/508672→31792B; traced both fit cap. Raw includes reference/wire/index/output SHA256 for independent next replication, not external authority. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Observed-pin receipt replication](QGR_EXP05_TWO_PASS_OBSERVED_PIN_REPLICATION_2026-12-30.md). Actual CI52715509462 passed: prior blob/consumed reference/wire/ordered-index and output SHA matches both128/512 scopes1152/4608B; 12 scope/input negatives plus archive modification denied. No external authority/hardware. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Scoped receipt capsule](QGR_EXP05_SCOPED_RECEIPT_CAPSULE_2026-12-30.md). Actual CI52717285719 passed: QSR1 header184B, selected128/512 payload1152/4608B, total1336/4792B; exact capsule SHA in raw, all14 crossed/tampered/short/trailing negatives denied. No full inverse/authority. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Scoped capsule context replay](QGR_EXP05_CAPSULE_CONTEXT_REPLAY_2026-12-30.md). Actual CI52718667399 passed16 synthetic cases: exact and independent new nonce accepted per scope, replay historical only, ten negatives total denied; ledger4. Complete prior capsule SHA matched, no real permission or protected state. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Concurrent capsule context consumption](QGR_EXP05_CONCURRENT_CAPSULE_CONTEXT_2026-12-30.md). Actual CI52720371583 passed six paired races: exact one new/one historical, conflicting one new/one conflict; both stale denied, ledger4 across128/512 scopes. No real authority. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Capsule context crash recovery](QGR_EXP05_CAPSULE_CONTEXT_CRASH_RECOVERY_2026-12-30.md). Actual CI52721760741 passed: four actual child exit17 cases before commit rollback/current retry new, after commit persisted/historical retry, all stale deny and second replay historical; ledger4. No power loss/authority. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Capsule ledger rollback boundary](QGR_EXP05_CAPSULE_LEDGER_ROLLBACK_2026-12-30.md). Actual CI52723404041 passed: both128/512 SQLite snapshot restores revive naive consumption; retained ordinary witness detects, unknown denies; co-rollback both still revives. No protected state/authority. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Selected-only full-vector falsifier](QGR_EXP05_SELECTED_ONLY_FULL_VECTOR_FALSIFIER_2026-12-30.md). Actual CI52725184163 passed: both128/512 selected receipt SHA same under index1 corruption; full residual7.4074e-16→0.02, forward2.2552e-16→0.01 fails full diagnostics. Selected-only cannot certify full output, strict gate unchanged. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Streamed full residual](QGR_EXP05_STREAMED_FULL_RESIDUAL_2026-12-30.md). Actual CI52726635629 passed: full reference8200/vector16392B, max8B read/3 saved values, good residual7.4074e-16 vs corrupt0.02. Exact good forward2.2552e-16 passes but global bound3.8874e-10 cannot certify1e-12. Prior pin/trailing/short deny; strict unchanged. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Exact streamed signed full certificate](QGR_EXP05_STREAMED_SIGNED_FULL_CERTIFICATE_2026-12-30.md). Actual CPU CI52728257924 passed: two exact full scans49184B, good residual7.4074e-16 and signed forward2.2552e-16 at index504 match independent exact solve; corrupted0.02/0.01 at index1 fails both; between-pass mutation/trailing/short deny. Signed exact scope recovers good strict1e-12 without loosening gate. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Exact rational width admission](QGR_EXP05_RATIONAL_WIDTH_ADMISSION_2026-12-30.md). Actual CPU CI52729969211 passed: prior N2048 peaks82 bits, cap128 admits strict good; same-size N64 reference264/vector520B common denominator peaks12 bits, distinct primes663 bits, cap128 aborts at131. Both new zero-output cases fail strict forward; distinct residual.000991 passes residual alone, not forward. Post-operation cap is not physical memory. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Pre-operation moment width](QGR_EXP05_PREOP_MOMENT_WIDTH_2026-12-30.md). Actual CPU CI52731602658 passed: prior preoperation moment bound83 bits and common N64 17 bits admit cap128; distinct primes bound664 bits uncapped and cap128 denies before attempted 131-bit product/sum. Strict good passes, new zero outputs fail forward. Parser residual construction and physical allocation not bounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Predecode residual width](QGR_EXP05_PREDECODE_RESIDUAL_WIDTH_2026-12-30.md). Actual CPU CI52733119970 passed: prior bound65 bits and zero2 admit128; smallest subnormal denied before1075-bit denominator shift, maximum finite before1024-bit numerator shift, mixed RHS denied before136-bit residual operation. Subnormal/mixed pass uncapped residual but resource gate holds; comparison/gcd/workspace not bounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Euclidean comparison and gcd admission](QGR_EXP05_EUCLIDEAN_ADMISSION_2026-12-30.md). Actual CPU CI52734604439 passed: cross-product upper201 bits avoided by exact Euclidean comparison peak101/6 divisions; close Fibonacci peak65 yet184 divisions exceeds32, oversized141-bit denies128. Gcd1009 in3 divisions admits, Fibonacci gcd1 requires93 and denies32. Internal divmod workspace/integration not proven. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Integrated moment Euclidean admission](QGR_EXP05_INTEGRATED_MOMENT_EUCLIDEAN_2026-12-30.md). Actual CPU CI52736953312 passed: prior exact N2048 operation/operand83/82 bits,357574 divisions; common17/16,7752; both cap128/1M admit, distinct664/663,98878 wide divisions denies width. All three cap32 divisions deny. Strict prior forward passes, new zero outputs fail; scanner residual/internal workspace excluded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Full pair division boundary](QGR_EXP05_FULL_PAIR_DIVISION_BOUNDARY_2026-12-30.md). Actual CPU CI52738160272 passed: full pair guarded prior N2048 bound83 bits/800952 explicit divisions admits128; tiny1076/153 and mixed137/337 deny128. All wide exact observed budgets replay and one-less deny. Tiny strict forward passes wide but resource withholds; mixed fails. Final Fraction conversion/internal workspace excluded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Guarded strict gate trace](QGR_EXP05_GUARDED_STRICT_GATE_TRACE_2026-12-30.md). Actual CPU CI52739518922 passed: guarded final prior800960 divisions (+8), bound83, untraced1.0378s, Python traced peak14852B; residual equality passes residual but fails forward, 2^-40 forward passes, 2^-39 fails. All one-less budgets deny in final gate; traced small peaks13592–13632B. Single host measurement, not RSS/physical cap. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Isolated guard cost pairs](QGR_EXP05_ISOLATED_GUARD_COST_PAIRS_2026-12-30.md). Actual CPU CI52741361278 passed: all six isolated children identical exact residual and forward pass, plain median38.805ms vs guard1033.241ms (800960 explicit divisions); every Linux process high-water22708KiB both before/after. Guard overhead on this fixture, not universal; route-only memory difference not identified. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Canonical zero guard shortcuts](QGR_EXP05_CANONICAL_ZERO_GUARD_SHORTCUT_2026-12-30.md). Actual CPU CI52742778028 passed: prior divisions800960→741426 (6617 shortcuts), zero8708→964, nonzero14544→10903; exact outputs/gates same, exact new budgets replay and one-less deny. Single paired timing prior1.448→1.377s only, not universal; operand checks retained, physical memory unknown. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Matched shape guard transfer](QGR_EXP05_MATCHED_SHAPE_GUARD_TRANSFER_2026-12-30.md). Actual CPU CI52744222153 passed: all N128 reference520/vector1032B, exact zero residual/forward; shortcut zero2108 and impulse2164 admit fixed5000, plateau7488 and alternating9764 deny. Plateau RHS2 nonzero vs impulse3 yet output128 vs1; RHS sparsity alone cannot predict exact resource work. Physical memory unknown. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Matched support cost transfer](QGR_EXP05_MATCHED_SUPPORT_COST_TRANSFER_2026-12-30.md). Actual corrected CPU CI52746410837 passed: all five matched support24/8, reference520/vector1032B, exact zero errors, 2556 divisions/2368 shortcuts and cap3000 admit. Variation hypothesis false; width10 vs17 differs despite count equality. These dyadic exact sparse controls do not establish universal count invariance. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Matched support residual cost](QGR_EXP05_MATCHED_SUPPORT_RESIDUAL_COST_2026-12-30.md). Actual CPU CI52747477480 passed: matched support24/8 and bytes520/1032; delta0,2^-44,2^-42,2^-39 exact residual2delta/forward delta. Divisions2556→2864/2866/2876, width10→51/49/46; all cap3000 admit and residual passes, above2^-39 strict forward fails. Nonzero error activates additional work despite unchanged support; prior R73 negative preserved. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Matched max error support cost](QGR_EXP05_MATCHED_MAX_ERROR_SUPPORT_COST_2026-12-30.md). Actual CPU CI52749353366 passed: all same RHS/output24/8 and bytes520/1032, exact max residual2^-41 and forward2^-42 pass. First2866/last2887 divisions admit3000; two-same/opposite3193 and all-alternating5205 deny. Residual support3→6→24; max quality errors do not identify resource sufficiency. No physical claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Residual-node extrema route](QGR_EXP05_RESIDUAL_NODE_EXTREMA_ROUTE_2026-12-30.md). Actual CPU CI52750953566 passed: seven exact results equal full-coordinate baseline. Node divisions exact2556→708, first2866→1053, last2887→1082, two3193→1423 now admit3000, all-alternating5205→3711 still denies, edge2882→1074 admits. Full residual/digest scans retained; operator-specific affine proof only. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Weighted maximum principle boundary](QGR_EXP05_WEIGHTED_MAXIMUM_PRINCIPLE_BOUNDARY_2026-12-30.md). Actual CPU CI52752297871 passed: uniform, weighted, nonnegative reaction and weighted edge full/node maxima equal6/7,213/772,597/2555,88/193. Adverse SPD diag3,1,3 pivots3,2/3,3/2 but full max2 vs node1; positive definite alone insufficient. No nonuniform implementation integration or quality relaxation. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Resistance-coordinate exact certificate](QGR_EXP05_RESISTANCE_COORDINATE_CERTIFICATE_2026-12-30.md). Actual CPU CI52753901502 passed: uniform6/7, weighted213/772, edge88/193, high contrast2003001/2001500, zero0 exact forward maxima match independent solve. Wrong pinned operator and rehashed nonzero reaction/negative edge denied in all five. Zero reaction positive conductance only; full guarded stream not integrated. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Streamed resistance coordinate](QGR_EXP05_STREAMED_RESISTANCE_COORDINATE_2026-12-30.md). Actual CPU CI52756016003 passed: weighted/contrast operator36B+residual32B, full3+2 scans172B max read8; fractional24+20B scans112B. Exact forward213/772,2003001/2001500,87/59 match independent solve. Between-pass operator/residual mutation, rehashed short/negative edge deny. Exact supplied residual scope, width/workspace unbounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Weighted full candidate certificate](QGR_EXP05_WEIGHTED_FULL_CANDIDATE_CERTIFICATE_2026-12-30.md). Actual CPU CI52757215414 passed: all3 operator/RHS/candidate streams full verify, weighted/contrast284B and fractional176B max read8. Exact forward2^-42,0,2^-39; residual all pass, fractional strict forward fails unchanged. Every operator/RHS/candidate mutation denied; no physical bound. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Weighted distinct task scope](QGR_EXP05_WEIGHTED_DISTINCT_TASK_SCOPE_2026-12-30.md). Actual CPU CI52759105155 passed: same operator and read284B each, two matched task receipts exact0/0 pass; both cross pairs residual5/64 forward1/128 fail both despite rehashed correct byte pins. Wrong candidate expected pin denies; all four task receipt digests distinct. No external authority or precompute performance claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Operator-only precompute scope](QGR_EXP05_OPERATOR_ONLY_PRECOMPUTE_SCOPE_2026-12-30.md). Actual CPU CI52761112545 passed: once operator36B prep, capsule144B; per task input284→248B (capsule validation outside stream count), exact outputs matched. Cross-task forward1/128 but altered T self-rehash caller pin gives491/26880; independent expected cache pin denies alteration. Full other scans retained; byte savings not total setup/cache or performance claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Operator cache derivation revalidated](QGR_EXP05_OPERATOR_CACHE_DERIVATION_REVALIDATED_2026-12-30.md). Actual CPU CI52762160314 passed: correct cached T revalidated on both full scans, task input284→248B plus capsule144B, exact outcomes match. Self-rehashed double/half T denied all3, including zero residual. Cross task still residual5/64 forward1/128. Derived value verified after dependent arithmetic, width unbounded; no external authority. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Cache derivation before dependence](QGR_EXP05_CACHE_DERIVATION_BEFORE_DEPENDENCE_2026-12-30.md). Actual CPU CI52764013332 passed: correct T unchanged exact results, 248B complete task stream; fake double/half both denied after124B first scan, before any cached-T-dependent arithmetic, all three cases even zero residual. Capsule>256B denied before parse. Remaining Fraction work unbounded; no physical cap. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Weighted resistance width admission](QGR_EXP05_WEIGHTED_RESISTANCE_WIDTH_ADMISSION_2026-12-30.md). Actual CPU CI52766140962 passed: common conductance zero/impulse operation bound11/21 bits,3733/4004 divisions admit128; distinct prime conductance both668 bits,53295/62399 wide divisions, cap128 denies during T even exact zero residual/forward. Independent exact full solve matches wide route. Supplied residual only; internal workspace unbounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Resistance-total preflight bound](QGR_EXP05_RESISTANCE_TOTAL_PREFLIGHT_BOUND_2026-12-30.md). Actual CPU CI52767561766 passed: common/repeated mixed prebound11 bits admit cap128 (exact normalized10/9), distinct primes denies before132-bit LCM preproduct, exact667 bits. Small cap2 false rejection bound3 vs exact T1 bit; nonpositive denied. Sufficient conservative preflight only, no physical or full certificate claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Refined bounded resistance precheck](QGR_EXP05_REFINED_BOUNDED_RESISTANCE_PRECHECK_2026-12-30.md). Actual CPU CI52769182272 passed: exact preproduct threshold recovers cap2 T1 prior false denial, distinct prime still preproduct denies (exact667bits). Cap2 T2 remains false rejection from unreduced presummation; T4/3 genuinely exceeds normalized cap. Common65/997 admits. No oversized product/sum executed, internal workspace/full certificate not bounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Incremental bounded resistance sum](QGR_EXP05_INCREMENTAL_BOUNDED_RESISTANCE_SUM_2026-12-30.md). Actual CPU CI52771541736 passed: cap2 T2 previously denied now exact incremental admit (52 divisions); T1 retained, T4/3 true oversize denies normalized presummation; cap3 prefix adverse final T2 still false-denies preproduct. Common65/997 admits. Modular gcd avoids oversized numerator sum; internal workspace and full certificate not bounded. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [CoSR publication-status gap](RESEARCH_GAP_COSR_WITHDRAWAL_STATUS_CONFLICT_2026-10-28.md). Official final APS 2026-11-02 vs withdrawn arXiv v2 2026-05-29; bibliographic update only, methodological hold and existing unlock conditions unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Resistance sum order scope](QGR_EXP05_RESISTANCE_SUM_ORDER_SCOPE_2026-12-30.md). Actual CPU CI52773082198 passed: three cap3 original accumulation schedules deny, alternative schedules admit exact totals2,2,5/2. Spatially reordered two-five operator changes forward3/8→9/50, other two same selected max but all operator pins differ and original pin denies. Arithmetic schedule not spatial operator; no CoSR replication or physical claim. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Index permutation schedule scope](QGR_EXP05_INDEX_PERMUTATION_SCHEDULE_SCOPE_2026-12-30.md). Actual CPU CI52774696542 passed: three 54B complete schedule pins admit exact totals2,2,5/2 at cap3 using95/94/97 guarded divisions; original operator forward3/8,5/18,2/5 retained. Rehashed duplicate/missing/range/trailing/wrong operator and wrong expected schedule pin deny. Index workspace not bounded; no CoSR replication. Raw linked. Canonical scope unchanged.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [SCM GATE-002 multiplicity/leakage null](SCM_GATE002_MULTIPLICITY_LEAKAGE_NULL_2026-12-30.md). Actual CPU CI52776998387 passed: 6000 synthetic repetitions; exact fixed chance1.4253%, best-of16 independent20.5216%, correlated1.4253%; Bonferroni8/12 yields4.3588% (upper4.4504%). Observed fixed84/6000, searched1177, corrected249, primed74; ordinary leak6000 (100%). SCM E0/E1 control only; no actual sensing/communication/entity. Raw linked; continue SCM each cycle.

- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Streamed index coverage quota](QGR_EXP05_STREAMED_INDEX_COVERAGE_QUOTA_2026-12-30.md). Actual CPU CI52776998387 passed: n7/n9 schedule54/58B, bitset1/2B and exact total2/9/2; max parser read40B, full digest and one-less bitset denies before allocation/read. Rehashed duplicate/short/trailing wrong pin deny. Operator/Python overhead not bounded. Raw linked. Canonical scope unchanged.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Packed operator scan scope](QGR_EXP05_PACKED_OPERATOR_SCAN_SCOPE_2026-12-30.md) and [SCM grouped ordinary artifacts](SCM_GATE002_GROUPED_ORDINARY_ARTIFACT_2026-12-30.md). Actual immutable CPU CI52780067831 passed: original operator14B, schedule54B, full pre/post scans28B plus14B indexed reads, max parser read2B, exact T2. Stable mutation denied (4B attempted indexed reads then full postscan); wrong pin and one-less schedule cap denied. Transient restored mutation not excluded; materialized schedule/index set and Python/fixture overhead unbounded. Canonical strict inverse unchanged. Actual immutable CPU CI52780067831 passed: naive 9/12 record-tail6571/16777216 (0.039166%), correct group-tail13/256 (5.078125%) exceeds 5%; strict all-four tail1/256 (0.390625%). 6000 trials observed 304 naive flags, 22 strict flags, ordinary shared artifact6000/6000 vs independent labels22/6000. Ordinary shared artifact is not an anomalous channel. E0/E1 only, no actual sensing/entity/communication. Raw linked. Canonical lanes unchanged; SCM every cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Packed operator transient scope](QGR_EXP05_PACKED_OPERATOR_TRANSIENT_SCOPE_2026-12-30.md) and [SCM criterion/sensitivity](SCM_GATE002_CRITERION_SENSITIVITY_SYNTHETIC_2026-12-30.md). Actual immutable CPU CI52782365278 passed: restored operator passes both pre/post digest checks but consumed wrong T7/4 versus baseline2. Independently declared ordered-consumption digest denies altered read; caller self-rehash not independent, preparation/storage cost unbounded. Strict inverse unchanged. Actual immutable CPU CI52782365278 passed: threshold1→0, hit .5019→.84335, false alarm .15995→.4983, d′ .999426→1.012583, criterion .494950→−.502030. Positive predictive value at prevalence.5 .758329/.628592 versus .25 .511230/.360676. Same paired scalar scores: more affirmative decisions no discrimination gain; no human replication, actual sensing, entity or communication; E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Ordered index-value scope](QGR_EXP05_ORDERED_INDEX_VALUE_SCOPE_2026-12-30.md) and [SCM grouped calibration shift](SCM_GATE002_GROUPED_CALIBRATION_SHIFT_2026-12-30.md). Actual immutable CPU CI52785217163 passed: equal-value swap and duplicate preserve T2 and value digest; index+value digest denies both, full coverage permits swap but rejects duplicate. Transcript14→28B, fixture-only expected pin and preparation cost unbounded; strict inverse unchanged. Actual immutable CPU CI52785217163 passed: locked threshold1, common+.75 hit .4966→.7659, false alarm .1596→.4035, d′ .98758→.96971, relative criterion .50231→−.24056. Noise-only shift hit .4966, false alarm .4035, d′ .23578. Repeated-record naive SE .002832 versus group .004906 (√3). No actual sensing/entity/communication; E0/E1 only. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Ordered transcript task scope](QGR_EXP05_ORDERED_TRANSCRIPT_TASK_SCOPE_2026-12-30.md) and [SCM nuisance calibration transfer](SCM_GATE002_NUISANCE_CALIBRATION_TRANSFER_2026-12-30.md). Actual immutable CPU CI52789025186 passed: raw transcript accepts task B/domain differences, scoped72B header denies both and trailing. Operator14B, transcript28B, exact T2; operator-only reuse remains valid, task identity not candidate quality, strict inverse unchanged. Actual immutable CPU CI52789025186 passed: separate training/heldout groups, pooled false alarm balanced .1579→90% high nuisance .22662; conditional .15965→.16273. Pooled strata .072/.2438 vs conditional .1558/.1635 with correctly declared nuisance. Unknown nuisance hold, no actual sensing/entity/communication, E0/E1 only. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Scoped transcript stream cap](QGR_EXP05_SCOPED_TRANSCRIPT_STREAM_CAP_2026-12-30.md) and [SCM nuisance declaration error](SCM_GATE002_NUISANCE_DECLARATION_ERROR_2026-12-30.md). Actual immutable CPU CI52790602947 passed: tagged100B wire, 72B header, exact T2; one-less cap denies after header72B, rehashed malformed and wrong expected digest deny. Serialized cap only, no physical resource or strict inverse change. Actual immutable CPU CI52790602947 passed: 90% high-nuisance mixture conditional false alarm correct .15534, wrong20% .19551, wrong100% .37007. Missing20% admits .8004 of groups, conditional false alarm .155735; missing not negative or positive. Synthetic declaration only; source/entity not identified, no actual sensing/communication, E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Transcript EOF request scope](QGR_EXP05_TRANSCRIPT_EOF_REQUEST_SCOPE_2026-12-30.md) and [SCM unequal missingness scope](SCM_GATE002_UNEQUAL_MISSINGNESS_SCOPE_2026-12-30.md). Actual immutable CPU CI52793069715 passed: 100B wire requires 101 requested bytes including EOF, returns100B and T2; cap100 denies before EOF, cap101 trailing returns101B and denies. Request vs serialized budget separate, no physical I/O or strict inverse change. Actual immutable CPU CI52793069715 passed: complete null flag .1633; random unequal coverage .45078, observed flags .0722, conditional .160167 versus preselection standardized .159426, worst-case upper .62142. Score-dependent removal coverage .8533, conditional .019454 (high stratum zero among admitted), upper .1633 equals full baseline. Unknown not negative; no actual source/entity/sensing/communication, E0/E1 only. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Transcript early EOF admission](QGR_EXP05_TRANSCRIPT_EARLY_EOF_ADMISSION_2026-12-30.md) and [SCM partial identification scope](SCM_GATE002_PARTIAL_IDENTIFICATION_SCOPE_2026-12-30.md). Actual immutable CPU CI52794448228 passed: cap100 late100 requested/7 arithmetic vs early72/0, cap101 exact T2 and trailing denied. Logical requests only, strict inverse unchanged. Actual immutable CPU CI52794448228 passed: eight groups, 32 unrestricted assignments flags2–6 => [1/4,3/4]; independent declared high count5 leaves12 assignments flags2–5 => [1/4,5/8]. Complete case1/2 from4 groups not point identification. Declared count synthetic only, no actual source/entity/sensing/communication, E0/E1. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-30 ICT Research owner: Kanutsanan Pongpanna. [Fragmented transcript request scope](QGR_EXP05_FRAGMENTED_TRANSCRIPT_REQUEST_SCOPE_2026-12-30.md) and [SCM declared count feasibility](SCM_GATE002_DECLARED_COUNT_FEASIBILITY_2026-12-30.md). Actual immutable CPU CI52796246400 passed: wide cap101 requests72/returns4 and holds; ≤4B chunk cap101 requests101/returns100 in26 calls T2; wide cap1000 requests797/returns100 in26 calls, T2. Simulated stream only, strict inverse unchanged. Actual immutable CPU CI52796246400 passed: count2/7 contradiction holds with null bounds; counts3/4/5/6 respectively [1/2,3/4], [3/8,3/4], [1/4,5/8], [1/4,1/2]. Uncertain4–5 yields24 assignments and restores [1/4,3/4]; unknown score flags not resolved. E0/E1 only, no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Fragmented pause/EOF scope](QGR_EXP05_FRAGMENTED_PAUSE_EOF_SCOPE_2026-12-31.md) and [SCM group constraint intersection](SCM_GATE002_GROUP_CONSTRAINT_INTERSECTION_2026-12-31.md). Actual immutable CPU CI52798262975 passed: byte101 holds at100 requested/96 returned/25 calls; byte106+28 calls T2 (106 requested/100 returned, two pauses); call27 holds after105 requested/100 returned. No retry, short and trailing deny. Simulated stream only; strict inverse unchanged. Actual immutable CPU CI52798262975 passed: total5=12 assignments, A1/B1 each16 individually; joint4 assignments bounds[3/8,5/8]. Total5 and A0 separately feasible12/8 but joint0 gives contradiction hold/null bounds. Unknown score flags remain unresolved. E0/E1 only, no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Fragmented pause streak scope](QGR_EXP05_FRAGMENTED_PAUSE_STREAK_SCOPE_2026-12-31.md) and [SCM constraint conflict leave-one-out](SCM_GATE002_CONSTRAINT_CONFLICT_LEAVE_ONE_OUT_2026-12-31.md). Actual immutable CPU CI52799574198 passed: spread3 total3/consecutive2 and burst3 consecutive3 both T2 (29 calls/113 requested/100 returned); burst consecutive2 denies3 calls/12B/0 returned; spread total2 denies5 calls/20B/8 returned. Simulated stream only, strict inverse unchanged. Actual immutable CPU CI52799574198 passed: full G,A,B,C infeasible null; remove G still null, remove A gives4 assignments [1/4,1/2], remove B/C each4 [3/8,5/8]. Unique minimal incompatible set A,B,C, no attribution of culpability or actual source. E0/E1 only, no sensing/entity/communication. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Fragmented pause segment scope](QGR_EXP05_FRAGMENTED_PAUSE_SEGMENT_SCOPE_2026-12-31.md) and [SCM multiple conflict repair paths](SCM_GATE002_MULTIPLE_CONFLICT_REPAIRS_2026-12-31.md). Actual immutable CPU CI52801399224 passed: local reset and global4 T2, 4 pauses/118 requested/100 returned/2 segments; global3 denies on fourth pause at71 requested/54 returned/1 complete segment. Simulated stream only; strict inverse unchanged. Actual immutable CPU CI52801399224 passed: minimal conflict sets {G,D} and {A,B,C}; six minimal two-deletion alternatives each4 assignments, conditional union [1/4,3/4], full null and no repair selected. No attribution of culpability, actual source/entity/sensing/communication; E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Pause checkpoint counter scope](QGR_EXP05_PAUSE_CHECKPOINT_COUNTER_SCOPE_2026-12-31.md) and [SCM stipulated repair-cost sensitivity](SCM_GATE002_STIPULATED_REPAIR_COST_SENSITIVITY_2026-12-31.md). Actual immutable CPU CI52803763396 passed: checkpoint44B counter2, correct resume cap3 denies at4, independent digest denies reset; self-rehashed reset false accepts exact T2 despite actual four pauses. Protected counter null, simulated only, strict inverse unchanged. Actual immutable CPU CI52803763396 passed: equal costs six ties [1/4,3/4]; favor G/B/C minimizes D,A [1/4,1/2], favor D/B/C minimizes G,A [1/2,3/4], favor G/A/C minimizes D,B [3/8,5/8]. Stipulated costs not evidence, full null and no adopted repair. E0/E1 only no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Pause checkpoint policy cap scope](QGR_EXP05_PAUSE_CHECKPOINT_POLICY_CAP_SCOPE_2026-12-31.md) and [SCM interval repair-cost scope](SCM_GATE002_INTERVAL_REPAIR_COST_SCOPE_2026-12-31.md). Actual immutable CPU CI52805133964 passed: legacy44B same pin cap3 deny/cap4 accept; scoped80B independent cap pin denies substitution, co-replacement revives. Protected source null, simulated stream only, strict inverse unchanged. Actual immutable CPU CI52805133964 passed: overlapping108 scenarios four possible/no always [1/4,3/4]; separated72 always D,A [1/4,1/2]; two-way32 two possible/no always [1/4,3/4]. Integer grid of stipulated costs only, full null/no chosen repair; E0/E1 no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Checkpoint cumulative requested-byte scope](QGR_EXP05_CHECKPOINT_CUMULATIVE_BYTE_SCOPE_2026-12-31.md) and [SCM coupled repair-cost scope](SCM_GATE002_COUPLED_REPAIR_COST_SCOPE_2026-12-31.md). Actual immutable CPU CI52806773362 passed: QBC1 80B checkpoint first59 requested, cap117 denies final EOF; independent pin rejects reset, self-rehashed reset false accepts despite actual118 requested. Protected counter null, simulated only; strict inverse unchanged. Actual immutable CPU CI52806773362 passed: identical marginals independent16 scenarios four possible minimizers [1/4,3/4]; coupled G=A/D=B two scenarios GA,DB [3/8,3/4], opposite GB,DA [1/4,5/8]. Costs stipulated, full null/no adopted repair, E0/E1 only, no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Dual checkpoint counter scope](QGR_EXP05_DUAL_CHECKPOINT_COUNTER_SCOPE_2026-12-31.md) and [SCM uncertain coupling union](SCM_GATE002_UNCERTAIN_COUPLING_UNION_2026-12-31.md). Actual immutable CPU CI52808482148 passed: dual88B checkpoint correct pause denial, byte reset still pause deny, pause reset byte deny, co-reset+self-rehash admits T2; independently expected pin rejects all resets. Protected counters null, simulated stream only, strict inverse unchanged. Actual immutable CPU CI52808482148 passed: two unresolved coupling alternatives robust union[1/4,3/4], four minimizers combined, none common; interval intersection[3/8,5/8] excludes feasible extrema1/4,3/4, unsafe as guarantee. Full null/no chosen repair, E0/E1 no actual source/entity/sensing/communication. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Checkpoint semantic counter scope](QGR_EXP05_CHECKPOINT_SEMANTIC_COUNTER_SCOPE_2026-12-31.md) and [SCM coupling stipulated restriction](SCM_GATE002_COUPLING_STIPULATED_RESTRICTION_2026-12-31.md). Actual immutable CPU CI52810288135 passed: lower bound denies zero/offset-only, plausible51/0 self-rehash falsely completes T2; independent expected pin denies, correct pause cap denies. Protected state null, simulated stream only, strict inverse unchanged. Actual immutable CPU CI52810288135 passed: four scenarios [1/4,3/4]; G1 restricts to2 [3/8,3/4], G1A1 [1/2,3/4], G1B1 [3/8,5/8], contradictory G1D1 gives empty/null. Stipulated restrictions not proof, no chosen repair, full null E0/E1 only. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event transcript counter provenance](QGR_EXP05_EVENT_TRANSCRIPT_COUNTER_PROVENANCE_2026-12-31.md) and [SCM restriction reliability scope](SCM_GATE002_RESTRICTION_RELIABILITY_SCOPE_2026-12-31.md). Actual immutable CPU CI52812239477 passed: 16-event36B ledger derives59 requested/2 pauses; omitted events derive51/0, independent digest rejects omission, self-rehash revives. Protected event source null, simulated only, strict inverse unchanged. Actual immutable CPU CI52812239477 passed: G1A1 exact1 scenario [1/2,3/4], ≤1 error3 scenarios [1/4,3/4], ≤2 all4; contradictory G1D1 exact null, allowing1 error all4 [1/4,3/4]. Error tolerance stipulated not empirical reliability; no adopted repair/full null, E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event sequence provenance scope](QGR_EXP05_EVENT_SEQUENCE_PROVENANCE_SCOPE_2026-12-31.md) and [SCM weighted declaration reliability](SCM_GATE002_WEIGHTED_DECLARATION_RELIABILITY_2026-12-31.md). Actual immutable CPU CI52814199412 passed: 16-event68B numbered log; omitted-renumbered fails independent count while caller count passes; reorder-renumbered passes independent count/sequence but digest rejects. Protected event source null, simulated only, strict inverse unchanged. Actual immutable CPU CI52814199412 passed: weighted error budget1 G1A1 equal[1/4,3/4], favor G[3/8,3/4], favor A[1/4,3/4]; G1D1 equal[1/4,3/4], favor G[3/8,3/4], favor D[1/4,5/8]. Stipulated weights only, full null/no adopted repair, E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event payload scope](QGR_EXP05_EVENT_PAYLOAD_SCOPE_2026-12-31.md) and [SCM reliability weight interval scope](SCM_GATE002_RELIABILITY_WEIGHT_INTERVAL_SCOPE_2026-12-31.md). Actual immutable CPU CI52815698705 passed: different50B payloads identical68B event metadata digest, combined expected payload/scope digest denies altered bytes/scope. Byte identity not external source identity, protected event source null, simulated only, strict inverse unchanged. Actual immutable CPU CI52815698705 passed: G1A1 9/9 feasible common GA, G1D1 5/9 feasible with4 contradictions/no common; both feasible conditional unions[1/4,3/4], unresolved contradiction precludes unconditional bound. Stipulated weights only, full null/no repair selected, E0/E1. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event file identity scope](QGR_EXP05_EVENT_FILE_IDENTITY_SCOPE_2026-12-31.md) and [SCM weight error-budget sensitivity](SCM_GATE002_WEIGHT_ERROR_BUDGET_SENSITIVITY_2026-12-31.md). Actual immutable CPU CI52817425600 passed: distinct opened temp inodes same payload/event digest, independently observed local identity distinguishes; caller-substituted identity revives. Ephemeral fixture only, external authority null, strict inverse unchanged. Actual immutable CPU CI52817425600 passed: budgets0/1/2/3 G1A1 9/9 feasible, conditional[1/2,3/4] at0 then[1/4,3/4]; G1D1 feasible0/5/8/9 of9, contradictions9/4/1/0, null at0 then[1/4,3/4]. Stipulated budgets not measured reliability; full null/no adopted repair, E0/E1. Raw linked. Canonical lanes unchanged, SCM each cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event in-place identity scope](QGR_EXP05_EVENT_INPLACE_IDENTITY_SCOPE_2026-12-31.md) and [SCM alternative minimum budget scope](SCM_GATE002_ALTERNATIVE_MINIMUM_BUDGET_SCOPE_2026-12-31.md). Actual immutable CPU CI52819361053 passed: in-place reversal same inode/event digest, changed payload digest; independent expected payload detects, caller substitution not proof. Ephemeral local file, protected source null, strict inverse unchanged. Actual immutable CPU CI52819361053 passed: G1A1 existential/all-weight budgets GA0/0, GB1/3, DA1/3, DB2/6; G1D1 each of four1/3. Stipulated costs not reliable-source evidence, full null/no adopted repair; E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Event restored file history scope](QGR_EXP05_EVENT_RESTORED_FILE_HISTORY_SCOPE_2026-12-31.md) and [SCM joint alternative budget scope](SCM_GATE002_JOINT_ALTERNATIVE_BUDGET_SCOPE_2026-12-31.md). Actual immutable CPU CI52820899817 passed: restored pre/post inode+digest match despite consumed transient bytes differing; independent expected consumed digest denies, caller substitution revives. Protected read source null, ephemeral local only, strict inverse unchanged. Actual immutable CPU CI52820899817 passed: both alternative pairs budget1 individual3/9 each, either5/9, joint1/9; budget2 each6/9, either8/9, joint4/9; budget3 all9. Grid counts not probability or simultaneous truth, no repair selected/full null, E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.


- 2026-12-31 ICT Research owner: Kanutsanan Pongpanna. [Sampled read history scope](QGR_EXP05_SAMPLED_READ_HISTORY_SCOPE_2026-12-31.md) and [SCM shared weight coupling admission](SCM_GATE002_SHARED_WEIGHT_COUPLING_ADMISSION_2026-12-31.md). Actual immutable CPU CI52822632400 passed: 50B payload, 10B fixed sample misses transient positions20–26 mutation, pre/post identity digest matches; independent full consumed digest rejects. Protected read source null, ephemeral only, strict inverse unchanged. Actual immutable CPU CI52822632400 passed: budget1 individual counts normalized1/3 each across independent/equal/complementary supports; joint1/9,1/3,0/3; either5/9,1/3,2/3. Budget2 joint4/9,2/3,1/3. Counts not probabilities or simultaneous truth, no chosen coupling/repair/full null, E0/E1. Raw linked. Canonical lanes unchanged, SCM every cycle.

### 2026-12-31 ICT — R115 (Kanutsanan Pongpanna)
[EXP05 chunk expectation](QGR_EXP05_CHUNK_EXPECTATION_SCOPE_2026-12-31.md) and [SCM coupling permutation budgets](SCM_GATE002_COUPLING_PERMUTATION_BUDGET_SCOPE_2026-12-31.md), all prior lanes retained, strict gate unchanged, no physical claim. Actual CPU CI52824537455 success, source-linked raw chunk and SCM artifacts; edge sample misses mutation, independent full manifest denies, SCM conditional joint range varies with coupling. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R116 (Kanutsanan Pongpanna)
[EXP05 chunk index order](QGR_EXP05_CHUNK_INDEX_ORDER_SCOPE_2026-12-31.md) and [SCM coupling quantifier budget](SCM_GATE002_COUPLING_QUANTIFIER_BUDGET_SCOPE_2026-12-31.md), all earlier canonical lanes retained, strict gate unchanged, no physical claim. Actual CPU CI52826145430 success; source-linked raw chunk and SCM artifacts. Identical byte/bag coverage hides duplicate or swapped indices, strict framed order denies; SCM existential vs universal budget differs at k1,2. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R117 (Kanutsanan Pongpanna)
[EXP05 frame length metadata](QGR_EXP05_FRAME_LENGTH_METADATA_SCOPE_2026-12-31.md) and [SCM missing marginal](SCM_GATE002_MISSING_MARGINAL_SCOPE_2026-12-31.md); canonical lanes and strict gate unchanged, no physical claim. Actual CPU CI52827503644 success; linked raw length and SCM controls. Independent lengths/digest deny altered split; missing second marginal drops budget2 joint minimum to zero. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R118 (Kanutsanan Pongpanna)
[EXP05 frame manifest identity](QGR_EXP05_FRAME_MANIFEST_IDENTITY_SCOPE_2026-12-31.md) and [SCM partial multiplicity](SCM_GATE002_PARTIAL_MULTIPLICITY_SCOPE_2026-12-31.md); canonical lanes and strict gates unchanged, no physical claim. Actual CPU CI52829176011 success; linked raw identity and SCM controls. Independent full manifest denies cross-label scope; partial multiplicity removes3 scenarios but budget2 joint minimum remains0. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R119 (Kanutsanan Pongpanna)
[EXP05 frame manifest version/epoch](QGR_EXP05_FRAME_MANIFEST_VERSION_EPOCH_SCOPE_2026-12-31.md) and [SCM partial lower support](SCM_GATE002_PARTIAL_LOWER_SUPPORT_SCOPE_2026-12-31.md); all canonical lanes and strict gates unchanged. Actual CPU CI52831024621 success; linked raw version/epoch and SCM controls. Independent scope denies cross version/epoch; extra stipulated lower support restores budget2 minimum1 in18 scenarios. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R120 (Kanutsanan Pongpanna)
[EXP05 frame continuity](QGR_EXP05_FRAME_MANIFEST_CONTINUITY_SCOPE_2026-12-31.md) and [SCM lower support count uncertainty](SCM_GATE002_LOWER_SUPPORT_COUNT_UNCERTAINTY_2026-12-31.md); canonical lanes and strict gates unchanged. Actual immutable CPU CI52832592702 passed; archived both raw result files. No actual sensing, hardware or authority.

### 2026-12-31 ICT — R121 (Kanutsanan Pongpanna)
[EXP05 predecessor/content scope](QGR_EXP05_FRAME_PREDECESSOR_CONTENT_SCOPE_2026-12-31.md) and [SCM selected reuse/independent held-out null](SCM_GATE002_SELECTION_HOLDOUT_NULL_2026-12-31.md), all canonical lanes and strict gates unchanged; actual immutable CPU CI52919011935 passed, source 5a018e4da05cf06e912d2276f14a1bb8908fec63; both raw packets linked. Predecessor relation alone accepts self-rehashed drift; independent expected content denies. SCM selected reuse conditional 1 vs independent 5/16, stipulated arithmetic only E0/E1. No authority or actual sensing; R120 verified independently from logs.

Registry reconciliation mirrored 364 full-length metadata refs and 16 code refs (2 unknown), [audit](model-registry/r121-reconciliation-audit.json). Latest Dory head full SHA held. No weights or model/device runs.

### R122 — 2026-12-31 ICT
[SCM overlap](SCM_GATE002_SELECTED_HOLDOUT_OVERLAP_COUNT_2026-12-31.md) and [EXP05 pair scope](QGR_EXP05_FRAME_EXPECTATION_PROVENANCE_PAIR_2026-12-31.md), actual CPU CI52920436945 passed, raw packets linked; [publisher survey](model-registry/r122-publisher-watch.json). Canonical strict gates unchanged.

### R123 — 2026-12-31 ICT
[SCM overlap position](SCM_GATE002_OVERLAP_POSITION_SELECTION_2026-12-31.md) and [EXP05 task context](QGR_EXP05_FRAME_TASK_CONTEXT_SCOPE_2026-12-31.md), actual CPU CI52921456314 passed, raw linked; [publisher watch](model-registry/r123-publisher-watch.json). Strict canonical gates unchanged.

### R124 — 2026-12-31 ICT
[SCM shared nuisance](SCM_GATE002_SHARED_NUISANCE_HOLDOUT_2026-12-31.md) and [EXP05 declaration pin](QGR_EXP05_FRAME_TASK_DECLARATION_PIN_2026-12-31.md), actual CPU CI52922784178 passed, raw linked; [publisher watch](model-registry/r124-publisher-watch.json). Strict canonical gates unchanged.

### R125 — 2026-12-31 ICT
[SCM independent nuisance block](SCM_GATE002_INDEPENDENT_BLOCK_PARTITION_2026-12-31.md) and [EXP05 source revision](QGR_EXP05_FRAME_DECLARATION_SOURCE_REVISION_2026-12-31.md), actual CPU CI52924316041 passed, raw linked; [publisher watch](model-registry/r125-publisher-watch.json). Strict canonical gates unchanged.

### R126 — 2026-12-31 ICT
[SCM partial partition](SCM_GATE002_PARTIAL_PARTITION_BOUNDS_2026-12-31.md) and [EXP05 source continuity](QGR_EXP05_FRAME_SOURCE_REVISION_CONTINUITY_2026-12-31.md), actual CPU CI52925428033 passed, raw linked; [publisher watch](model-registry/r126-publisher-watch.json). Strict canonical gates unchanged.

### R127 — 2026-12-31 ICT
[SCM block bias](SCM_GATE002_BLOCK_BIAS_SENSITIVITY_2026-12-31.md) and [EXP05 source rollback](QGR_EXP05_FRAME_SOURCE_ROLLBACK_SCOPE_2026-12-31.md), actual CPU CI52926563761 passed, raw linked; [publisher watch](model-registry/r127-publisher-watch.json). Strict canonical gates unchanged.

### R128 — 2026-12-31 ICT
[SCM block-specific bias](SCM_GATE002_BLOCK_SPECIFIC_BIAS_2026-12-31.md) and [EXP05 history scope](QGR_EXP05_FRAME_SOURCE_HISTORY_EXPECTATION_2026-12-31.md), actual CPU CI52928110039 passed, raw linked; [publisher watch](model-registry/r128-publisher-watch.json). Strict canonical gates unchanged.

### R129 — 2026-12-31 ICT
[SCM bounded mixture](SCM_GATE002_BOUNDED_PROFILE_MIXTURE_2026-12-31.md) and [EXP05 partial checkpoint](QGR_EXP05_FRAME_PARTIAL_HISTORY_CHECKPOINT_2026-12-31.md), actual CPU CI52929133113 passed, raw linked; [publisher watch](model-registry/r129-publisher-watch.json). Strict canonical gates unchanged.

### R130 — 2026-12-31 ICT
[SCM source/selected mix](SCM_GATE002_SOURCE_SELECTION_MIXTURE_2026-12-31.md) and [EXP05 interior checkpoint](QGR_EXP05_FRAME_INTERIOR_CHECKPOINT_SCOPE_2026-12-31.md), actual CPU CI52930753705 passed, raw linked; [publisher watch](model-registry/r130-publisher-watch.json). Strict canonical gates unchanged.

### R131 — 2026-12-31 ICT
[SCM selection intervals](SCM_GATE002_SELECTION_INTERVAL_SCOPE_2026-12-31.md) and [EXP05 checkpoint coverage](QGR_EXP05_FRAME_CHECKPOINT_COVERAGE_SCOPE_2026-12-31.md), actual CPU CI52932265726 passed, raw linked; [publisher watch](model-registry/r131-publisher-watch.json). Strict canonical gates unchanged.

### R132 — 2026-12-31 ICT
[SCM nonzero eligibility](SCM_GATE002_NONZERO_SELECTION_ELIGIBILITY_2026-12-31.md) and [EXP05 independent checkpoint subset](QGR_EXP05_FRAME_CHECKPOINT_SUBSET_EXPECTATION_2026-12-31.md), actual CPU CI52933260379 passed, raw linked; [publisher watch](model-registry/r132-publisher-watch.json). Strict canonical gates unchanged.

### R133 — 2026-12-31 ICT
[SCM minimum support](SCM_GATE002_MINIMUM_SUPPORT_SCOPE_2026-12-31.md) and [EXP05 subset cardinality](QGR_EXP05_FRAME_CHECKPOINT_SUBSET_CARDINALITY_2026-12-31.md), actual CPU CI52934720807 passed, raw linked; [publisher watch](model-registry/r133-publisher-watch.json). Strict canonical gates unchanged.

### R134 — 2026-12-31 ICT
[SCM joint inclusion support](SCM_GATE002_JOINT_INCLUSION_SUPPORT_2026-12-31.md) and [EXP05 uncertain suffix](QGR_EXP05_FRAME_UNCERTAIN_CHANGED_SUFFIX_2026-12-31.md), actual CPU CI52936249884 passed, raw linked; [publisher watch](model-registry/r134-publisher-watch.json). Strict canonical gates unchanged.

### R135 — 2026-12-31 ICT
[SCM covariance band](SCM_GATE002_JOINT_COVARIANCE_BAND_2026-12-31.md) and [EXP05 declared drift set](QGR_EXP05_FRAME_DECLARED_DRIFT_SET_2026-12-31.md), actual CPU CI52937538233 passed, raw linked; [publisher watch](model-registry/r135-publisher-watch.json). Strict canonical gates unchanged.

### R136 — 2026-12-31 ICT
[SCM profile covariance band](SCM_GATE002_PROFILE_COVARIANCE_BAND_2026-12-31.md) and [EXP05 outside drift scope](QGR_EXP05_FRAME_OUTSIDE_DRIFT_SCOPE_2026-12-31.md), actual CPU CI52938826338 passed, raw linked; [publisher watch](model-registry/r136-publisher-watch.json). Strict canonical gates unchanged.

### R137 — 2026-12-31 ICT
[SCM signed covariance bounds](SCM_GATE002_SIGNED_COVARIANCE_BOUNDS_2026-12-31.md) and [EXP05 outside drift weighting](QGR_EXP05_FRAME_OUTSIDE_DRIFT_WEIGHTING_2026-12-31.md), actual CPU CI52940482572 passed, raw linked; [publisher watch](model-registry/r137-publisher-watch.json). Strict canonical gates unchanged.

### R138 — 2026-12-31 ICT
[SCM aggregate covariance constraint](SCM_GATE002_AGGREGATE_COVARIANCE_CONSTRAINT_2026-12-31.md) and [EXP05 outside drift scheme mixture](QGR_EXP05_FRAME_OUTSIDE_DRIFT_SCHEME_MIXTURE_2026-12-31.md), actual CPU CI52941585665 passed, raw linked; [publisher watch](model-registry/r138-publisher-watch.json). Strict canonical gates unchanged.

### R139 — 2026-12-31 ICT
[SCM marginal covariance scope](SCM_GATE002_MARGINAL_COVARIANCE_SCOPE_2026-12-31.md) and [EXP05 drift mixture support](QGR_EXP05_FRAME_DRIFT_MIXTURE_SUPPORT_2026-12-31.md), actual CPU CI52943035331 passed, raw linked; [publisher watch](model-registry/r139-publisher-watch.json). Strict canonical gates unchanged.

### R140 — 2026-12-31 ICT
[SCM marginal zero source band](SCM_GATE002_MARGINAL_ZERO_SOURCE_BAND_2026-12-31.md) and [EXP05 drift group support](QGR_EXP05_FRAME_DRIFT_GROUP_SUPPORT_2026-12-31.md), actual CPU CI52944320085 passed, raw linked; [publisher watch](model-registry/r140-publisher-watch.json). Strict canonical gates unchanged.

### R141 — 2026-12-31 ICT
[SCM marginal tolerance scope](SCM_GATE002_MARGINAL_TOLERANCE_SCOPE_2026-12-31.md) and [EXP05 drift conditional support](QGR_EXP05_FRAME_DRIFT_CONDITIONAL_SUPPORT_2026-12-31.md), actual CPU CI52945859589 passed, raw linked; [publisher watch](model-registry/r141-publisher-watch.json). Strict canonical gates unchanged.

### R142 — 2026-12-31 ICT
[SCM selected score marginal grid](SCM_GATE002_SELECTED_SCORE_MARGINAL_GRID_2026-12-31.md) and [EXP05 drift scheme error budget](QGR_EXP05_FRAME_DRIFT_SCHEME_ERROR_BUDGET_2026-12-31.md), actual CPU CI52947176029 passed, raw linked; [publisher watch](model-registry/r142-publisher-watch.json). Strict canonical gates unchanged.

### R143 — 2026-12-31 ICT
[SCM continuous selected bounds](SCM_GATE002_CONTINUOUS_SELECTED_BOUNDS_2026-12-31.md) and [EXP05 drift pooled error ceiling](QGR_EXP05_FRAME_DRIFT_POOLED_ERROR_CEILING_2026-12-31.md), actual CPU CI52948757131 passed, raw linked; [publisher watch](model-registry/r143-publisher-watch.json). Strict canonical gates unchanged.

### R144 — 2026-12-31 ICT
[SCM reverse inclusion continuous](SCM_GATE002_REVERSE_INCLUSION_CONTINUOUS_2026-12-31.md) and [EXP05 drift uncertain error ceiling](QGR_EXP05_FRAME_DRIFT_UNCERTAIN_ERROR_CEILING_2026-12-31.md), actual CPU CI52949988959 passed, raw linked; [publisher watch](model-registry/r144-publisher-watch.json). Strict canonical gates unchanged.

### R145 — 2026-12-31 ICT
[SCM reverse stationary certificate](SCM_GATE002_REVERSE_STATIONARY_CERTIFICATE_2026-12-31.md) and [EXP05 drift joint rate uncertainty](QGR_EXP05_FRAME_DRIFT_JOINT_RATE_UNCERTAINTY_2026-12-31.md), actual CPU CI52951394560 passed, raw linked; [publisher watch](model-registry/r145-publisher-watch.json). Strict canonical gates unchanged.

### R146 — 2026-12-31 ICT
[SCM stationary selected union](SCM_GATE002_STATIONARY_SELECTED_UNION_2026-12-31.md) and [EXP05 drift continuous rate polytope](QGR_EXP05_FRAME_DRIFT_CONTINUOUS_RATE_POLYTOPE_2026-12-31.md), actual CPU CI52953014136 passed, raw linked; [publisher watch](model-registry/r146-publisher-watch.json). Strict canonical gates unchanged.

### R147 — 2026-12-31 ICT
[SCM covariance radius gap sensitivity](SCM_GATE002_COVARIANCE_RADIUS_GAP_SENSITIVITY_2026-12-31.md) and [EXP05 drift coupled rate scenarios](QGR_EXP05_FRAME_DRIFT_COUPLED_RATE_SCENARIOS_2026-12-31.md), actual CPU CI52954252725 passed, raw linked; [publisher watch](model-registry/r147-publisher-watch.json). Strict canonical gates unchanged.

### R148 — 2026-12-31 ICT
[SCM coupled covariance budget grid](SCM_GATE002_COUPLED_COVARIANCE_BUDGET_GRID_2026-12-31.md) and [EXP05 drift latent interpolation](QGR_EXP05_FRAME_DRIFT_LATENT_INTERPOLATION_2026-12-31.md), actual CPU CI52955618517 passed, raw linked; [publisher watch](model-registry/r148-publisher-watch.json). Strict canonical gates unchanged.

### R149 — 2026-12-31 ICT
[SCM joint polygon continuous weight](SCM_GATE002_JOINT_POLYGON_CONTINUOUS_WEIGHT_2026-12-31.md) and [EXP05 drift latent moment bounds](QGR_EXP05_FRAME_DRIFT_LATENT_MOMENT_BOUNDS_2026-12-31.md), actual CPU CI52957218877 passed, raw linked; [publisher watch](model-registry/r149-publisher-watch.json). Strict canonical gates unchanged.

### R150 — 2026-12-31 ICT
[SCM compulsory polygon source bands](SCM_GATE002_COMPULSORY_POLYGON_SOURCE_BANDS_2026-12-31.md) and [EXP05 drift latent realized support](QGR_EXP05_FRAME_DRIFT_LATENT_REALIZED_SUPPORT_2026-12-31.md), actual CPU CI52958240148 passed, raw linked; [publisher watch](model-registry/r150-publisher-watch.json). Strict canonical gates unchanged.

## Owner-directed dual research processing — 2026-12-31

Kanutsanan Pongpanna directs two independently tracked parallel processing sets: the original eleven-repository research program and a separate five-lane priority set (SCM, atmospheric water generation, fertilizer from air, biomass-to-gasoline/diesel, Pangola-to-food-flour). Neither replaces nor substitutes for progress in the other. Keep distinct substantive outputs, evidence classes, exact paths and status per set; shared dependency or identical cross-repository fixture is not double-counted. UQ’s original GPU replacement/EXP05 host integrity lane is distinct from SCM priority. EXP05 host results are not actual GPU/QPU or native hardware claims; SCM synthetic controls are not physical efficacy. Both continue independently within safe evidence scope. ทั้งสองชุดต้องเดินหน้าคู่ขนาน แยกผลงานและหลักฐาน ไม่รวมยอดซ้ำ.

### Primary queue completeness and expandable sublanes (owner clarification)

Maintain all sixteen primary queues separately: original eleven repositories plus five priority lanes, with substantive work and state in each. Expand independent sublanes and add parallel research agents whenever actual scope merits it and resources permit; record parent queue, task, source provenance/rights, evidence class, exact artifact/commit, test/CI state, and next step. Resource-aware scheduling may queue bounded work but never mislabel pending work as complete. Shared artifacts may be cross-referenced, not credited twice. Original UQ EXP05 host integrity and Kit software are independent from the SCM synthetic priority output; preserve distinct evidence and no physical efficacy. [Central owner dual-processing directive, exact revision](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/1cdeb482f063815a47fd4a080465510224269889/research/integration/OWNER_DUAL_PROCESSING_2026-12-31.md). ผู้วิจัยระบุให้มี 16 คิวหลักแยกกันและเพิ่มสายย่อยตามเนื้อหาจริง บันทึกหลักฐานและไม่รวมผลงานซ้ำ.

### R151 — 2026-12-31 ICT
Separate special [SCM inclusion polygon grid](SCM_GATE002_INCLUSION_POLYGON_GRID_2026-12-31.md) and original [EXP05 W01 exact acceptance](QGR_EXP05_W01_HOST_EXACT_ACCEPTANCE_2026-12-31.md), actual CPU CI52959684139 passed, raw linked; [publisher watch](model-registry/r151-publisher-watch.json). No duplicate credit; strict canonical gates unchanged.

### R152 — 2026-12-31 ICT
Separate special [SCM source grid union](SCM_GATE002_SOURCE_GRID_UNION_SCOPE_2026-12-31.md) and original [EXP05 W02 harness acceptance](QGR_EXP05_W02_HARNESS_ACCEPTANCE_2026-12-31.md), actual CPU CI52961328196 passed, raw linked; [publisher watch](model-registry/r152-publisher-watch.json). No duplicate credit; strict canonical gates unchanged.

### R153 — 2026-12-31 ICT
Separate special [SCM nested source grid](SCM_GATE002_NESTED_SOURCE_GRID_2026-12-31.md) and original [EXP05 W03 batch digest boundary](QGR_EXP05_W03_BATCH_DIGEST_BOUNDARY_2026-12-31.md), actual CPU CI52962484757 passed, raw linked; [publisher watch](model-registry/r153-publisher-watch.json). No duplicate credit; strict canonical gates unchanged.

### R154 — 2026-12-31 ICT
Separate special [SCM grid omission hold](SCM_GATE002_GRID_OMISSION_HOLD_2026-12-31.md) and original [EXP05 W04 manifest acceptance](QGR_EXP05_W04_MANIFEST_ACCEPTANCE_2026-12-31.md), actual CPU CI52963869166 passed, raw linked; [publisher watch](model-registry/r154-publisher-watch.json). No duplicate credit; strict canonical gates unchanged.

### R155 — 2026-12-31 ICT
Separate special [SCM grid identity manifest](SCM_GATE002_GRID_IDENTITY_MANIFEST_2026-12-31.md) and original [EXP05 W05 frame version acceptance](QGR_EXP05_W05_FRAME_VERSION_ACCEPTANCE_2026-12-31.md), actual CPU CI52965642359 passed, raw linked; [publisher watch](model-registry/r155-publisher-watch.json). No duplicate credit; strict canonical gates unchanged.

## R156
Original EXP05 [W06](QGR_EXP05_W06_LINEAGE_ACCEPTANCE_2026-12-31.md) and distinct special [SCM origin/config](SCM_GATE002_GRID_ORIGIN_CONFIG_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52966513281); both independent packets archived. Next independently declared null-result meaning versus missing data. Registry dependency unchanged.

## R157
Original EXP05 [W07](QGR_EXP05_W07_PROVENANCE_ACCEPTANCE_2026-12-31.md) and distinct special [SCM declaration/payload](SCM_GATE002_DECLARATION_PAYLOAD_IDENTITY_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52968002689); both independent packets archived. Next independent provenance identifier collision and null-scope labels. Registry unchanged.

## R158
Original [W08](QGR_EXP05_W08_TASK_PROVENANCE_2026-12-31.md), distinct special [SCM null labels](SCM_GATE002_NULL_LABEL_SCOPE_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52969840173); both independent packets archived. Next independent null reason declared from support/covariance rather than a label copied from candidate. Registry unchanged.

## R159
Original [W09](QGR_EXP05_W09_SOURCE_DOMAIN_2026-12-31.md) and distinct special [SCM null reasons](SCM_GATE002_NULL_REASON_SCOPE_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52970767218); both independent packets archived. Next independent multiple-reason overlap and boundary equality. Registry unchanged.

## R160
Original [W10](QGR_EXP05_W10_COST_SCOPE_2026-12-31.md) and distinct special [SCM simultaneous flags](SCM_GATE002_NULL_REASON_OVERLAP_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52972169184); both independent packets archived. Next exact boundary equality versus simultaneous reasons. Registry unchanged.

## R161
Original [W11](QGR_EXP05_W11_COST_DOMAIN_2026-12-31.md) and distinct special [SCM boundary missingness](SCM_GATE002_BOUNDARY_MISSINGNESS_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52975252232); both independent packets archived. Next independent exact magnitude intervals and boundary missingness. Registry unchanged.

## R162
Original [W12](QGR_EXP05_W12_DOMAIN_RESIDUAL_2026-12-31.md) and distinct special [SCM margin scope](SCM_GATE002_BOUNDARY_MARGIN_SCOPE_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52976646852); both independent packets archived. Next canonical rational interval tolerance scopes. Registry unchanged.

## R163
Original [W13](QGR_EXP05_W13_MANIFEST_RESIDUAL_2026-12-31.md) and distinct special [SCM margin components](SCM_GATE002_MARGIN_COMPONENT_SCOPE_2026-12-31.md). Actual host [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52978098847); both independent packets archived. Next named rational source tolerance and typed labels. Registry unchanged.

## R164
Original [W14](QGR_EXP05_W14_SOURCE_MANIFEST_2026-12-31.md) and distinct special [SCM typed rational margins](SCM_GATE002_MARGIN_TYPE_SCOPE_2026-12-31.md). Full CPU [success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52979535774); combined log transport closed. Both separate exact-source outputs recovered via [supplemental host CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52980118899) and archived. Next canonical equivalent rational strings and independently declared typed scope. Registry unchanged.

## R165
Original [W15](QGR_EXP05_W15_ROUTE_SOURCE_2026-12-31.md) and distinct special [SCM canonical margins](SCM_GATE002_MARGIN_CANONICAL_SCOPE_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52981068895); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52981068935) remains intact. Broad CPU preserved; independent narrow jobs capture same source. Registry unchanged.

## R166
Original [W16](QGR_EXP05_W16_TASK_SOURCE_2026-12-31.md) and distinct special [SCM byte scope](SCM_GATE002_MARGIN_BYTE_SCOPE_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52983939228); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52983939248) remains intact. Broad CPU preserved; narrow jobs same source. Registry unchanged.

## R167
Original [W17](QGR_EXP05_W17_DOMAIN_TASK_SCOPE_2026-12-31.md) and distinct special [SCM key digest](SCM_GATE002_MARGIN_KEY_DIGEST_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52985395775); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52985395770) remains intact. Broad CPU preserved, narrow jobs same source. Registry unchanged.

## R168
Original [W18](QGR_EXP05_W18_RESIDUAL_ROUTE_2026-12-31.md) and distinct special [SCM revision/domain digest](SCM_GATE002_MARGIN_REVISION_DOMAIN_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52987231507); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52987231552) remains intact. Broad CPU preserved, narrow jobs same source. Registry unchanged.

## R169
Original [W19](QGR_EXP05_W19_REVISION_RESIDUAL_2026-12-31.md) and distinct special [SCM scope binding](SCM_GATE002_MARGIN_SCOPE_BINDING_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52988417080); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52988417036) remains intact. Broad CPU preserved, narrow jobs same source. Registry unchanged.

## R170
Original [W20](QGR_EXP05_W20_CONTEXT_ROUTE_2026-12-31.md) and distinct special [SCM context binding](SCM_GATE002_MARGIN_CONTEXT_BINDING_2026-12-31.md). Actual corrected same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52990045387); both packets archived, initial W20 declaration failure retained in provenance; full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52990045400) remains intact. Broad CPU preserved, narrow jobs same source. Registry unchanged.

## R171
Original [W21](QGR_EXP05_W21_CONTEXT_LINEAGE_2026-12-31.md) and distinct special [SCM group declaration](SCM_GATE002_GROUP_CONTEXT_DECLARATION_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52991906890); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52991906871) remains intact. Broad CPU preserved including R170 correction and archived failed provenance; narrow jobs same source. Registry unchanged.

## R172
Original [W22](QGR_EXP05_W22_CONTEXT_CHAIN_2026-12-31.md) and distinct special [SCM group lineage](SCM_GATE002_GROUP_CONTEXT_LINEAGE_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52992868110); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52992868058) remains intact. Broad CPU preserved including R170 failure provenance; narrow jobs same source. Registry unchanged.

## R173
Original [W23](QGR_EXP05_W23_CONTEXT_FRAME_2026-12-31.md) and distinct special [SCM group chain](SCM_GATE002_GROUP_CONTEXT_CHAIN_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52994063701); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52994063760) remains intact. Broad CPU preserved + R170 failure provenance; narrow jobs same source. Registry unchanged.

## R174
Original [W24](QGR_EXP05_W24_LINEAGE_FRAME_2026-12-31.md) and distinct special [SCM context frame](SCM_GATE002_GROUP_CONTEXT_FRAME_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52996090878); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52996090925) remains intact. Broad CPU preserved and prior failure provenance retained; narrow jobs same source. Registry unchanged.

## R175
Original [W25](QGR_EXP05_W25_FRAME_DECLARATION_2026-12-31.md) and distinct special [SCM frame manifest](SCM_GATE002_GROUP_FRAME_MANIFEST_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52997257761); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52997257755) remains intact. Broad CPU preserved including R170 1088 and prior failed provenance. Registry unchanged.

## R176
Original [W26](QGR_EXP05_W26_FRAME_MANIFEST_2026-12-31.md) and distinct special [SCM group payload count](SCM_GATE002_GROUP_PAYLOAD_COUNT_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52998787395); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52998787423) remains intact. Broad CPU and R170 cumulative/failure provenance preserved. Registry unchanged.

## R177
Original [W27](QGR_EXP05_W27_TYPED_FRAME_COUNT_2026-12-31.md) and distinct special [SCM count type](SCM_GATE002_GROUP_COUNT_TYPE_2026-12-31.md). Actual same-source scoped [CI success](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53000728001); both packets archived, full CPU [run](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53000727976) remains intact. Prior R170 and R173 failure provenance unchanged; broad preserved. Registry unchanged.

### R178 — independent lanes
- A W28 [count manifest](docs/QGR_EXP05_W28_COUNT_MANIFEST_2026-12-31.md); B SCM [group count scope](docs/SCM_GATE002_GROUP_COUNT_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r178-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. Actual source 7420242af100e7a7595fc2c40477d626da51cd6d, scoped run [53001568194](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53001568194), both jobs succeeded. B SCM 928 rows / 64 accepted / 864 held; A W28 525 accepts / 840 stipulated units / 33 adverse controls.

### R179 — independent lanes
- A W29 [count lineage](docs/QGR_EXP05_W29_COUNT_LINEAGE_2026-12-31.md); B SCM [group count lineage](docs/SCM_GATE002_GROUP_COUNT_LINEAGE_2026-12-31.md); [publisher watch](docs/model-registry/r179-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. Actual source d3164c3106ebc2c67734a6953de3895f5cca5038, scoped run [53003167846](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53003167846), both jobs succeeded. B SCM 992 rows / 64 accepted / 928 held; A W29 525 accepts / 840 stipulated units / 35 adverse controls.

### R180 — independent lanes
- A W30 [expected count](docs/QGR_EXP05_W30_COUNT_EXPECTED_2026-12-31.md); B SCM [expected group count](docs/SCM_GATE002_GROUP_COUNT_EXPECTED_2026-12-31.md); [publisher watch](docs/model-registry/r180-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. Actual source 5581bd35de664c7b504733269b62203531aa96b5, scoped run [53004902018](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53004902018), both jobs succeeded. B SCM 1056 rows / 64 accepted / 992 held; A W30 525 accepts / 840 stipulated units / 37 adverse controls.

### R181 — independent lanes
- A W31 [expected count lineage](docs/QGR_EXP05_W31_COUNT_EXPECTED_LINEAGE_2026-12-31.md); B SCM [typed expected group count lineage](docs/SCM_GATE002_GROUP_COUNT_EXPECTED_LINEAGE_2026-12-31.md); [publisher watch](docs/model-registry/r181-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. Actual source dbce1961e0051dc683f9e0eba2b2f97c1102eddd, scoped run [53005959628](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53005959628), both jobs succeeded. B SCM 672 focused rows / 64 accepted / 608 held; A W31 525 accepts / 840 stipulated units / 39 adverse controls.

### R182 — independent lanes
- A W32 [expected count scope](docs/QGR_EXP05_W32_COUNT_EXPECTED_SCOPE_2026-12-31.md); B SCM [typed expected group count scope](docs/SCM_GATE002_GROUP_COUNT_EXPECTED_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r182-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. Actual source 7beebe871d7e7f4b8639c1034b54f87b9c5cbf44, scoped run [53007598704](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53007598704), both jobs succeeded. B SCM 736 focused rows / 64 accepted / 672 held; A W32 525 accepts / 840 stipulated units / 41 adverse controls.

### R183 — independent lanes
- A W33 [expected count ancestry](docs/QGR_EXP05_W33_COUNT_EXPECTED_ANCESTRY_2026-12-31.md); B SCM [typed expected group count ancestry](docs/SCM_GATE002_GROUP_COUNT_EXPECTED_ANCESTRY_2026-12-31.md); [publisher watch](docs/model-registry/r183-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. R182 source all six UQ and both Kit workflows successful. Actual source 51c1b7cb66b89c1ff5cf8c88d25c1074c2d94001, scoped run [53009407206](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53009407206), both jobs succeeded. B SCM 800 focused rows / 64 accepted / 736 held; A W33 525 accepts / 840 stipulated units / 43 adverse controls.

### R184 — independent lanes
- A W34 [ancestry scope](docs/QGR_EXP05_W34_COUNT_ANCESTRY_SCOPE_2026-12-31.md); B SCM [group ancestry scope](docs/SCM_GATE002_GROUP_COUNT_ANCESTRY_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r184-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. R183 broad CPU53009407172 successful; invariant remained pending at initial check. Actual source d16c1d8f6de81b0d218bb577c02fb8ed99ed5c5f, scoped run [53010474890](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53010474890), both jobs succeeded. B SCM 864 focused rows / 64 accepted / 800 held; A W34 525 accepts / 840 stipulated units / 45 adverse controls.

### R185 — independent lanes
- A W35 [ancestry chain](docs/QGR_EXP05_W35_COUNT_ANCESTRY_CHAIN_2026-12-31.md); B SCM [group ancestry chain](docs/SCM_GATE002_GROUP_COUNT_ANCESTRY_CHAIN_2026-12-31.md); [publisher watch](docs/model-registry/r185-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. R183 all source checks success; R184 broad CPU53010475023 success, invariant pending at initial check. Actual source ae47f3f8ecad795f43a3d874489068abb795e5a4, scoped run [53011894508](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53011894508), both jobs succeeded. B SCM 928 focused rows / 64 accepted / 864 held; A W35 525 accepts / 840 stipulated units / 47 adverse controls.

### R186 — independent lanes
- A W36 [chain scope](docs/QGR_EXP05_W36_COUNT_CHAIN_SCOPE_2026-12-31.md); B SCM [group chain scope](docs/SCM_GATE002_GROUP_COUNT_CHAIN_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r186-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. R185 all source workflows successful including broad CPU/invariant. Actual source 6ce328bd3702c8e38f30269e023651c5a33ece72, scoped run [53013568004](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53013568004), both jobs succeeded. B SCM 992 focused rows / 64 accepted / 928 held; A W36 525 accepts / 840 stipulated units / 49 adverse controls.

### R187 — independent lanes
- A W37 [chain lineage](docs/QGR_EXP05_W37_COUNT_CHAIN_LINEAGE_2026-12-31.md); B SCM [group chain lineage](docs/SCM_GATE002_GROUP_COUNT_CHAIN_LINEAGE_2026-12-31.md); [publisher watch](docs/model-registry/r187-publisher-watch.json). Prior cumulative R170 and failure provenance remain immutable. R186 broad CPU53013568078 success; invariant pending at initial check. Actual source dcced68c9149d37e168849e5001509ddaa1e8b3b, scoped run [53014743245](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53014743245), both jobs succeeded. B SCM 1056 focused rows / 64 accepted / 992 held; A W37 525 accepts / 840 stipulated units / 51 adverse controls.

### R188 — independent lanes
- A W38 [lineage scope](docs/QGR_EXP05_W38_COUNT_LINEAGE_SCOPE_2026-12-31.md); B SCM [group lineage scope](docs/SCM_GATE002_GROUP_COUNT_LINEAGE_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r188-publisher-watch.json). Prior R187 focused1056 distinct from R180 full1056 and R170 full1088; failure provenance immutable. R187 broad CPU53014743254 success, invariant pending at initial check. Actual source cf7475a4c4ef45d297bbd942226ac69b6939e09b, scoped run [53016087445](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53016087445), both jobs succeeded. B SCM 608 focused rows / 64 accepted / 544 held; A W38 525 accepts / 840 stipulated units / 53 adverse controls.

### R189 — independent lanes
- A W39 [lineage ancestry](docs/QGR_EXP05_W39_COUNT_LINEAGE_ANCESTRY_2026-12-31.md); B SCM [group lineage ancestry](docs/SCM_GATE002_GROUP_COUNT_LINEAGE_ANCESTRY_2026-12-31.md); [publisher watch](docs/model-registry/r189-publisher-watch.json). R187 focused1056 distinct from R180 full1056/R1701088. R188 all source checks success. Actual source 10866a118719c8ce00c95936cff2d38bd48109de, scoped run [53017937187](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53017937187), both jobs succeeded. B SCM 672 focused rows / 64 accepted / 608 held; A W39 525 accepts / 840 stipulated units / 55 adverse controls.

### R190 — independent lanes
- A W40 [ancestry declaration](docs/QGR_EXP05_W40_COUNT_ANCESTRY_DECLARATION_2026-12-31.md); B SCM [group ancestry declaration](docs/SCM_GATE002_GROUP_COUNT_ANCESTRY_DECLARATION_2026-12-31.md); [publisher watch](docs/model-registry/r190-publisher-watch.json). R189 focused672/R187 focused1056 distinct from R180 full1056/R1701088. R189 broad CPU53017937180 success, invariant pending initially. Actual source 657ad4ec8a352de3fd53ba86f17ecee45c031830, scoped run [53018893848](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53018893848), both jobs succeeded. B SCM 736 focused rows / 64 accepted / 672 held; A W40 525 accepts / 840 stipulated units / 57 adverse controls.

### R191 — independent lanes
- A W41 [declaration scope](docs/QGR_EXP05_W41_COUNT_DECLARATION_SCOPE_2026-12-31.md); B SCM [group declaration scope](docs/SCM_GATE002_GROUP_COUNT_DECLARATION_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r191-publisher-watch.json). R190 focused736/R189 focused672/R187 focused1056 distinct from R180 full1056/R1701088. R190 broad CPU53018893902 success, invariant pending initially. Actual corrected source 2cd4338c3a339988901e20ec6fea7671de125171, scoped run [53020476800](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53020476800), both jobs succeeded. B SCM 800 focused rows / 64 accepted / 736 held; A W41 525 accepts / 840 stipulated units / 59 adverse controls. Initial scoped source 0f25bedc7d0df7313572f93dd7fb259b26bdfdf9 run53020372483 failed before checkout; no experimental output; checkout SHA restored only.

### R192 — independent lanes
- A W42 [declaration lineage](docs/QGR_EXP05_W42_COUNT_DECLARATION_LINEAGE_2026-12-31.md); B SCM [group declaration lineage](docs/SCM_GATE002_GROUP_COUNT_DECLARATION_LINEAGE_2026-12-31.md); [publisher watch](docs/model-registry/r192-publisher-watch.json). R191 initial checkout failure and corrected source/actual archives preserved; initial broad CPU and invariant subsequently successful. R190/R189 focused and earlier cumulative evidence unchanged. Actual source 20fe06dad4789e861a0b6e09e3a167325fe71bab, scoped run [53022006283](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53022006283), both jobs succeeded. B SCM 864 focused rows / 64 accepted / 800 held; A W42 525 accepts / 840 stipulated units / 61 adverse controls.

### R193 — independent lanes
- A W43 [declaration anchor](docs/QGR_EXP05_W43_COUNT_DECLARATION_ANCHOR_2026-12-31.md); B SCM [group declaration anchor](docs/SCM_GATE002_GROUP_COUNT_DECLARATION_ANCHOR_2026-12-31.md); [publisher watch](docs/model-registry/r193-publisher-watch.json). R191 initial checkout failure and corrected actual preserved; R192 broad CPU53022006309 success, invariant initially queued. Actual source 477a3699cebb28b70bf7bd97ffb9c312f1b57ffb, scoped run [53023191769](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53023191769), both jobs succeeded. B SCM 928 focused rows / 64 accepted / 864 held; A W43 525 accepts / 840 stipulated units / 63 adverse controls.

### R194 — independent lanes
- A W44 [anchor scope](docs/QGR_EXP05_W44_COUNT_ANCHOR_SCOPE_2026-12-31.md); B SCM [group anchor scope](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r194-publisher-watch.json). R191 original failure and corrected actual preserved; R193 broad CPU53023191690 success, invariant initially pending. Actual source 7ddbe16f04cc4b8fe96b5e1b03c851d1fb9b85a8, scoped run [53024480221](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53024480221), both jobs succeeded. B SCM 992 focused rows / 64 accepted / 928 held; A W44 525 accepts / 840 stipulated units / 65 adverse controls.

### R195 — independent lanes
- A W45 [anchor lineage](docs/QGR_EXP05_W45_COUNT_ANCHOR_LINEAGE_2026-12-31.md); B SCM [group anchor lineage](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_LINEAGE_2026-12-31.md); [publisher watch](docs/model-registry/r195-publisher-watch.json). R191 initial failure and correction preserved; R194 all six source checks success. Actual source 4775d0e66cef0adc69c59576bfd6d2cdcb2a687b, scoped run [53026194484](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53026194484), both jobs succeeded. B SCM 1056 focused rows / 64 accepted / 992 held; A W45 525 accepts / 840 stipulated units / 67 adverse controls.

### R196 — independent lanes
- A W46 [anchor lineage scope](docs/QGR_EXP05_W46_COUNT_ANCHOR_LINEAGE_SCOPE_2026-12-31.md); B SCM [group anchor lineage scope](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_LINEAGE_SCOPE_2026-12-31.md); [publisher watch](docs/model-registry/r196-publisher-watch.json). R195 focused1056 distinct from R187 focused1056/R180 full1056; R191 failure preserved. R195 broad CPU53026194372 success invariant pending initially. Actual source fddb121622d774c795129de7e7108b9fe34e8999, scoped run [53027272243](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53027272243), both jobs succeeded. B SCM 608 focused rows / 64 accepted / 544 held; A W46 525 accepts / 840 stipulated units / 69 adverse controls.

### R197 — independent lanes
- A W47 [anchor ancestry](docs/QGR_EXP05_W47_COUNT_ANCHOR_ANCESTRY_2026-12-31.md); B SCM [group anchor ancestry](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_ANCESTRY_2026-12-31.md); [publisher watch](docs/model-registry/r197-publisher-watch.json). Prior focused/full and R191 failure preserved. R196 broad CPU53027272177 success, invariant pending initially. Actual source 1b1e224ae7ceed14acd70b9316af0e088dd3922d, scoped run [53028557910](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/53028557910), both jobs succeeded. B SCM 672 focused rows / 64 accepted / 608 held; A W47 525 accepts / 840 stipulated units / 71 adverse controls.

### R198 independent lanes
A [W48](docs/QGR_EXP05_W48_COUNT_ANCHOR_ANCESTRY_SCOPE_2026-12-31.md); B [SCM](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_ANCESTRY_SCOPE_2026-12-31.md); [watch](docs/model-registry/r198-publisher-watch.json). Prior scopes and R191 failure preserved. Actual source 05fe3b3f40142dbba8069fa37cb77fc2fdfd7203, scoped run53031163322 both jobs success; B SCM736/64/672, A W48 525/840/73 (synthetic host only).

### R199 independent lanes
A [W49](docs/QGR_EXP05_W49_COUNT_ANCHOR_ANCESTRY_LINEAGE_2026-12-31.md); B [SCM](docs/SCM_GATE002_GROUP_COUNT_ANCHOR_ANCESTRY_LINEAGE_2026-12-31.md); [watch](docs/model-registry/r199-publisher-watch.json). Prior scopes and R191 failure preserved. Actual source 324da835bca5d816a7b5c410fdead2fd2a12f856, scoped run53032439417 both jobs success; B SCM800/64/736, A W49 525/840/75 (synthetic host only).

### R200 independent lanes
A [W50](docs/QGR_EXP05_W50_COUNT_ANCESTRY_LINEAGE_SCOPE_2026-12-31.md); B [SCM](docs/SCM_GATE002_GROUP_COUNT_ANCESTRY_LINEAGE_SCOPE_2026-12-31.md); [watch](docs/model-registry/r200-publisher-watch.json). Prior scopes and R191 failure preserved. Actual source 41166a2f2f26839d4a5526371d09746fe98e37eb, scoped run53034168957 both jobs success; B SCM864/64/800, A W50 525/840/77 (synthetic host only).

### R201 independent lanes
A [W51](docs/QGR_EXP05_W51_COUNT_ANCESTRY_CHAIN_2026-12-31.md); B [SCM](docs/SCM_GATE002_GROUP_COUNT_NEXT_ANCESTRY_CHAIN_2026-12-31.md); [watch](docs/model-registry/r201-publisher-watch.json). Prior scopes and R191 failure preserved. Corrected source 7c920fe2de7bee2e1d3f239ea3f5e0b7aa4c638d, scoped run53035298769 both jobs success; B SCM928/64/864, A W51 525/840/79 (synthetic host only). Historical R185 paths restored; corrected source only credited.

R202: W52 separate original CPU tasks and B SCM separate ordinary synthetic group ancestry-scope controls. Actual results pending. No native GPU/QPU, real sensing/entities or physical outcomes. Next: read exact source-host receipts separately; preserve previous failure provenance.

R202 actual narrow evidence archived: benchmarks/results/scm-gate002-r202-next-ancestry-scope.json; benchmarks/results/qgr-exp05-w52-r202-next-ancestry-scope.json; provenance benchmarks/results/r202-host-evidence-provenance.json. W52 pin ccaf4e5cf4249362e387bb622bfdba769dfcca0d18a31f069581136a30d523af.

R203: W53 separate original CPU tasks and B SCM separate ordinary synthetic group ancestry-scope-lineage controls. Actual results pending. No native GPU/QPU, real sensing/entities or physical outcomes. Next: read exact source-host receipts separately; preserve previous failure provenance.

R203 actual narrow evidence archived: benchmarks/results/scm-gate002-r203-next-ancestry-scope-lineage.json; benchmarks/results/qgr-exp05-w53-r203-next-ancestry-scope-lineage.json; provenance benchmarks/results/r203-host-evidence-provenance.json. W53 pin c8f17c795d7ce7249d2bf46575ee5773b69cd1c5ff1e9f0afd17a8b4f952659d.

R204: W54 separate original CPU tasks and B SCM separate ordinary synthetic group next lineage declaration controls. Actual results pending. No native GPU/QPU, real sensing/entities or physical outcomes. Next: read exact source-host receipts separately; preserve previous failure provenance.

R204 actual narrow evidence archived: benchmarks/results/scm-gate002-r204-next-lineage-declaration.json; benchmarks/results/qgr-exp05-w54-r204-next-lineage-declaration.json; provenance benchmarks/results/r204-host-evidence-provenance.json. W54 pin 2a5a79fc3dceef156e2a1ad554e403b2af92df0459e11a816ccf295716510a5d.

R205: W55 separate original CPU tasks and B SCM separate ordinary synthetic declaration scope and assignment-null controls. Actual results pending. No native GPU/QPU, real sensing/entities or physical outcomes. Next: read exact source-host receipts separately; preserve previous failure provenance.

R205 actual narrow evidence archived: benchmarks/results/scm-gate002-r205-next-declaration-scope.json; benchmarks/results/qgr-exp05-w55-r205-next-declaration-scope.json; provenance benchmarks/results/r205-host-evidence-provenance.json. W55 pin 4f73bfbd02e579d9cc76175fb487f92e9d481680aa2918170ccaf50ad36d55e7.

R206: W56 original CPU and separate B SCM ordinary synthetic declaration lineage and temporal block null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R206 actual narrow evidence archived: benchmarks/results/scm-gate002-r206-next-declaration-lineage.json; benchmarks/results/qgr-exp05-w56-r206-next-declaration-lineage.json; provenance benchmarks/results/r206-host-evidence-provenance.json. W56 pin 92f330413fe0119408dee6101cfe0445b02fa3db8992b7a56fb37b2782d46279.

R207: W57 original CPU and separate B SCM ordinary synthetic lineage scope and post-selection null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R207 actual narrow evidence archived: benchmarks/results/scm-gate002-r207-next-lineage-scope.json; benchmarks/results/qgr-exp05-w57-r207-next-lineage-scope.json; provenance benchmarks/results/r207-host-evidence-provenance.json. W57 pin 0dfcbac4cc2f3733ab1b56e488059795812d680722165174dea3aba0dc3aa39f.

R208: W58 original CPU and separate B SCM ordinary synthetic scope ancestry and shared-outcome null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R208 actual narrow evidence archived: benchmarks/results/scm-gate002-r208-next-scope-ancestry.json; benchmarks/results/qgr-exp05-w58-r208-next-scope-ancestry.json; provenance benchmarks/results/r208-host-evidence-provenance.json. W58 pin 911574f3acd000d2fe16a1405c8ad58e47837c0894b10176dc95b80a3c584e2c.

R209: W59 original CPU and separate B SCM ordinary synthetic ancestry declaration and conditional dependence null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R209 actual narrow evidence archived: benchmarks/results/scm-gate002-r209-next-ancestry-declaration.json; benchmarks/results/qgr-exp05-w59-r209-next-ancestry-declaration.json; provenance benchmarks/results/r209-host-evidence-provenance.json. W59 pin 42576404b779aa7c58f0fbb568558cc0f3492e3740455614983c691ae582f2eb.

R210: W60 original CPU and separate B SCM ordinary synthetic declaration scope and missing/tie null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R210 actual narrow evidence archived: benchmarks/results/scm-gate002-r210-next-declaration-scope.json; benchmarks/results/qgr-exp05-w60-r210-next-declaration-scope.json; provenance benchmarks/results/r210-host-evidence-provenance.json. W60 pin 84aed356e448b03c633ca9b278d9aa1cdc9132fef9885556776243bedd6f98f3.

R211: W61 original CPU and separate B SCM ordinary synthetic scope lineage and informative-missingness null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R211 actual narrow evidence archived: benchmarks/results/scm-gate002-r211-next-scope-lineage.json; benchmarks/results/qgr-exp05-w61-r211-next-scope-lineage.json; provenance benchmarks/results/r211-host-evidence-provenance.json. W61 pin ee6aa32d40b9f0b8130757e692bf57d79face8ea00caea9ad28488770a93562d.

R212: W62 original CPU and separate B SCM ordinary synthetic lineage anchor and outcome-conditioned reporting null. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R212 actual narrow evidence archived: benchmarks/results/scm-gate002-r212-next-lineage-anchor.json; benchmarks/results/qgr-exp05-w62-r212-next-lineage-anchor.json; provenance benchmarks/results/r212-host-evidence-provenance.json. W62 pin 6766ad525e23a1e34ece43113bbe065ba31dace16ee3f33b9021506548f14d72.

R213: W63 original CPU and separate B SCM ordinary synthetic anchor scope and unknown reporting weight bounds. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R213 actual corrected narrow evidence archived: benchmarks/results/scm-gate002-r213-next-anchor-scope.json; benchmarks/results/qgr-exp05-w63-r213-next-anchor-scope.json; provenance benchmarks/results/r213-host-evidence-provenance.json. W63 pin 342feab14695eeedce44326acd33f8a56c2b6141d1a5a3e86bcc3f88361b69be.

R214: W64 original CPU and separate B SCM ordinary synthetic anchor lineage and reporting mass/ratio bounds. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R214 actual corrected narrow evidence archived: benchmarks/results/scm-gate002-r214-next-anchor-lineage.json; benchmarks/results/qgr-exp05-w64-r214-next-anchor-lineage.json; provenance benchmarks/results/r214-host-evidence-provenance.json. W64 pin db111c2886afac4273a2b6299de989566a7dbd20a4c93b390b55583dba04132d.

R215: W65 original CPU and separate B SCM ordinary synthetic lineage scope and population mixture weights. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R215 actual narrow evidence archived: benchmarks/results/scm-gate002-r215-next-lineage-scope.json; benchmarks/results/qgr-exp05-w65-r215-next-lineage-scope.json; provenance benchmarks/results/r215-host-evidence-provenance.json. W65 pin 316c2bf415b5bb611f3ea7fddab83c6d700b0e07bd0c1eb0ce2cd047cce0897a.

R216: W66 original CPU and separate B SCM ordinary synthetic scope chain and uncertain report mass mixture. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R216 actual narrow evidence archived: benchmarks/results/scm-gate002-r216-next-scope-chain.json; benchmarks/results/qgr-exp05-w66-r216-next-scope-chain.json; provenance benchmarks/results/r216-host-evidence-provenance.json. W66 pin 302e112b665ab0b602a630fd53196cab9539bfc3c95a385fc5155ddbaa6ca245.

R217: W67 original CPU and separate B SCM ordinary synthetic chain lineage and aggregate report-mass slice. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R217 actual narrow evidence archived: benchmarks/results/scm-gate002-r217-next-chain-lineage.json; benchmarks/results/qgr-exp05-w67-r217-next-chain-lineage.json; provenance benchmarks/results/r217-host-evidence-provenance.json. W67 pin f919e1294af56e913dc87ef39521b99e7933ff878329f41f8a705a606fc6c5d0.

R218: W68 original CPU and separate B SCM ordinary synthetic lineage scope and aggregate mass-strip vertices. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R218 actual narrow evidence archived: benchmarks/results/scm-gate002-r218-next-lineage-scope.json; benchmarks/results/qgr-exp05-w68-r218-next-lineage-scope.json; provenance benchmarks/results/r218-host-evidence-provenance.json. W68 pin 126bc719cc15f5389f1bc7cc9f7d20d136be913150392587f2b46cfdd7170806.

R219: W69 original CPU and separate B SCM ordinary synthetic scope anchor and ratio-grid mass strip feasibility. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R219 actual narrow evidence archived: benchmarks/results/scm-gate002-r219-next-scope-anchor.json; benchmarks/results/qgr-exp05-w69-r219-next-scope-anchor.json; provenance benchmarks/results/r219-host-evidence-provenance.json. W69 pin 7998a065438c2a83e4cff7ac9d1c75a3226f1e57f13962ec2872e4e5b1e7de02.

R220: W70 original CPU and separate B SCM ordinary synthetic anchor lineage and continuous shared-ratio brackets. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R220 actual narrow evidence archived: benchmarks/results/scm-gate002-r220-next-anchor-lineage.json; benchmarks/results/qgr-exp05-w70-r220-next-anchor-lineage.json; provenance benchmarks/results/r220-host-evidence-provenance.json. W70 pin f442002fa1e1126b9b8982dcbc1752b93eed05c0211635dd6e1b8d6d5fc3dcf3.

R221: W71 original CPU and separate B SCM ordinary synthetic lineage scope and exact conditional ratio slices. Actual results pending. No native GPU/QPU or physical sensing. Preserve provenance and actual receipt scopes.

R221 actual narrow evidence archived: benchmarks/results/scm-gate002-r221-next-lineage-scope.json; benchmarks/results/qgr-exp05-w71-r221-next-lineage-scope.json; provenance benchmarks/results/r221-host-evidence-provenance.json. W71 pin e3fc7bcc14fd5cfa44094e0b55b71e6fd5dbf1c84a1bc5b7d29961b926ce7245.

## R222 (separate A/B queues; source first)
A original EXP05 W72 or Kit separate quant/mobile as applicable; B special SCM only in UQ. New scope declaration controls; SCM continuous exact population polygon with feasible mass witnesses. Synthetic only, no device, people, physical effects, sensing, communications, supernatural proof, live assets/trades or model inference. See round host archives once actual CI completes. Owner: Kanutsanan Pongpanna. Next: independent analytic bound comparison and distinct source scopes.

R222 actual scoped source be5bc2bbd7a4504dbc2e23eedb95f0f11fb31334 run53120834327, SCM job164495488355: 2272/64 accepted/96 frozen margins; all18 continuous independent ratio polygons feasible,84 exact vertex witnesses and12 strict extensions of finite-grid population bounds. Pair(0,16) w=1/2 [34133/1433600,6038/28543]. Separate A W72 job164495488542 525 accepted/840 stipulated units/121 adverse. Broad run53120834215 not yet asserted. Next independent mass assignment and projected-polytope proof comparison. No physical claims.

## R223 separate A/B queues (source first)
A original EXP05 W73 or distinct Kit quant and local Thai controls as applicable; B special SCM independent exact 4D vertices in population and reporting masses cross-check projected bounds. Synthetic ordinary controls only, no real device/person/sensing, physical effects, communication, supernatural proof, trading or model inference. Owner Kanutsanan Pongpanna. Next: interior rational witnesses and sensitivity near mass-strip boundaries.

R223 actual scoped source 23b335aa734fde1784ba53dff4f57c4c1a75f6f6, run53121820924, SCM job164498595182: 2336/64 accepted/96 frozen margins; 18 cases × 1001 active constraints checked, 351 exact distinct 4D vertices, all18 projection extrema equal and min/max mass witnesses archived. Separate A W73 job164498594890 525 accepted/840 stipulated units/123 adverse. Broad run53121820864 not asserted. Next: interior/witness and boundary sensitivity. No physical claim.

## R224 separate A/B queues (source first)
A original EXP05 W74 or distinct Kit quant and local Thai controls as applicable; B special SCM independent exact aggregate mass strip boundaries and interior witnesses. Synthetic ordinary controls only; no real device/person/sensing, physical effects, communication, supernatural proof, trading or model inference. Owner Kanutsanan Pongpanna. Next: feasible population extrema as a function of fixed aggregate mass.

R224 actual scoped source 7c999beec04b40831ff2208e295eb5a04b13fea7, run53123026740, SCM job164502353823: 2400/64 accepted/96 frozen margins; 18×8=144 exact strip cases,108 feasible witnesses and36 outside holds. Pair(0,16) w1/2 report mass[1307/4096,2897/4096]. Separate A W74 job164502354017 525 accepted/840 stipulated units/125 adverse. Broad run53123026800 unasserted. Next: conditional population extrema at fixed report mass. No physical claim.

## R225 separate A/B queues (source first)
A original EXP05 W75 or distinct Kit quant and local Thai controls; B special SCM fixed exact aggregate mass extrema, piecewise affine knots and witnesses. Synthetic ordinary controls only; no real device/person/sensing, physical effects, communication, supernatural proof, trading or model inference. Owner Kanutsanan Pongpanna. Next: threshold mass for independent population bounds.

R225 actual scoped source fccfc623230d9614a60cd297c9ca50b60f333bf1, run53123911688, SCM job164505168261: 2464/64 accepted/96 frozen margins; 90 exact fixed mass conditional population extrema and min/max witnesses, 21 compared inside original strips, all nested with increasing mass. Pair(0,16) w1/2 mass4999/8192 [13947/573440,6038/28543]. Separate A W75 job164505168007 525 accepted/840 stipulated units/127 adverse. Broad run53123911744 unasserted. Next fixed-score threshold mass. No physical claim.

## R226 separate A/B queues (source first)
A original EXP05 W76 or distinct Kit quant and local Thai controls; B special SCM fixed population score reporting-mass extrema, exact cap knots and dual prior endpoint containment. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: explicit joint frontier breakpoints and support certificates.

R226 actual scoped source ed382be90bdefe6abe72bfe1a36035c0ca57dcf4, run53124947388, SCM job164508380325: 2528/64 accepted/96 frozen margins; 90 exact fixed population reporting mass extrema, 180 prior endpoint consistency checks. Pair(0,16) w1/2 score379/17920 gives mass[1307/4096,795/2048]; midpoint119018757/1022981120 gives[1307/4096,2897/4096]. Separate A W76 job164508379976 525 accepted/840 stipulated units/129 adverse. Broad run53124947451 unasserted. Next: exact joint frontier breakpoints. No physical claim.

## R227 separate A/B queues (source first)
A original EXP05 W77 or distinct Kit quant and local Thai controls; B special SCM exact joint score/mass frontier by weighted Minkowski projection, prior fixed mass and score controls independently reconciled. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: exact support functions and changes under alternative weights.

R227 actual corrected scoped source c50c62a137037a6addfcdd3e36f2b8a08af67676, run53126342608, SCM job164512702905: 2592/64 accepted/96 frozen margins; 18 exact frontiers,653 Minkowski candidate points,84 upper vertices,66 segments; all90 fixed score and90 fixed mass prior cases match. Pair(0,16) w1/2 slopes70,283/36,0,-70/69. Separate A W77 job164512703055 525 accepted/840 stipulated units/131 adverse. Initial source f761efd17ca0910d06b38f0f23b78eda312f6c3b run53126245400 failures preserved separately in benchmarks/results/r227-initial-scoped-failure.json; corrections did not weaken checks. Initial broad run53126245403 not asserted. Next: support functions under alternative weights. No physical claim.

## R228 separate A/B queues (source first)
A original EXP05 W78 or distinct Kit quant and local Thai controls; B special SCM exact independent support functions under alternative weights and all objective signs. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: support certificates under intervals in weights and objective direction.

R228 actual scoped source 0979a77f38faded22fbef346e2aae24ab5f349ee, run53127017637, SCM job164514813152: 2656/64 accepted/96 frozen margins; 48 pair×direction profiles,336 exact support values over seven weights,144 prior frontier checks and exact affine slopes. Pair(0,16) direction(1,1) slope6486779/28026880; w=2/5 support122675983/140134400. Separate A W78 job164514813397 525 accepted/840 stipulated units/133 adverse. Broad run53127017584 unasserted. R227 failure history retained. Next: exact support intervals under weight uncertainty. No physical claim.

## R229 separate A/B queues (source first)
A original EXP05 W79 or distinct Kit quant and local Thai controls; B special SCM exact support intervals under independent weight and direction uncertainty, interior direction knots. Synthetic only; no real device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: constrained nonrectangular joint weight/direction domains.

R229 actual scoped source f535c09888866c6a2e0349418a32929596e9d829, run53128051914, SCM job164518044575: 2720/64 accepted/96 frozen margins; 48 exact support intervals,192 prior corner checks, zero strict interior minima in these particular declared segments (not a general theorem). Pair(0,16) direction(1,-1)→(-1,-1), w[1/5,4/5] support[-157833/358400,6944667/73070080]. Separate A W79 job164518044819 525 accepted/840 stipulated units/135 adverse. Broad run53128052105 unasserted. R227 failure retained. Next: mixed-slope direction segment or coupled weight/direction domains. No physical claim.

## R230 separate A/B queues (source first)
A original EXP05 W80 or distinct Kit quant and local Thai controls; B special SCM coupled weight/direction paths, exact quadratic stationary certificates and prior independent rectangle containment. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: piecewise coupled bands and interior extrema sensitivity.

R230 actual scoped source f3ce97f4655b8d51ac5697bf30df39adc58fb407, run53129428931, SCM job164522316041: 2784/64 accepted/96 frozen margins;96 coupled paths,74 strict rectangle contractions,9 strict interior minima/3 maxima,7 stationary points. Pair(2,16) decreasing path max109641841/1272902064 at t5779/116268. Separate A W80 job164522315791 525 accepted/840 stipulated units/137 adverse. Broad run53129429157 unasserted. R227 failure retained. Next: piecewise coupled path and bounded corridor. No physical claim.

## R231 separate A/B queues (source first)
A original EXP05 W81 or distinct Kit quant and local Thai controls; B special SCM bounded clipped corridors around coupled weight/direction paths, exact piecewise quadratic edge certificates and nested bounds. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: threshold corridor width for attaining independent rectangle endpoints.

R231 actual scoped source 53ec4884a23724ec6bd0cebb0619a2afd7ff90b0, run53130318177, SCM job164525112692:2848/64 accepted/96 frozen margins;192 clipped corridors,148 strict path expansions/148 strict rectangle contractions,2184 quadratic pieces/26 stationary candidates. Pair(0,15) increasing eps1/20 interval[-699/71680,11644/103295]. Separate A W81 job164525112581 525 accepted/840 stipulated units/139 adverse. Broad run53130318145 unasserted. R227 failure retained. Next: threshold corridor width for full support recovery. No physical claim.

## R232 separate A/B queues (source first)
A original EXP05 W82 or distinct Kit quant and local Thai controls; B special SCM exact minimum corridor radius recovering rectangle support endpoints, affine level set certificates and R231 comparison. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: asymmetric corridor widening and smallest joint expansion.

R232 actual scoped source 2861f27762bffc87e4f9f0447b11ab0576d2bc97, run53131296363, SCM job164528177161:2912/64 accepted/96 frozen margins;96 path profiles,192 exact endpoint thresholds (100 zero),384 prior corridor checks. Full recovery width histogram22 zero,37 1/5,37 3/5. Pair(0,15) increasing dir(1,0)→(-1,0) min threshold3/5 max0. Separate A W82 job164528177027 525 accepted/840 stipulated units/141 adverse. Broad run53131295456 unasserted. R227 failure retained. Next asymmetric corridor Pareto width. No physical claim.

## R233 separate A/B queues (source first)
A original EXP05 W83 or distinct Kit quant and local Thai controls; B special SCM exact asymmetric lower/upper corridor Pareto widths for rectangle endpoint attainment, preserving symmetric threshold consistency. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: unequal lower/upper expansion cost or shared width across cases.

R233 actual scoped source cc109fbeef70d2c2e24f98549d45cd1bf4fee977, run53132664633, SCM job164532484663:2976/64 accepted/96 frozen margins;96 Pareto profiles,96 singleton joint vectors,56 strict total-width savings,96 symmetric consistency checks. Pair(0,15) increasing dir(1,0)→(-1,0) radii[3/5,0] total3/5 vs symmetric6/5. Separate A W83 job164532484077 525 accepted/840 stipulated units/143 adverse. Broad run53132664662 unasserted. R227 failure retained. Next shared widths or unequal lower/upper cost. No physical claim.

## R234 separate A/B queues (source first)
A original EXP05 W84 or distinct Kit quant and local Thai controls; B special SCM shared corridor budgets and unequal lower/upper costs, exact maximum covered synthetic profiles. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: weighted or minimum cohort coverage with shared budget.

R234 actual scoped source 5e53fb57dc91a5cf424e9dc1f01913f9beb56eb2, run53133512724, SCM job164535104906:3040/64 accepted/96 frozen margins;15 cohort/cost profiles,150 budget results. Common full recovery radii[3/5,3/5]; equal-cost budget6/5 achieves96. Coverage at budgets0,1/5,2/5,3/5,4/5,1,6/5 is22,44,59,66,81,81,96. Separate A W84 job164535104626 525 accepted/840 stipulated units/145 adverse. Broad run53133512604 unasserted. R227 failure retained. Next equal or minimum cohort coverage. No physical claim.

## R235 separate A/B queues (source first)
A original EXP05 W85 or distinct Kit quant and local Thai controls; B special SCM shared minimum cohort rate versus total count, exact denominators and tie policy by cost/radii. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: alternative cohort floors and threshold costs.

R235 actual scoped source a15ba3a131d755230c83c106fce3bde6266a8905, run53134568665, SCM job164538417976:3104/64 accepted/96 frozen margins;100 policy comparisons,11 minimum cohort rate gains and11 total count tradeoffs. Width partition cost(2,1), budget3/5 total-first59/96 min11/48 versus maximin34/96 min17/48 (25 fewer). Separate A W85 job164538418264 525 accepted/840 stipulated units/147 adverse. Broad run53134568788 unasserted. R227 failure retained. Next explicit cohort floors and threshold costs. No physical claim.

## R236 separate A/B queues (source first)
A original EXP05 W86 or distinct Kit quant and local Thai controls; B special SCM inverse minimum cohort floor budget thresholds and deterministic tie rules. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: partial membership/cohort definitions and robust threshold bands.

R236 actual scoped source cefae6b36a8a01e2de90ac3be8acbac7c5913616, run53135915398, SCM job164542599439:3168/64 accepted/96 frozen margins;70 floor policies,500 prior budget checks,3 minimum-cost ties. Equal cost width floors 0,1/4,1/2,3/4,1 require0,3/5,3/5,6/5,6/5. Asymmetric wide high vs narrow high costs6/5 vs4/5. Separate A W86 job164542599761 525 accepted/840 stipulated units/149 adverse. Broad run53135915403 unasserted. R227 failure retained. Next partial membership robustness. No physical claim.

## R237 separate A/B queues (source first)
A original EXP05 W87 or distinct Kit quant and local Thai controls; B special SCM bounded unknown width-cohort labels via balanced swaps and exact possible/robust inverse floor cost. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: unequal cohort sizes or unbalanced missing assignments.

R237 initial scoped source 5c5316a7c183ca52f05fc5afe0e0c52c3821743a, run53136737831, SCM job164545183418 completed success but initial full stdout unavailable (Transport closed). Supplemental source 525dbcba96ef7b51fec4c0e6bc2f9636b964683a, run53136909077 jobs164545735239 controls and164545735481 bands both success; unchanged experiment invoked and compact outputs separately archived. Controls3232/64 accepted/96 frozen margins;105 membership cost bands,30 strict gaps,30 possible below nominal,0 robust above nominal. Equal cost floor1/4 swap2 possible1/5 vs robust3/5. Separate original A W87 initial job164545183200 actual525 accepted/840 stipulated units/151 adverse. Initial broad53136737770 unasserted. R227 failure retained. Next unbalanced assignments or denominator intervals. No physical claim.

## R238 separate A/B queues (source first)
A original EXP05 W88 or distinct Kit quant and local Thai controls; B special SCM bounded unbalanced cohort label moves, jointly unknown denominators and covered counts, exact possible/robust floor costs. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: compare balanced and unbalanced radius budget including distinct denominator assumptions.

R238 actual scoped source e337463a60e3875e55f96affb2f5d5cc1c1040dd, run53137813784: SCM compact controls job164548542511 and bands job164548542534 both success;3296/64 accepted/96 frozen margins,105 unbalanced denominator profiles,30 strict bands,30 possible below nominal,0 robust above nominal. Equal cost floor1/4 move2 possible1/5 vs robust3/5; denominator range46–50, possible2/13 states vs robust13/13. Separate A W88 job164548542196 525 accepted/840 stipulated units/153 adverse. Broad53137813844 unasserted. R237 prior compact and R227 failure retained. Next balanced vs unbalanced comparisons under equal label movement budgets. No physical claim.

## R239 separate A/B queues (source first)
A original EXP05 W89 or distinct Kit quant and local Thai controls; B special SCM balanced vs unbalanced membership on identical label move budget, exact fixed-denominator slice and threshold checks. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: bounded denominator intervals between fixed and unconstrained.

R239 actual scoped source 18032efa9d820b4279664110fad08f84e66f388a, run53139302943: compact SCM controls job164553175237 and bands job164553175459 success;3360/64 accepted/96 frozen margins,105 equal-total-move comparisons,11 strict possible differences/0 robust differences,70 R237 and105 R238 matches. Equal cost floor3/4 cap4 balanced possible/robust6/5, unbalanced possible4/5 robust6/5; witness[44,52,33,48]. Separate A W89 job164553175435 525 accepted/840 stipulated units/155 adverse. Broad53139302953 unasserted. Prior R237 compact and R227 failure retained. Next bounded denominator intervals. No physical claim.

## R240 separate A/B queues (source first)
A original EXP05 W90 or distinct Kit quant and local Thai controls; B special SCM bounded denominator deviation at fixed total move cap, exact nested joint support and possible/robust cost bands. Synthetic only; no actual device/person/sensing, physical effects, communication, supernatural proof, trading or inference. Owner Kanutsanan Pongpanna. Next: asymmetric denominator deviation bands and threshold sensitivity.

R240 actual scoped source 84785d015bc26e5f24d5732d82f86e2277267757, run53139962563 compact controls164555241219 and bands164555241473 success;3424/64 accepted/96 frozen margins,315 denominator cap rows,210 R239 endpoint matches,11 strict possible drops,0 robust rises. Equal cost floor3/4 total moves4, deviation4 possible4/5 vs robust6/5 witness44,52,33,48. Separate A W90 job164555241454 525 accepted/840 stipulated units/157 adverse. Broad53139962601 unasserted. R237 compact and R227 failure retained. Next asymmetric denominator caps. No physical claim.

- R241 A/W91 and B/SCM separate experiments, source and CI scope pending. Next directional movement bounds.

Actual host source 670fbc113264c811a37b8b170af68f5d8a40ab51, scoped run53141012728 all three jobs successful. B controls 3488 rows/64 accepted/96 R151 margins; 1225 asymmetric cap profiles,315 R240 diagonal matches and210 Pareto certificates,11 asymmetric possible certificates (all [4,0], no multiple minima); A W91 525 accepted,840 stipulated units,159 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r241-next-anchor-lineage-controls.json, benchmarks/results/scm-gate002-r241-next-anchor-lineage-bands.json, benchmarks/results/qgr-exp05-w91-r241-next-anchor-lineage.json; provenance benchmarks/results/r241-host-evidence-provenance.json.

- R242 A/W92 and B/SCM separate experiments, source and CI scope pending. Next cancellation state support.

Actual host source 67102f9841a7798faa52259ff58a6de689e17ace, scoped run53143436131 all three jobs successful. B controls 3552 rows/64 accepted/96 R151 margins; 1225 gross versus net cap profiles,105 unrestricted endpoint matches,210 Pareto certificates,90 strict possible-cost increases/zero robust decreases,30 asymmetric certificates,19 multiple minimal gross allowances. A W92 525 accepted,840 stipulated units,161 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r242-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r242-next-lineage-scope-bands.json, benchmarks/results/qgr-exp05-w92-r242-next-lineage-scope.json; provenance benchmarks/results/r242-host-evidence-provenance.json.

- R243 A/W93 and B/SCM separate experiments, source and CI scope pending. Next fixed net state intervals.

Actual host source dd1cc5c53a787f9432ccba2e9e41419f7b28e7f0, scoped run53144502890 all three jobs successful. B controls 3616 rows/64 accepted/96 R151 margins; 315 gross/net state-support profiles from nine unique nominal pairs and rectangles,395 exact analytic per-state minima,208 strict support losses,168 profiles with zero-net lost states,780 sums of lost states across overlapping profiles (not unique). Example nominal11/11, total2, [0,0] caps, net3/gross1, state [48,48,10,12] requires [1,1] gross via [1,0,0,1]. A W93 525 accepted,840 stipulated units,163 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r243-next-scope-chain-controls.json, benchmarks/results/scm-gate002-r243-next-scope-chain-bands.json, benchmarks/results/qgr-exp05-w93-r243-next-scope-chain.json; provenance benchmarks/results/r243-host-evidence-provenance.json.

- R244 A/W94 and B/SCM separate experiments, source and CI scope pending. Next fixed net floor interval intersection.

Actual host source adf68922edfd11b829440b0e5f130884d39e20bd, scoped run53146844574 all three jobs successful. B controls 3680 rows/64 accepted/96 R151 margins; 1377 fixed-net slices from nine nominal pairs,2754 exact interval equality checks,408 strict reductions,168 zero-net strict,780 summed losses over overlapping profiles matching R243. Example nominal11/11, total2, [0,0] caps, net t=0 selected interval [-1,1], gross [0,0]. A W94 525 accepted,840 stipulated units,165 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r244-next-chain-lineage-controls.json, benchmarks/results/scm-gate002-r244-next-chain-lineage-bands.json, benchmarks/results/qgr-exp05-w94-r244-next-chain-lineage.json; provenance benchmarks/results/r244-host-evidence-provenance.json.

- R245 A/W95 and B/SCM separate experiments, source and CI scope pending. Next analytical cost recovery.

Actual host source e27bad33b2a12e888f8ab3355148e5e2c537df33, scoped run53147902725 all three jobs successful. B controls 3744 rows/64 accepted/96 R151 margins; 9639 fixed-net floor slices,19278 exact rational comparisons,2205 profile summaries,36 gross possible losses vs net,0 robust gains,1020 slices with fewer satisfying states. Example nominal11/17 k2 caps0,0 uniform1/4: net support3/satisfying1, gross support1/satisfying0. A W95 525 accepted,840 stipulated units,167 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r245-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r245-next-lineage-scope-bands.json, benchmarks/results/qgr-exp05-w95-r245-next-lineage-scope.json; provenance benchmarks/results/r245-host-evidence-provenance.json.

- R246 A/W96 and B/SCM separate experiments, source and CI scope pending. Next continuous cost-ratio breakpoints.

Actual host source 7db18a95cb8c5b0d67ffa2dc2dae7051d5151d69, scoped run53150448235 all three jobs successful. B controls 3808 rows/64 accepted/96 R151 margins; 1225 analytical minimum cost profiles,4900 exact immutable R242 threshold matches,90 strict gross possible increases/0 robust difference,231 mode ties,2900 next-distinct gaps. Example equal cost floor1/4 at k0 caps0/0: all modes cost3/5 radius(3/5,0) nominal33/33,1 state/1 satisfying,5 eligible,2 tied, relative next cost gap1/5. A W96 525 accepted,840 stipulated units,169 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r246-next-scope-ancestry-controls.json, benchmarks/results/scm-gate002-r246-next-scope-ancestry-bands.json, benchmarks/results/qgr-exp05-w96-r246-next-scope-ancestry.json; provenance benchmarks/results/r246-host-evidence-provenance.json.

- R247 A/W97 and B/SCM separate experiments, source and CI scope pending. Next minimax regret.

Actual host source f110f5147c6adddb62986fad746aa3b1c753b694, scoped run53153570434 all three jobs successful. B controls 3872 rows/64 accepted/96 margins; 980 exact ratio envelopes,3402 endpoint/midpoint checks,4900 immutable R246 sampled matches,231 multiple optimal intervals and internal breakpoints. Example narrow_high k0 caps0 net_possible: (1/5,3/5) optimal q∈[1,4], (3/5,1/5) q∈[1/4,1], tie q1. A W97 525 accepted,840 stipulated units,171 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r247-next-ancestry-chain-controls.json, benchmarks/results/scm-gate002-r247-next-ancestry-chain-bands.json, benchmarks/results/qgr-exp05-w97-r247-next-ancestry-chain.json; provenance benchmarks/results/r247-host-evidence-provenance.json.

- R248 A/W98 and B/SCM separate experiments, source and CI scope pending. Next zero-regret ratio width.

Actual host source 09cfce690ce510edc7c60d7e4b0b14ddd3d617e6, scoped run53154632188 all three jobs successful. B controls 3936 rows/64 accepted/96 margins; 2940 minimax normalized regret profiles,10488 endpoint maximum checks,673 positive regrets (231/221/221 nested bands),221 ties. Example narrow_high k0 caps0 net_possible q in [1/4,4], chosen radius(1/5,3/5), nominal17/48, regret3/10, endpoint regrets3/10,0. A W98 525 accepted,840 stipulated units,173 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r248-next-chain-scope-controls.json, benchmarks/results/scm-gate002-r248-next-chain-scope-bands.json, benchmarks/results/qgr-exp05-w98-r248-next-chain-scope.json; provenance benchmarks/results/r248-host-evidence-provenance.json.

- R249 A/W99 and B/SCM separate experiments, source and CI scope pending. Next multiplicative width.

Actual host source ea08b10d92e4aed89bcf7f46bb3e482238dbcd5c, scoped run53155990531 all three jobs successful. B controls 4000 rows/64 accepted/96 margins; 2940 maximal symmetric zero-regret radii,2940 R248 predicate matches,231 zero radii (10/221/0 by center),2468 domain-limited,231 ties. Example narrow_high k0 caps0 net_possible center1 radius0, tie2, chosen(3/5,1/5) interval[1/4,1]. A W99 525 accepted,840 stipulated units,175 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r249-next-scope-lineage-controls.json, benchmarks/results/scm-gate002-r249-next-scope-lineage-bands.json, benchmarks/results/qgr-exp05-w99-r249-next-scope-lineage.json; provenance benchmarks/results/r249-host-evidence-provenance.json.

- R250 A/W100 and B/SCM separate experiments, source and CI scope pending. Next asymmetric or randomized comparator.

Actual host source 6408470579bb6378be7b6a8a863ad0bf2950145d, scoped run53156925992 all three jobs successful. B controls 4064 rows/64 accepted/96 margins; 2940 multiplicative ratio widths,8820 exact comparator checks,231 unit-factor,2699 domain-limited,231 ties,0 changed optimal rectangle vs additive. A W100 525 accepted,840 stipulated units,177 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r250-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r250-next-lineage-scope-bands.json, benchmarks/results/qgr-exp05-w100-r250-next-lineage-scope.json; provenance benchmarks/results/r250-host-evidence-provenance.json.

- R251 A/W101 and B/SCM separate experiments, source and CI scope pending. Next finite mixture or asymmetric loss.

Actual host source bc67449cd0249767d9647ebd80dbbc29c0f5d551, scoped run53158134349 all three jobs successful. B controls 4128 rows/64 accepted/96 margins; 2940 expected-regret mix profiles,3723 pair crossing checks,2940 exact supported dual certificates,673 strict improvements (231/221/221). Example narrow_high k0 caps0 net_possible q[1/4,4]: pure3/10 mixed6/25 improvement3/50, first(1/5,3/5) probability4/5, second(3/5,1/5), both endpoint expected regrets6/25, dual endpoint weight4/5. A W101 525 accepted,840 stipulated units,179 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r251-next-scope-anchor-controls.json, benchmarks/results/scm-gate002-r251-next-scope-anchor-bands.json, benchmarks/results/qgr-exp05-w101-r251-next-scope-anchor.json; provenance benchmarks/results/r251-host-evidence-provenance.json.

- R252 A/W102 and B/SCM separate experiments, source and CI scope pending. Next asymmetric endpoint loss.

Actual host source 240e76a0c3ef149d6708e5a6b13eeae328b78deb, scoped run53159600619 all six jobs successful. B controls 4192 rows/64 accepted/96 margins; 11760 two-action finite grid profiles,670722 pair-grid evaluations repeated across four split jobs (not additive). n2/4/8/16 strict expected improvement221/442/663/673, continuous gap452 each, realized worst exceeds pure0/221/442/452. Example narrow_high k0 caps0 net_possible [1/4,4], n16 probability13/16, expected39/160, continuous6/25 gap3/800, pure3/10, realized worst6/5. A W102 525 accepted,840 stipulated units,181 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r252-next-anchor-scope-controls.json, benchmarks/results/scm-gate002-r252-next-anchor-scope-bands2.json, benchmarks/results/scm-gate002-r252-next-anchor-scope-bands4.json, benchmarks/results/scm-gate002-r252-next-anchor-scope-bands8.json, benchmarks/results/scm-gate002-r252-next-anchor-scope-bands16.json, benchmarks/results/qgr-exp05-w102-r252-next-anchor-scope.json; provenance benchmarks/results/r252-host-evidence-provenance.json.

- R253 A/W103 and B/SCM separate experiments, source and CI scope pending. Next asymmetric endpoint loss.

Actual host source 22d590f74be408390de5f69d46e12db6073ebcae, scoped run53160492354 all six jobs successful. B controls 4256 rows/64 accepted/96 margins; 11760 quantization profiles,35280 checks repeated across four split jobs (not additive). Positive gap452 each, no positive gap exactly tight at L/(2n), rounded comparator matches exact grid optimum all rows. Example n16 p4/5→13/16, expected grid39/160 compared continuous6/25, gap3/800≤bound3/80. A W103 525 accepted,840 stipulated units,183 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r253-next-scope-chain-controls.json, benchmarks/results/scm-gate002-r253-next-scope-chain-bands2.json, benchmarks/results/scm-gate002-r253-next-scope-chain-bands4.json, benchmarks/results/scm-gate002-r253-next-scope-chain-bands8.json, benchmarks/results/scm-gate002-r253-next-scope-chain-bands16.json, benchmarks/results/qgr-exp05-w103-r253-next-scope-chain.json; provenance benchmarks/results/r253-host-evidence-provenance.json.

- R254 A/W104 and B/SCM separate experiments, source and CI scope pending. Next penalty ratio sensitivity.

Actual host source 7bba4c30004bc16b47dc19c014e98975f6ce6c45, scoped run53161596563 all five jobs successful. B controls 4320 rows/64 accepted/96 margins; 8820 asymmetric expected loss profiles,12730 pair crossings and8820 exact dual certificates repeated across split jobs (not additive),673 pure-to-mixed improvements each weight. Example narrow_high k0 caps0 net_possible [1/4,4], (1,2) pure3/10 mixed4/15 p8/9; (2,1) pure3/5 mixed2/5 p2/3. A W104 525 accepted,840 stipulated units,185 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r254-next-chain-lineage-controls.json, benchmarks/results/scm-gate002-r254-next-chain-lineage-bands11.json, benchmarks/results/scm-gate002-r254-next-chain-lineage-bands12.json, benchmarks/results/scm-gate002-r254-next-chain-lineage-bands21.json, benchmarks/results/qgr-exp05-w104-r254-next-chain-lineage.json; provenance benchmarks/results/r254-host-evidence-provenance.json.

- R255 A/W105 and B/SCM separate experiments, source and CI scope pending. Next penalty-ratio uncertainty.

Actual host source 3b7ad0d31af81a0a9adec3c97f8bb72eea62013a, scoped run53163081065 all five jobs successful. B controls 4384 rows/64 accepted/96 margins; 2940 supported penalty ratio segments,11760 exact probes and8820 immutable prior sample checks. One segment per profile, no internal breakpoint or multi-segment profile within [1/2,2]; 2267 zero points,673 nondegenerate supported edges (wide/mid/narrow231/221/221). Example narrow_high k0 caps0 net_possible wide losses A(0,6/5),B(3/10,0) supported across penalty range. A W105 525 accepted,840 stipulated units,187 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r255-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r255-next-lineage-scope-bandswide.json, benchmarks/results/scm-gate002-r255-next-lineage-scope-bandsmiddle.json, benchmarks/results/scm-gate002-r255-next-lineage-scope-bandsnarrow.json, benchmarks/results/qgr-exp05-w105-r255-next-lineage-scope.json; provenance benchmarks/results/r255-host-evidence-provenance.json.

- R256 A/W106 and B/SCM separate experiments, source and CI scope pending. Next finite probability excess.

Actual host source 6ef583a07faef8e02a52adb73ba5f86e142b2228, scoped run53164142702 all five jobs successful. B controls 4448 rows/64 accepted/96 margins; 8820 fixed mixture profiles,26460 exact checks repeated in split jobs,2019 positive minimax excess (693/663/663), zero absolute worst differences versus informed worst. Example wide band narrow_high k0 caps0 net_possible penalty[1/2,2], informed2/15..2/5, absolute fixed p1/3 worst2/5, minimax excess fixed p5/27 excess4/45. A W106 525 accepted,840 stipulated units,189 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r256-next-scope-anchor-controls.json, benchmarks/results/scm-gate002-r256-next-scope-anchor-bandswide.json, benchmarks/results/scm-gate002-r256-next-scope-anchor-bandsmiddle.json, benchmarks/results/scm-gate002-r256-next-scope-anchor-bandsnarrow.json, benchmarks/results/qgr-exp05-w106-r256-next-scope-anchor.json; provenance benchmarks/results/r256-host-evidence-provenance.json.

- R257 A/W107 and B/SCM separate experiments, source and CI scope pending. Next normalized excess.

Actual host source df705ee2a04a3d4edc7295a544673f35efd83eb4, scoped run53165225171 all five jobs successful. B controls 4512 rows/64 accepted/96 margins; 8820 base profiles x4 grid denominators =35280 grid decisions,105840 checks and299880 enumerations repeated not additive across split jobs. 2019 positive gaps at each n (693/663/663 by ratio band), exact adjacent comparator and bound. Example wide narrow_high k0 caps0 p*=5/27 e4/45, n16 p3/16 excess11/120 gap1/360≤3/80. A W107 525 accepted,840 stipulated units,191 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r257-next-anchor-lineage-controls.json, benchmarks/results/scm-gate002-r257-next-anchor-lineage-bandswide.json, benchmarks/results/scm-gate002-r257-next-anchor-lineage-bandsmiddle.json, benchmarks/results/scm-gate002-r257-next-anchor-lineage-bandsnarrow.json, benchmarks/results/qgr-exp05-w107-r257-next-anchor-lineage.json; provenance benchmarks/results/r257-host-evidence-provenance.json.

- R258 A/W108 and B/SCM separate experiments, source and CI scope pending. Next modular residue exact gap.

Actual host source 7461c7daa7198c0e2cf8687610367c0571e0e79d, scoped run53166679025 all five jobs successful. B controls 4576 rows/64 accepted/96 margins; 8820 profiles,70560 exact modular checks repeated in split jobs. Per band LCM wide51212161103040, middle111540, narrow1134; global285610222471654080. Prime-removal witnesses establish per-band minimality; no huge grid enumeration. A W108 525 accepted,840 stipulated units,193 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r258-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r258-next-lineage-scope-bandswide.json, benchmarks/results/scm-gate002-r258-next-lineage-scope-bandsmiddle.json, benchmarks/results/scm-gate002-r258-next-lineage-scope-bandsnarrow.json, benchmarks/results/qgr-exp05-w108-r258-next-lineage-scope.json; provenance benchmarks/results/r258-host-evidence-provenance.json.

- R259 A/W109 and B/SCM separate experiments, source and CI scope pending. Next exact residue gap vs coverage.

Actual host source 3c3cbc6142de5610e4febdaf7bda59eafe7fc1ef, scoped run53167737948 all three jobs successful. B controls 4640 rows/64 accepted/96 margins; 28 cap comparisons,45984 bounded small-denominator checks; LCM candidates44/8/5/252 and frontier lengths8/4/4/17. Global cap16/32/64/128/256/1000/10000 minimum n9/18/36/108/180/540/8640 aligns7022/7243/7464/7685/7906/8127/8137 of8820. Algebraic frontier reaches full exact denominator285610222471654080 without huge grid enumeration. A W109 525 accepted,840 stipulated units,195 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r259-next-scope-chain-controls.json, benchmarks/results/scm-gate002-r259-next-scope-chain-bands.json, benchmarks/results/qgr-exp05-w109-r259-next-scope-chain.json; provenance benchmarks/results/r259-host-evidence-provenance.json.

- R260 A/W110 and B/SCM separate experiments, source and CI scope pending. Next gap constraints.

Actual host source 4420890864dda02b8dd3fcc58777f0895fe255e2, scoped run53168808053 all three jobs successful. B controls 4704 rows/64 accepted/96 margins; 1000 N rows,33 aggregate groups,66000 exact residue checks,92 resource Pareto profiles. At cap1000 coverage optimum n540 aligns8127 with worst107/178752; mean/worst optimum n994 aligns6801 with worst43/330505. At cap64 mean/worst n54 aligns7464 (same as coverage n36) but reduces worst from1/60 to173/29792. A W110 525 accepted,840 stipulated units,197 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r260-next-chain-scope-controls.json, benchmarks/results/scm-gate002-r260-next-chain-scope-bands.json, benchmarks/results/qgr-exp05-w110-r260-next-chain-scope.json; provenance benchmarks/results/r260-host-evidence-provenance.json.

- R261 A/W111 and B/SCM separate experiments, source and CI scope pending. Next modular feasibility extensions.

Actual host source 34661a1e77c4df4f222f862d6c744b232f825b7f, scoped run53170284018 all three jobs successful. B controls 4768 rows/64 accepted/96 margins; 280 exact epsilon-constrained minimum N queries, full scan and Pareto agree every time,117 feasible/163 held within N<=1000, maximum feasible minimal N945. No global infeasibility inference. A W111 525 accepted,840 stipulated units,199 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r261-next-scope-lineage-controls.json, benchmarks/results/scm-gate002-r261-next-scope-lineage-bands.json, benchmarks/results/qgr-exp05-w111-r261-next-scope-lineage.json; provenance benchmarks/results/r261-host-evidence-provenance.json.

- R262 A/W112 and B/SCM separate experiments, source and CI scope pending. Next tighter witness bracket.

Actual host source 8fc4ea28a7dc7a0db66f4d4396fef16581b17534, scoped run53171270601 all three jobs successful. B controls 4832 rows/64 accepted/96 margins; 280 certified feasibility witnesses,117 previously exact moderate minima,88 exact zero-gap LCM,75 positive-bound sufficient witnesses (24 lower=upper), total229 exact globally minimal and51 brackets. Example prior held c6801,w1/10,m1/100000: certified N2700 base540 lower1001 actual coverage8127 and mean/worst below ceilings. No huge denominator enumeration. A W112 525 accepted,840 stipulated units,201 adverse. No actual sensing, money, hardware or native execution. Raw archives benchmarks/results/scm-gate002-r262-next-lineage-scope-controls.json, benchmarks/results/scm-gate002-r262-next-lineage-scope-bands.json, benchmarks/results/qgr-exp05-w112-r262-next-lineage-scope.json; provenance benchmarks/results/r262-host-evidence-provenance.json.

R263 A W113 525/840/203; B SCM separately 4896/64/96 and exact51/51 bracket resolutions, retained229. Source 79b34809b20ea827e5254559d17316f9f0820f7a, scoped run53172590082 all jobs success. Next threshold sensitivity using exact minimal N certificates. No hardware or sensing claim.

R264 A W114 525/840/205; separate B SCM4960/64/96 and 280 threshold slack profiles. Source 9312b8eaee35f31bd973dd02de741e2492a6a999, scoped run53173991468 all jobs success. Next tightened cases bounded search. No hardware or sensing claim.

R265 A W115525/840/207 and B SCM5024/64/96 separately. 221 exact joint tightened minima,24 held,35 impossible. Source 7cbfb3fdc8e24fc6b66009f56120facbb88e641a scoped run53175019753 success. Next exact held coverage lower-bound witnesses. No hardware or sensing.

R266 A W116525/840/209 and B SCM5088/64/96 separately. All24 held resolved at8640, cumulative245 exact and35 impossible. Source e516fbabe0645a7375f671e2951ac1f253abf085 scoped run53176187474 success. Next threshold intervals. No hardware or sensing.

R267 A W117525/840/211 and B SCM5152/64/96 separately. 17 threshold regions, 245 comparisons, 50 sufficient. Source c7e0ec018acdea09ef6941767f67dddef9bc3e71 scoped run53177532493 success. Next excess N threshold sensitivity. No hardware or sensing.

R268 A W118525/840/213 and B SCM5216/64/96 separately. 245 ratio profiles,195 positive;34 distinct ratio values,38 extra counts. Source acdbe5dc980d4aedfe608702f54140258d4d73d2 scoped run53178535473 success. Next inverse ratio coverage target. No hardware or sensing.

R269 A W119525/840/215 and B SCM5280/64/96 separately. 245 exact inverse targets,35 impossible,34 regions. Source 336733bd52300bf5cbc829d1347e51b9a66e16fc scoped run53179853366 success. Next joint absolute and relative cap frontier. No hardware or sensing.

R270 A W120525/840/217 and B SCM5344/64/96 separately. 646 joint cells,107 regions,359 frontier points. Source 66c0090446c1e6c217f972e69671b6a1a259f0aa scoped run53181287697 success. Next supported tradeoff certificates. No hardware or sensing.

R271 A W121525/840/219 and B SCM5408/64/96 separately. 344 supported,15 unsupported,1 singleton tie. Source a4d7eca19d28fc0f992d076c8cedc36405e7c2dc scoped run53182226308 success. Next exact convex interpolation certificates. No hardware or sensing.

R272 A W122525/840/221 and B SCM5472/64/96 separately. 15 strict convex certificates. Source ca1c0b47495660dc4650088b25120bf5ef732042 scoped run53183430916 success. Next finite mixture denominator bound. No hardware or sensing.

R273 A W123525/840/223 and B SCM5536/64/96 separately. 15 minimum mixture denominators, max16. Source 58f90815fb0a56d16bd76eadde034cdb8248828b scoped run53184871452 success. Next common denominator threshold. No hardware or sensing.

R274 A W124525/840/225 and B SCM5600/64/96 separately. Common grid16 exact, not shared weight. Source 3cdb7e31d5d60e196781fccc44828097761b20d7 scoped run53185886143 success. Next eventual full coverage threshold. No hardware or sensing.

R275 A W125525/840/227 and B SCM5664/64/96 separately. Eventual threshold40 exact. Source 93445198e00b942521feb5b46a1694593064c779 scoped run53187292496 success. Next common weight overlap. No hardware or sensing.

R276 A W126525/840/229 and B SCM5728/64/96 separately. 18 endpoints17 cells, max7/15, all15 shared weight impossible. Source 62c08725c7dff1a785d8b2607d83861716376187 scoped run53188536699 success. Next minimum distinct shared weight coverage. No hardware or sensing.

R277 A W127525/840/231 and B SCM5792/64/96 separately. Minimum3 distinct weights, exact cover and disjoint certificate. Source 6c9d99d448ffd831390d0fc27b91c1083dfc846a scoped run53189526029 success. Next minimum common finite grid with3 weights. No hardware or sensing.

R278 A W128525/840/233 and B SCM5856/64/96 separately. Grid22 exact, sole first triple. Source ccfb39772ba0fe03839b0b8145f7d17217f7b018 scoped run53190679046 success. Next eventual three-weight grid coverage. No hardware or sensing.

R279 A W129525/840/235 and B SCM5920/64/96 separately. Eventual grid40 exact. Source 529235a7baab59966040b9ddab14a03fe3c28e55 scoped run53191876283 success. Next exact grid/cardinality coverage frontier. No hardware or sensing.

R280 A W130525/840/237 and B SCM5984/64/96 separately. K<=3 grid frontier18 points. Source cea93e6b0f9753b0c97c6dfe8f89f11c92662838 scoped run53193194756 success. Next unrestricted cardinality frontier. No hardware or sensing.

R281 A W131525/840/239 and B SCM6048/64/96 separately. Unrestricted cardinality DP19 points, new target15 N16 K4. Corrected source f16cc3092fb4e9b50b62f58464056ed7663ab6c2 scoped run53194441137 success; initial W failure retained. Next robustness slack. No hardware or sensing.

R282 A W132525/840/241 and B SCM6112/64/96 separately. 32 per-witness slack certificates, exact boundary counterexamples. Source 64e0f296a0ff818dd92c3542f260143d1c6d4b21 scoped run53195766063 success. Next maximin witness slack optimization. No hardware or sensing.

R283 A W133525/840/243 and B SCM6176/64/96 separately. 32 exact maximin profiles. Source 72bee7357281cb1666fd8d1cc0717e30fa2e702a scoped run53196724743 success. Next robustness resource frontier. No hardware or sensing.

R284 A W134525/840/245 and B SCM6240/64/96 separately. 126 robust Pareto points. Source 643279c14ce94e7fea25c3afe213691f1fe48e31 scoped run53197879856 success. Next inverse robust thresholds. No hardware or sensing.

R285 A W135525/840/247 and B SCM6304/64/96 separately. 587 inverse exact regions. Source 885ec103669f649a69dd5388823ee649b759a32a scoped run53199274968 success. Next bounded inverse robustness tradeoff. No hardware or sensing.

R286 A W136525/840/249 and B SCM6368/64/96 separately. 842 supported points, no unsupported. Source e8bd9911fda1e36a961462c2601ce7819c7c4db0 scoped run53200393255 success. Next weight sensitivity. No hardware or sensing.

R287 A W137525/840/251 and B SCM6432/64/96 separately. 47 lambda scenarios,26884 checks. Source 8b105326edd6480bb3ed09286adc353dc766cc00 scoped run53201586797 success. Next aggregate formal envelope continuity. No hardware or sensing.

R288 A W138525/840/253 and B SCM6496/64/96 separately. 24 envelope segments/23 continuity and slope-drop certificates. Source 4734adfa903b3af7f668fa9a8bd4f7602b663dc4 original scoped run53202963082 W/controls success; supplemental envelope run53203258403 success. Next exact aggregate formal envelope inverse budget or normalized band weighting sensitivity. No hardware or sensing.
