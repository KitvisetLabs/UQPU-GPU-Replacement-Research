# UQCS Research Operating System — Parallel Simple Mode

## One mission
All work serves one measurable mission: maximize useful-computing functional coverage while pursuing provider portability and >=100x lower total cost/useful-task; 100,000,000x remains a workload-specific moonshot, never a guaranteed claim.

The permanent Kanusanan Pongpanna Model and multilingual references remain strategic context for every cycle.

## Operating principle: many lanes, one scoreboard
Do not run the project as dozens of unrelated projects. Run **8 parallel lanes** that share one input contract, one result contract, one priority queue and one integration gate.

### Lane A — Workloads & software — PRIMARY LANE
Owns CPU/GPU/RAM/VRAM/storage functional contracts, Semantic IR, compiler/runtime, quantum algorithm reformulation, state/data representation, workload decomposition, benchmarks and output correctness. This is the highest-priority execution lane because the primary strategy is to make existing cloud QPUs perform classical-system roles through programming.

### Lane B — Quantum & cloud
Owns QPU modalities, QEC, logical/physical resources, provider adapters, provider surveillance and real/simulated execution evidence.

### Lane C — Memory, photonics & interconnect
Owns VRAM/HBM/RAM/storage replacement or avoidance, photonics, networking, chiplet/interconnect bandwidth and data-movement reduction.

### Lane D — Devices, fabrication & packaging — CONTINUOUS PARALLEL LANE
Owns quantum/photonic/semiconductor devices, lithography, complete fab flow, yield, packaging, reliability and manufacturability. Lane D runs continuously in parallel and must show ongoing progress. It receives lower scheduling priority than quantum programming when resources conflict, but it is never suspended. Documented software/cloud blockers may raise its urgency.

### Lane E — Biomass, materials, energy & infrastructure
Owns Pangola/agricultural-residue feedstocks, functional material substitution/minimization/recovery, power, cooling and data-center infrastructure.

### Lane F — Economics, evidence & integration
Owns GPU/full-stack baselines, inverse cost budgets, financing/commercialization context, evidence labels, research gaps, cross-lane dependency resolution and release gating.

### Lane G — Quantum-chip manufacturing equipment & factory systems — continuous D/G co-design
Owns quantum/photonic/semiconductor process equipment and software, metrology, defectivity, yield, packaging tools, process control, factory automation, and cost per good die/device/package. Lane G co-designs continuously with Lane D; equipment or factory claims remain evidence-gated and are not inferred from device roadmaps alone.

### Lane H — Strategy, finance & future industries
Owns the Ketskaew Chulamani / Kanusanan Pongpanna Model, strategic-finance and future-industry research, public master-plan publication, and preservation of Thai/English/Chinese/Japanese/Korean/German references and recorded strategic AI-agent/funding leads. Strategic intent is preserved as context, not treated as scientific, legal, market, or financing evidence.

### Cross-cutting foundation — INV-034 and INV-035 feed A–H
INV-034 keeps mathematics-first foundational research active from information theory and quantum foundations through QFT/particle physics and other plausible frontiers. INV-035 governs AI-assisted equation discovery across every lane: name the incumbent assumption and alternative; check units, symmetries, conservation and causality; test limits and held-out predictions; search counterexamples; specify proof or discriminating experiment and independent validation; retain false discoveries. These foundations are not substitutes for present physical constraints or measured engineering evidence.

## Single work-item contract
Every task in every lane uses exactly this compact record:

- **ID / lane**
- **Objective / workload or component**
- **Input requirement**
- **Output / acceptance metric**
- **Evidence level**
- **Cost impact / target budget**
- **Dependencies**
- **Status:** READY | ACTIVE | BLOCKED | DONE | REJECTED_CURRENT_ASSUMPTIONS
- **Blocker + unlock criterion** if blocked
- **Next experiment/action**
- **Artifact:** code/model/doc/data/test

No work item may disappear because it failed. BLOCKED/REJECTED_CURRENT_ASSUMPTIONS items move to RESEARCH_GAPS.md with an unlock path.

Under INV-037, every work item also links to or adds a mathematical contract:
named variables, units/types, domain, assumptions, uncertainty, decision
predicate, falsifier, evidence type, provenance and non-claims. If a useful
definition, lemma, bound, counterexample, null or failed equation is produced,
retain it in the discovery ledger even when the work item remains blocked.
SCM fiction/canon equations and empirical evidence use separate types and have
no implicit promotion path.

## Parallel execution cycle

```text
                 MASTER MISSION + MASTER STRATEGY
                            |
                    PRIORITY / SCOREBOARD
                            |
       +--------+---------+----------+---------+----------+-------------+-------------+
       |        |         |          |         |          |             |             |
       A        B         C          D         E          F             G             H
   Software  Quantum   Memory     Devices  Materials  Economics/   Manufacturing  Strategy/
   Workloads  & Cloud   & Data     & Fab    & Energy  Evidence      Equipment     Finance/
   Compiler   Providers Movement  Packaging Cooling   Integration   & Factory     Future
       |        |         |          |         |          |             |             |
       +--------+---------+----------+---------+----------+-------------+-------------+
                            |
                     INTEGRATION GATE
                            |
                 TEST -> EVIDENCE -> COST
                            |
             MERGE / GAP / NEXT PRIORITY
                            |
                       GITHUB SYNC
```

When independent agents are available, assign one or more lanes to agents concurrently. When they are unavailable, execute the same eight-lane batch sequentially without changing the contracts. Never claim parallel execution when it did not occur.

## Priority score
Lane F ranks candidate work before each cycle. Prefer the item with the highest expected mission impact:

```text
Priority ~= (functional-coverage gain
           + expected cost-reduction leverage
           + blocker/uncertainty reduction
           + cross-lane enabling value)
           / estimated effort
```

Do not pretend this heuristic is a measured scientific quantity. It is a project-management rule.

### P0 — software/cloud execution blockers
Anything preventing a complete programming-first path from a CPU/GPU/RAM/VRAM/storage workload contract through semantic transformation, provider-neutral lowering, cloud-QPU execution/simulation, output validation and cost/useful-task measurement.

### P1 — economic bottlenecks
Largest contributors preventing >=100x cost/task.

### P2 — functional-coverage gaps
GPU/CPU/memory/storage functions without an accepted path.

### P3 — enabling research
Fabrication, materials, photonics, provider or infrastructure work that unlocks P0-P2.

### P4 — speculative exploration
Long-horizon ideas that do not yet unblock the measurable core mission.

## Integration gate — only five questions
Before accepting a result, answer:

1. **Function:** does it satisfy a defined workload/component contract?
2. **Evidence:** what is actually demonstrated versus MODEL_ONLY/SIMULATION/ROADMAP?
3. **System:** are memory/I/O, control/QEC, fabrication/package and power/cooling dependencies represented where applicable?
4. **Economics:** what does it do to total cost/useful-task and the >=100x budget?
5. **Reproducibility:** is there an artifact/test/source sufficient for another contributor to inspect or reproduce it?

If any required answer is missing, the result is not integrated; it becomes ACTIVE or BLOCKED.

## Minimal daily batch
A productive daily cycle does not require touching every lane equally.

1. Verify master strategy/invariants and inspect GitHub/CI.
2. Refresh only time-sensitive evidence that affects active tasks (especially quantum-cloud/provider changes).
3. Select **1-3 P0/P1 tasks** plus at most one enabling task per relevant lane.
4. Work lanes independently against the shared contract.
5. Integrate once at the end of the batch instead of repeatedly cross-checking after every tiny edit.
6. Run tests/evidence checks/cost accounting.
7. Record negative results and unlock paths.
8. Update WORKLOG/DECISIONS only for meaningful changes.
9. Preserve master-plan references and sync GitHub.

## Weekly integration review
Once per week, or after a major architectural result:
- recompute the end-to-end workload coverage map;
- recompute the full-stack cost bottleneck ranking;
- reconcile lane dependencies;
- retire duplicated tasks;
- promote/demote priorities;
- review RESEARCH_GAPS unlock triggers;
- review provider/fabrication/material evidence freshness;
- select the next week's top P0/P1 targets.

## Shared scoreboard
Track only the metrics that decide whether the project is moving:

1. **Functional coverage:** accepted workload contracts / target workload contracts.
2. **Evidence maturity:** fraction at PROTOTYPE/PUBLISHED_EXPERIMENT/PRODUCTION_DATA versus MODEL_ONLY.
3. **Economic ratio:** GPU/full-stack cost per useful task divided by UQCS cost per useful task, with uncertainty.
4. **Cloud portability:** providers/adapters at each CLOUD validation level.
5. **Data movement:** bytes/materializations avoided versus baseline where meaningful.
6. **Manufacturing:** modeled/measured cost per good die/device/package and yield.
7. **Blockers:** open P0/P1 gaps and time-to-unlock evidence.
8. **Reproducibility:** tests/benchmarks passing and artifacts available.

## Anti-complexity rules
- One canonical document per concept; other files link to it rather than duplicate it.
- One canonical task/gap ID; never maintain competing copies.
- One integration review per batch.
- Prefer machine-readable data for provider/cost/coverage matrices.
- Separate current evidence from roadmap/speculation.
- Do not optimize a subsystem without showing its end-to-end impact.
- Do not run paid QPU jobs silently.
- Do not physically attempt hazardous fab processes outside proper professional facilities.
- Preserve negative results.
- Preserve the permanent strategic master plan and multilingual links.

## Definition of a completed cycle
A cycle is complete only when:
- selected tasks have DONE/BLOCKED outcomes;
- tests/checks were run where applicable;
- evidence labels are explicit;
- cost/system impact is recorded;
- blockers have unlock criteria;
- master strategy/invariants remain intact;
- WORKLOG captures meaningful progress;
- GitHub is synchronized.

This operating system replaces ad-hoc expansion with coordinated parallel research: **eight lanes, one contract, one scoreboard, one integration gate, one mission.**


## Software-first escalation ladder

Every workload must follow this order before custom hardware becomes a primary solution:

1. Define the useful classical workload contract.
2. Remove unnecessary classical implementation assumptions.
3. Reformulate mathematically/semantically for quantum, analog, annealing, photonic or hybrid execution.
4. Reduce input/state-loading and output-materialization requirements.
5. Lower through provider-neutral IR.
6. Try compatible current cloud providers/simulators.
7. Validate application output/quality.
8. Measure total provider + host + I/O + retry + decoding cost/useful-task.
9. Optimize algorithm/runtime/provider selection.
10. Only if a documented blocker remains, escalate to hardware/device/fabrication research.

This ladder is the default research order in every daily cycle and every new chat/session.


## Parallel-progress rule
Quantum programming/cloud-QPU execution is Priority #1, while ALL lanes remain active. Every research cycle should advance Lane A as the primary lane and also advance or explicitly review the remaining lanes so that hardware, photonics, fabrication, memory/storage, biomass/materials, energy/infrastructure and economics/evidence continue accumulating useful results. Priority means emphasis, not exclusivity.


### Lane G — Quantum Chip Manufacturing Equipment & Software — CONTINUOUS PARALLEL LANE
Owns the complete manufacturing-tool stack needed to produce quantum-processing chips of all relevant modalities: DUV/EUV and alternative lithography; deposition; etch; implantation/doping where applicable; cleaning; masks; wafer/substrate handling; metrology and defect inspection; process-control software; EDA/TCAD/process simulation; automation and robotics; cryogenic/electrical/optical characterization; photonic fabrication equipment; bonding, assembly, packaging and test; and future manufacturing methods.

Lane G must co-design with Lane D. Lane D specifies device/chip/process/manufacturability requirements; Lane G develops the machines, tooling, software and production systems capable of realizing them.

## Eight-lane cycle invariant
Every daily/research cycle must explicitly inspect A, B, C, D, E, F, G and H. Lane A receives Priority #1 emphasis. The other seven remain continuously active, receive research/review/progress tasks, and feed discoveries back into Lane A and the North-Star mission.


### Lane H — Ketskaew Chulamani / Kanusanan Pongpanna Model Strategic Development, Finance & Future-Industry Research — CONTINUOUS PARALLEL LANE
Owns continuous research, expansion and publication of the master development/financial plan and related articles. It connects the economic foundation (Pangola grass, agriculture, biomass, cash flow, processing and markets) to advanced materials/energy, semiconductors/photonics/quantum, AI/robotics, biotech/health, food/water, future cities, global networks, space industry and clearly labeled speculative future technologies. It also researches financial engineering, startup/funding pathways, One Person Business Company, Local AI, Local Deep Agents, agent-swarm business operations and automation.

Lane H must continually deepen the plan with evidence, feasibility gates, economics, dependencies, milestones, risk registers, research questions and new public-facing articles. It must preserve and reference the multilingual source documents and strategic links already recorded in the repository.

### A–H daily invariant
Every research cycle explicitly inspects A, B, C, D, E, F, G and H. Lane A receives Priority #1 emphasis. B–H continue in parallel. Lane H must create or advance strategic-plan research/publication work rather than serving only as a static archive.


## Cross-cutting AI research universe and agent collaboration

The canonical living taxonomy and collaboration protocol are in `docs/AI_RESEARCH_UNIVERSE_JEPA_WORLD_MODELS_AND_OPEN_AGENTS.md`. AI research is not restricted to LLMs: it spans foundations, symbolic/neuro-symbolic AI, statistical and deep learning, generative/foundation models, JEPA and predictive representations, world models, RL/planning, agents/multi-agent systems, multimodal perception, robotics/embodied intelligence, scientific/domain AI, edge/distributed learning, interpretability, safety and evaluation.

AIR-001 feeds all eight lanes. A lane may own a specific experiment, but all work uses the shared task/evidence/handoff contract. Every new AI agent or human contributor cold-starts from README, project charter/invariants, this operating system, handoff guide, AI Research Universe, relevant lane docs, RESEARCH_GAPS, DECISIONS and recent WORKLOG. Contributors check for duplicates, declare verified capabilities and limitations, use least-privilege access, work in focused branches, submit reviewable PRs and record model/tool versions, provenance, exact tests, negative results and the next reproducible action. No contributor is assumed to have access or permission not explicitly granted.


## UQPU-CHIP-001 — Open processor and semiconductor research

Processor and semiconductor contributors must read `docs/UQPU_CHIP_ARCHITECTURE_RESEARCH_UNIVERSE.md` and use CHIP-T01…T17 as the track taxonomy. Architecture families span conventional digital, reconfigurable/dataflow, memory-centric, neuromorphic, analog/mixed-signal, photonic, spintronic/memristive/ferroelectric, superconducting, quantum/quantum-inspired and emerging device/process paths, plus packaging, interconnect, EDA and economics. Each contribution declares an R0–R7 maturity class and reports workload-specific full-system boundaries. Concept, simulation, RTL, FPGA, measured silicon and reproduced results are not interchangeable. All claims must include baseline, reproducibility, software assumptions, PPA/cost methodology, limitations and provenance. Prefer low-cost open simulation/RTL/FPGA work before fabrication; external spending and privileged access require explicit authorization.
