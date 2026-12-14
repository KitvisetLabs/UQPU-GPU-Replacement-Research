# UQPU integrated architecture — Data-Center-class AI capabilities on a smartphone
**Date:** 2026-12-14  
**Program:** UQPU-GPU-Replacement-Research  
**Architecture status:** RESEARCH TARGET / NOT YET DEMONSTRATED  
**Scope:** classical digital + classical photonic + quantum photonic + neuromorphic + memory-centric/in-memory + distributed/edge AI

## 1. North-star objective

Develop a radically more efficient heterogeneous computing architecture that moves as much useful AI capability as possible from today's data-centre systems into a smartphone-class power, thermal, memory, cost and volume envelope.

This is a capability-transfer objective, not a literal claim that a phone can contain the physical compute, storage, networking, redundancy and aggregate throughput of an entire hyperscale data centre. The target is to reproduce selected user-visible capabilities through better algorithms, compact specialist models, sparse/adaptive execution, local retrieval, heterogeneous accelerators and optional cooperative resources.

**Primary product target:** offline-first personal AI that performs useful language, reasoning, vision, audio, coding, retrieval and agent workflows locally within a phone's sustained thermal and battery budget.

**Long-horizon stretch target:** phone-class device with modular or package-integrated optical/electronic accelerators and optional photonic-quantum coprocessor, while remaining manufacturable and affordable.

## 2. Research evidence added: quantum photonics and photonic AI

### QPH-001 — Manufacturable platform for photonic quantum computing (Nature, 2025)
https://www.nature.com/articles/s41586-025-08820-7
- Demonstrates integrated silicon-photonics modules for generation, manipulation, networking and detection of heralded photonic qubits.
- Reports dual-rail state preparation/measurement fidelity 99.98% ± 0.01%; HOM interference visibility 99.50% ± 0.25%; two-qubit fusion fidelity 99.22% ± 0.12%; chip-to-chip interconnect fidelity 99.72% ± 0.04%, conditional on photon detection and not accounting for loss.
- Uses a 300-mm silicon-photonics process flow and identifies fast control, low-loss networking, single-photon detection, optical switching and cryogenic detector integration as system requirements.
- Interpretation: important manufacturing/process platform, not a smartphone-ready quantum computer. Loss, probabilistic/heralded sources, switching and cryogenic requirements are material barriers.

### QPH-002 — Universal logical quantum photonic neural-network processor (npj Quantum Information, 2025)
https://www.nature.com/articles/s41534-025-01096-9
- Proposes a quantum photonic neural-network architecture using multimode/multiphoton states, linear interferometric transformations and a light-matter interaction for nonlinear operations.
- Studies universal logical operations, bosonic encodings, deterministic entangling gates and error-correction mechanisms.
- Interpretation: theoretical/hardware-model proposal with hardware requirements discussed; do not report it as a commercially demonstrated general AI accelerator or proven speedup.

### QPH-003 — Programmable integrated quantum photonics (Nature Photonics, 2026)
https://www.nature.com/articles/s41566-025-01830-x
- Review of programmable integrated quantum photonics: tunable phase shifters, sources, resonators, nonlinear materials, interconnects and detectors.
- Interpretation: key system-level roadmap for reconfigurable photonic quantum circuits.

### QPH-004 — Recent progress towards large-scale integrated photonic quantum computation (npj Nanophotonics, 2026)
https://www.nature.com/articles/s44310-026-00114-8
- Reviews integrated platforms, quantum light sources, linear-optical circuits, NISQ applications and fault-tolerant paths.
- Covers quantum simulation, variational algorithms, quantum machine learning and continuous-variable approaches.
- Identifies quantum kernels, QGANs, quantum convolutional networks and reinforcement learning as research areas.
- Interpretation: review evidence, not proof of practical quantum advantage for general AI.

### QPH-005 — Experimental quantum-enhanced kernel-based machine learning on a photonic processor (Nature Photonics, 2025)
https://www.nature.com/articles/s41566-025-01682-5
- Experimental photonic processor work on quantum-enhanced kernel machine learning.
- Follow up for dataset, baseline, sample complexity, measurement overhead and end-to-end runtime/energy before claiming advantage.

### CPAI-001 — Universal photonic artificial intelligence acceleration (Nature, 2025)
https://www.nature.com/articles/s41586-025-08854-x
- Demonstrates a photonic AI processor executing advanced models including ResNet and BERT and an Atari deep reinforcement-learning algorithm.
- Relevant as classical photonic AI acceleration, distinct from quantum photonic computing.
- Extract full methods, accuracy, numerical precision, throughput, energy boundary, calibration and host overhead before comparison with GPUs.

### CPAI-002 — Integrated reconfigurable photonic tensor processor for DNN inference (2026)
https://pmc.ncbi.nlm.nih.gov/articles/PMC13066431/
- Demonstrates a silicon-photonic tensor processor integrated with electronic interface and PyTorch deployment; reports MNIST and CIFAR-10 inference.
- A 9-input/3-output optical crossbar and microcomb are described; this is a research prototype, not a phone-ready LLM processor.
- Study scaling limits, precision, matrix dimensions, electronic conversion and rack-level power.

## 3. Integrated heterogeneous architecture

Do not assume every technology should execute every workload. Assign each substrate to operations it can plausibly perform efficiently, then measure the complete workflow.

| Layer | Candidate technology | Intended role | Key caveat |
|---|---|---|---|
| L0 orchestration | low-power CPU / RISC-V / ARM | OS, control, scheduling, security, agent runtime | general-purpose control remains necessary |
| L1 dense/sparse digital AI | NPU/GPU/DSP | quantized tensor ops, embeddings, codecs, fallback | memory bandwidth and thermal throttling |
| L2 classical photonic | silicon photonics / diffractive / coherent MZI / optical tensor cores | selected high-throughput linear transforms, matrix-vector/matrix-matrix kernels, optical interconnect | precision, conversion, weights, calibration, nonlinearity and memory movement |
| L3 quantum photonic | single-photon / squeezed-light / continuous-variable / integrated quantum circuits | narrowly selected quantum simulation, kernel estimation, sampling or optimization subproblems where advantage is demonstrated | not a drop-in tensor engine; state preparation, measurement, loss, error correction and control overhead |
| L4 neuromorphic | event-driven spiking / analog mixed-signal | always-on sensing, sparse temporal patterns, low-duty-cycle perception | task-specific programming and accuracy trade-offs |
| L5 memory-centric | SRAM/DRAM/HBM, compute-in-memory, nonvolatile arrays | reduce data movement, local weights/cache/embedding lookup | endurance, precision, refresh, bandwidth and manufacturing |
| L6 system fabric | chiplet, optical/electrical interconnect, NoC | connect heterogeneous engines and memory | energy/latency of moving data can erase accelerator gains |

**Quantum/classical boundary:** Quantum photonics is a specialized coprocessor candidate, not a replacement for deterministic classical arithmetic, general LLM token generation or phone RAM. Use it only where a concrete algorithm and measured end-to-end advantage justify quantum state preparation, control and readout.

## 4. How data-centre capabilities may be compressed into phone-scale hardware

1. **Algorithmic compression:** knowledge distillation, low-bit quantization, structured pruning, weight sharing, low-rank adaptation and compact multimodal encoders.
2. **Conditional compute:** sparse activation, early exit, dynamic token routing, mixture-of-experts with only selected experts resident/loaded, speculative decoding and adaptive context.
3. **Memory reduction:** KV-cache quantization/compression, paging, context summarization, retrieval-augmented generation, weight streaming and memory hierarchy co-design.
4. **Specialist engines:** NPU for common inference, photonic kernel only for mapped linear algebra with proven advantage, neuromorphic always-on sensing, CPU for orchestration.
5. **Quantum coprocessor research:** test kernel methods/sampling/optimization tasks independently; no assumed gain for generic LLM inference.
6. **Distributed cooperation:** optional nearby edge devices for burst workloads, but core privacy-sensitive assistant functions must remain locally usable. Network loss must not disable offline core functions.
7. **Data-centre capability rather than data-centre size:** distill the useful functions and workflows into compact models; do not promise identical frontier-model knowledge, concurrency or throughput from a phone.

## 5. Smartphone envelope and engineering constraints

Establish multiple tiers rather than a single unsupported bill of materials.

- **Near-term baseline:** current phone SoC/NPU, existing RAM and battery; optimize software/model pipeline first.
- **Low-cost target tier:** target BOM and retail price to be set by market study; low-power NPU/MCU plus compact model and retrieval.
- **Advanced tier:** package-integrated NPU + SRAM/DRAM + photonic I/O or accelerator chiplet, subject to manufacturing and thermal feasibility.
- **Quantum-photonic tier:** initially laboratory/cloud-accessible research module; do not assume phone integration until source, detector, optical loss, control and cryogenic requirements are resolved. Explore room-temperature-compatible architectures and packaging separately without assuming they already solve these barriers.

Hard constraints to measure:
- sustained—not burst—tokens/s and task latency after thermal soak;
- joules per accepted task and battery impact;
- RAM/flash footprint, KV-cache, peak and sustained bandwidth;
- numerical accuracy and robustness;
- optical/electrical conversion and data-movement energy;
- chip area, yield, packaging, calibration and lifecycle cost;
- security, privacy, offline operation and reliability.

## 6. Research lanes and integration contracts

- **Lane A — models/workloads/compiler:** choose phone-relevant tasks; map model graphs and operator shapes; distill/quantize; route only supported kernels to specialist engines.
- **Lane B — algorithms/quantum algorithms:** investigate quantum kernels, photonic QML, sampling and optimization; require a complexity and data-loading analysis and classical baseline.
- **Lane C — memory/interconnect:** model SRAM/DRAM, KV cache, weight streaming, optical/electrical I/O, E/O and O/E conversions, detectors and ADC/DAC.
- **Lane D — devices/fabrication:** compare electronic NPU, silicon photonics, diffractive optics, integrated quantum photonics, neuromorphic and compute-in-memory.
- **Lane E — energy/thermal:** full phone wall-plug/battery energy boundary; sustained thermal tests; include lasers, heaters, cryogenics, conversion, host and cooling where applicable.
- **Lane F — benchmarks/economics:** compare task quality, tokens/s, latency, joules/task, battery hours, BOM and cost per accepted task against current phone and data-centre baselines.
- **Lane G — manufacturing/reliability:** foundry, process node, photonic packaging, optical coupling, alignment, yield, test, serviceability and supply chain.
- **Lane H — system architecture/security:** heterogeneous runtime, scheduling, sandboxing, privacy, offline fallback, federated cooperation and fault handling.

Cross-lane rule: each accelerator proposal must provide an operator contract (input/output shape, precision, semantics, supported batch/context, setup cost, transfer cost, error model and fallback) before integration into the compiler/runtime.

## 7. Benchmark plan and gates

**Stage 0 — baseline and workload definition**
- Select representative tasks: Thai conversation, document Q&A, local search/RAG, image understanding, speech transcription, coding assistance and one agent workflow.
- Freeze datasets, quality metrics, prompts, context, model versions and privacy requirements.
- Benchmark current smartphone SoC and a reference desktop/server.

**Stage 1 — software-only compression**
- Compare distilled models and quantization levels (e.g. 8/6/4/3/2-bit where supported).
- Measure quality degradation, memory, latency, sustained tokens/s and energy.
- Test KV-cache compression, speculative decoding, sparse routing and retrieval.

**Stage 2 — classical photonic offload**
- Reproduce a published photonic workload; compare identical input/output, quality and full system boundary.
- Establish whether phone-relevant matrix shapes and data rates can amortize conversion/setup cost.
- Do not infer LLM speedup from image recognition or peak optical MAC rate.

**Stage 3 — quantum photonic subroutines**
- Choose one narrow candidate (quantum kernel classification or sampling/optimization).
- Compare with best classical algorithm on identical dataset and hardware budget.
- Include state/data encoding, repeated shots, error mitigation/correction, readout and classical post-processing.
- Gate on statistically robust useful-task advantage, not quantum circuit depth or qubit count alone.

**Stage 4 — neuromorphic and memory-centric integration**
- Evaluate always-on sensing and temporal event workloads; compare joules/task and false-positive/false-negative rates.
- Test compute-in-memory and memory hierarchy for retrieval/embedding and recurrent state.

**Stage 5 — heterogeneous prototype**
- Integrate only engines that pass prior gates; measure end-to-end task quality, latency, energy, thermal stability and total BOM.
- Demonstrate offline core operation and graceful fallback if an accelerator is unavailable.

**Stage 6 — phone-class product feasibility**
- Verify manufacturability, safety, supply chain, packaging, repair, software support and retail economics.
- No claim of data-centre equivalence unless workloads, quality, concurrency and service-level requirements are explicitly matched.

## 8. Required reporting metrics

- useful-task success/quality and confidence interval;
- sustained tokens/s, images/s, samples/s, p50/p95 latency;
- joules per accepted task and average/peak/sustained watts;
- battery energy per hour and thermal throttling after soak;
- model + runtime + KV-cache memory and storage;
- host/device transfer volume, E/O and O/E conversion overhead;
- quantum shots, success probability, fidelity, loss and classical post-processing cost;
- calibration time, drift, availability and error rate;
- die/package area, manufacturing yield, BOM and total cost of ownership.

## 9. Explicit non-claims and falsifiers

- No claim that quantum photonic computing currently accelerates general LLMs or can replace GPUs.
- No claim that a smartphone can literally match the aggregate compute, storage, bandwidth, concurrency and reliability of a hyperscale data centre.
- No use of peak optical operations/s as a substitute for end-to-end useful-task throughput.
- No assumed quantum advantage without comparison to the best classical method including data loading and measurement.
- No assumption that optical compute is automatically low-energy after laser, modulation, detection, conversion and control are counted.
- If compact models cannot meet quality/privacy/latency targets, or accelerator overhead erases gains, narrow the use case rather than inflate claims.

## 10. Initial research disposition

**Program target:** DATA-CENTER-CAPABILITY COMPRESSION TO SMARTPHONE-CLASS AI  
**Approach:** heterogeneous co-design; classical digital + classical photonic + quantum photonic + neuromorphic + memory-centric + algorithmic compression.  
**Quantum photonics:** include as a research lane and specialized coprocessor candidate, not the default engine for all AI.  
**First practical milestone:** offline phone AI baseline using existing hardware and compact open-weight models, then add specialized accelerators only when measured benefit is positive.

## References

1. PsiQuantum et al., “A manufacturable platform for photonic quantum computing,” Nature (2025): https://www.nature.com/articles/s41586-025-08820-7
2. Basani, Niu & Waks, “Universal logical quantum photonic neural network processor via cavity-assisted interactions,” npj Quantum Information (2025): https://www.nature.com/articles/s41534-025-01096-9
3. Aharonovich, Crozier & Neshev, “Programmable integrated quantum photonics,” Nature Photonics (2026): https://www.nature.com/articles/s41566-025-01830-x
4. “Recent progress towards large-scale integrated photonic quantum computation,” npj Nanophotonics (2026): https://www.nature.com/articles/s44310-026-00114-8
5. “Experimental quantum-enhanced kernel-based machine learning on a photonic processor,” Nature Photonics (2025): https://www.nature.com/articles/s41566-025-01682-5
6. “Universal photonic artificial intelligence acceleration,” Nature (2025): https://www.nature.com/articles/s41586-025-08854-x
7. “Deep neural network inference on an integrated, reconfigurable photonic tensor processor” (2026): https://pmc.ncbi.nlm.nih.gov/articles/PMC13066431/

**Research-Sync:** main
