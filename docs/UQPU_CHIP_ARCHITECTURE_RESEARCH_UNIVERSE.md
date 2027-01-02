# UQPU Semiconductor & Processor Architecture Research Universe

**Program ID:** UQPU-CHIP-001  
**Parent program:** UACE-001 — Universal AI Cost Reduction & Full-Stack Efficiency  
**Status:** open research taxonomy and contributor program; no new chip has been taped out or measured by this document  
**Scope:** processor architecture, semiconductor devices, memory technologies, interconnects, packaging, fabrication, design automation, compilers, systems and economics for affordable AI and general-purpose computing.

> [!IMPORTANT]
> **เป้าหมายหลักร่วม • เศรษฐกิจชุมชน เมืองใหม่ และอุตสาหกรรมแห่งอนาคต**  
> ตรวจเพชรสำหรับกระจายความร้อนแยกจากเพชรผลึกเดี่ยวที่ใช้สร้างโพรงแสง ทวนคุณภาพชิ้นงาน ความแม่นยำและพลังงานต่อภารกิจ AI หรือควอนตัมโฟโตนิกส์ก่อนนำผลไปใช้ในงานพลังงาน  
> [แผนร่วมจากไร่สู่เมืองและเศรษฐกิจอวกาศ](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/241027f01f703c40ff0cd341f8999d628ac5aa91/docs/LOCAL_CARBON_NEW_CITY_GOLD_AND_SPACE_2027-01-02.md) · [หลักฐานและข้อจำกัด](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/63e6f4612fe098f6b22dde5296b7b7591c6e979c/research/external-sources/2027-01-02-gold-fusion-photonics-and-propulsion.md)

> [!IMPORTANT]
> **ยุทธศาสตร์วัสดุแห่งอนาคตจากเกษตรท้องถิ่น • ชิปและระบบ AI**  
> [ฟางข้าว • หญ้าแพงโกล่าแห้ง • ใบอ้อย](https://github.com/KitvisetLabs/Pangola-Grass/blob/9e80af256b4cfe7d605c5f304e8c6d80222d26c7/research/operations/PG_BIOMASS_FUEL_LOCAL_CARBON_SUPPLY_CHAIN_2027-01-02.md) → ศึกษาถ่านร่วมผลิตและทางเลือกแยกสารตั้งต้นสำหรับคาร์บอนไฟเบอร์ กราฟีน เพชรสังเคราะห์ และแบตเตอรี่ความจุสูง  
> ให้วัดอุณหภูมิรอยต่อและกำลังไฟที่ภาระงาน AI เดียวกัน ทดสอบการรั่วไฟฟ้าและความคงทนหลังรอบอุณหภูมิ เทียบชุดประกอบมาตรฐานก่อนเลือกวัสดุแพ็กเกจ  
> **สถานะ** ข้อเสนอวิจัย ยังไม่มีการรับรองผลิตภัณฑ์จากวัตถุดิบท้องถิ่นในแผนนี้

## 1. Mission

Explore every credible processor and chip-design direction that could improve one or more of: useful work per joule, useful work per second, memory capacity/bandwidth per cost, latency, area, yield, reliability, manufacturability, programmability, upgradeability and total cost per accepted AI task.

Do not assume that one architecture will replace all others. The research objective is a portfolio of complementary designs, including hybrid systems. A chip that wins a matrix-multiplication microbenchmark may lose at application level due to memory, data conversion, host control, software maturity, yield, packaging, cooling or utilization.

## 2. Taxonomy: processor and execution architectures

Treat these as overlapping axes, not mutually exclusive product categories.

### 2.1 General-purpose and instruction-driven processors
- Scalar, superscalar, out-of-order and in-order pipelines.
- VLIW, EPIC, microcoded and horizontally/vertically microprogrammed designs.
- CISC and RISC families; open and extensible ISAs including RISC-V; custom domain-specific instructions.
- 8/16/32/64/128-bit and mixed-width datapaths; fixed, floating, decimal, posit, logarithmic and custom numeric formats.
- SIMD, vector-length-agnostic/vector processors, packed-SIMD, predicated/vector-mask execution.
- Multicore, manycore, SMT, heterogeneous big/little cores, clustered and tiled processors.
- DSP, media, packet, cryptographic, compression, database and signal-processing processors.
- CPU + accelerator SoCs and modular heterogeneous processing systems.

### 2.2 Parallel, tensor and dataflow architectures
- GPU SIMT/SIMD, vector engines, tensor cores and matrix engines.
- TPU-like systolic arrays, weight-stationary/output-stationary/row-stationary dataflows.
- Spatial architectures, coarse-grained reconfigurable arrays (CGRAs), fine-grained reconfigurable logic and FPGA fabrics.
- Dataflow graphs, token/data-driven, asynchronous and self-timed execution.
- Streaming processors, pipeline fabrics, graph processors and sparse linear algebra engines.
- Domain-specific ASICs, fixed-function engines and programmable accelerators.
- Dynamic reconfiguration, partial reconfiguration, runtime dataflow selection and composable accelerator tiles.
- Wafer-scale engines and large reticle-limited multi-die fabrics.

### 2.3 Memory-centric and non-von-Neumann architectures
- Processing-in-memory (PIM), near-memory processing (NMP), logic-in-memory and compute-in-memory (CIM).
- Digital, analog and mixed-signal CIM; SRAM-CIM, DRAM-CIM, flash-CIM and emerging nonvolatile-memory CIM.
- Associative/content-addressable memory (CAM/TCAM), in-memory search, database and retrieval engines.
- Data-centric, active-memory, cache-resident and memory-disaggregated architectures.
- Recompute-versus-store, hierarchical memory-compute and near-sensor/ in-sensor compute.
- Dataflow architectures that minimize operand movement and external memory traffic.

### 2.4 Neuromorphic and brain-inspired architectures
- Spiking neural networks (SNN), event-driven and asynchronous processors.
- Digital, analog and mixed-signal neuron/synapse circuits.
- Local synaptic memory, plasticity/learning-on-chip and adaptive/event-based routing.
- Crossbar and non-crossbar neuromorphic topologies; hierarchical and 3D neuromorphic fabrics.
- Sensor-near event processing, robotics and always-on edge intelligence.
- Hybrid neuromorphic + conventional CPU/GPU/NPU/CIM systems.

### 2.5 Analog, mixed-signal and unconventional computation
- Analog vector/matrix engines, continuous-time and sampled analog computation.
- Charge-domain, current-mode, voltage-mode, switched-capacitor and time-domain computing.
- Stochastic/probabilistic processors and probabilistic bits.
- Oscillator-based, Ising and physical optimization machines; evaluate only against matched classical baselines.
- Approximate, low-precision and error-tolerant computing with explicit error budgets.
- Cellular-automata, reservoir, dynamical-system and physical computing approaches.
- Reversible and adiabatic logic, asynchronous and low-voltage logic.
- Hybrid analog front-end + digital correction/calibration systems.

### 2.6 Photonic, optical and optoelectronic processors
- Integrated photonic neural networks and optical matrix-vector multiplication.
- Mach–Zehnder interferometer meshes, microring resonators, wavelength-division multiplexing and coherent/incoherent optical compute.
- Free-space optical, diffractive and Fourier optics computation.
- Photonic tensor/dataflow engines, optical interconnects and optical I/O chiplets.
- Electro-optic, all-optical and optoelectronic hybrid designs.
- Photonic memory/synapse concepts and photonic-electronic-neuromorphic hybrids.
- RF/analog photonic signal processing where useful.
- Evaluate laser/modulator/detector/ADC-DAC/control/calibration and memory costs end-to-end, not just optical core throughput.

### 2.7 Spintronic, magnetic and emerging device-based processors
- Spin-transfer torque and spin-orbit torque devices; magnetic tunnel junctions.
- Domain-wall, skyrmion, spin-wave/magnonic and oscillator-based computing.
- Spintronic memory-compute and neuromorphic synapses.
- Ferroelectric devices, FeFET/FeRAM, negative-capacitance and ferroelectric logic.
- Memristors and resistive switching devices, including ReRAM crossbars.
- Phase-change memory (PCM) compute and storage.
- Superconducting digital logic, Josephson junction, single-flux-quantum and cryogenic computing.
- Carbon-nanotube, graphene, 2D-material and nanowire transistor logic.
- Molecular, DNA and chemical computing as exploratory, highly specialized directions.
- Track device variability, endurance, retention, write energy, read disturb, thermal budget, CMOS compatibility and manufacturing yield.

### 2.8 Quantum and quantum-inspired processors
- Gate-model superconducting, trapped-ion, neutral-atom, photonic, silicon-spin and other qubit technologies.
- Quantum annealing and analog quantum simulators.
- Topological-qubit approaches and fault-tolerant logical-qubit architectures.
- Quantum memory, control/readout electronics, cryogenic integration and error correction.
- Hybrid quantum-classical and quantum-inspired classical accelerators.
- Benchmark specific candidate workloads against the strongest classical algorithm on comparable cost, accuracy, data movement, wall-clock time and energy. Do not assume quantum speedup for general AI, inference or matrix multiplication.

## 3. Semiconductor device and process technology

Study device physics and manufacturability as separate axes from processor architecture:
- CMOS planar scaling, FinFET, gate-all-around nanosheet/nanowire, forksheet and complementary FET (CFET).
- Fully depleted SOI, FD-SOI, silicon-on-insulator, body-bias and ultra-low-power processes.
- Backside power delivery, buried power rails, backside interconnect and power-integrity co-design.
- High-k/metal gate, strain engineering, new channel materials and contact resistance reduction.
- Silicon photonics, III-V integration, germanium, graphene, carbon nanotubes and transition-metal dichalcogenide (TMD) 2D semiconductors.
- Ferroelectric, magnetic, phase-change, resistive-switching and superconducting device stacks.
- Monolithic 3D sequential integration and heterogeneous 3D integration.
- Radiation tolerance, high-temperature, low-temperature and harsh-environment devices when relevant.
- Open PDKs, mature/legacy nodes, specialty processes and multi-project wafer (MPW) routes for low-cost research.

For every device proposal, document: process node and actual design rules (if known), voltage, frequency, leakage, switching energy, variability, endurance, retention, thermal budget, yield assumptions, design-kit availability, foundry access, testability and estimated non-recurring engineering (NRE). Do not equate smaller advertised node labels with lower system cost or higher efficiency.

## 4. Memory technologies and hierarchy

Evaluate the complete hierarchy and its fit with each processor:
- Register files, SRAM, eDRAM, DRAM, LPDDR, DDR, GDDR and HBM generations.
- 2.5D/3D stacked memory, hybrid bonding and logic-on-memory.
- NAND flash, NOR flash, SSD, persistent memory and storage-class memory.
- MRAM (including STT/SOT), ReRAM, PCM, FeRAM/FeFET and other emerging NVM.
- Cache architectures, victim/sector caches, scratchpads, software-managed local memory and distributed shared memory.
- CXL and memory pooling/disaggregation, coherent and non-coherent fabrics.
- Compression, deduplication, quantization, tiering, near-data processing and KV/prefix-cache placement.

Measure capacity, bandwidth, latency, random access, energy/bit, cost/bit, endurance, retention, error rates, controller overhead, packaging and software support.

## 5. Interconnect, topology and packaging

- On-chip network topologies: mesh, torus, ring, tree, fat-tree, crossbar, hierarchical, flattened butterfly and application-specific fabrics.
- Circuit-switched, packet-switched, optical, wireless/on-chip RF and hybrid interconnects.
- Coherent and non-coherent chip-to-chip fabrics; die-to-die links and open interface standards.
- 2D monolithic SoC, multi-chip modules, chiplets, 2.5D interposer, silicon bridges, fan-out and 3D stacking.
- TSV, micro-bump, hybrid/direct bonding, active interposer and silicon photonic interposer.
- Heterogeneous integration of logic, SRAM, HBM, analog, RF, photonics, sensors and power management.
- Wafer-scale integration, wafer-to-wafer/die-to-wafer bonding and known-good-die strategies.
- Thermal-aware floorplanning, liquid/immersion/microfluidic cooling as research options, power delivery and signal/power integrity.

Track package yield, known-good-die test, link energy/bit, bandwidth, latency, reach, thermal coupling, repairability, assembly cost and supply-chain constraints.

## 6. Design methodologies and automation

- RTL design, high-level synthesis (HLS), hardware description languages and hardware construction languages.
- Open-source and commercial EDA: synthesis, place-and-route, timing closure, formal verification, DFT, physical verification and signoff.
- Chisel, SpinalHDL, Amaranth, SystemVerilog, VHDL and other reproducible design flows.
- RISC-V/custom ISA generation, compiler intrinsics, LLVM/MLIR, instruction selection and auto-vectorization.
- AI-assisted EDA, machine-learning placement/routing, design-space exploration, surrogate models and Bayesian optimization.
- Parameterized generators, reusable IP blocks, open hardware, modular chiplets and interface standards.
- Formal methods, equivalence checking, property-based verification, simulation, emulation and FPGA prototyping.
- Security architecture: secure boot, isolation, memory protection, side-channel resistance, fault injection, supply-chain provenance and hardware roots of trust.
- Design-for-test, built-in self-test, yield learning, reliability, aging, ECC and field diagnostics.

## 7. AI hardware/software co-design

Co-design the model and the silicon rather than treating the model as fixed:
- Model architecture, sparsity, MoE routing, quantization, low-rank, distillation, token/sequence reduction and conditional compute.
- Operator fusion, compiler scheduling, kernel generation, graph execution, memory planning and runtime mapping.
- Mixed precision, adaptive precision, error correction and approximate arithmetic.
- Dataflow mapping for attention, MLP, convolution, state-space models, graph networks, diffusion, JEPA/world models and multimodal models.
- KV-cache, retrieval, embedding, prefix and activation memory placement.
- Multi-chip scheduling, collective communication, fault tolerance and elastic scaling.
- On-device personalization, privacy-preserving/federated learning and local-first inference.
- Workload-specific accelerators plus a programmable fallback path.

## 8. Research evaluation framework

Every proposal must have a declared maturity label:
- **R0 Concept:** conceptual design, no implementation.
- **R1 Analytical:** equations, architecture model or analytical estimate.
- **R2 Simulated:** simulator/model results with version and assumptions.
- **R3 RTL/functional prototype:** functional model or RTL verified by tests.
- **R4 FPGA/emulation:** mapped to FPGA/emulator; not equivalent to silicon PPA.
- **R5 Silicon prototype:** fabricated/tested silicon with measurement method.
- **R6 Reproduced:** independent team reproduced key results.
- **R7 Productized:** manufacturing, reliability, software and lifecycle evidence.

Report PPA (power, performance, area), energy per accepted task, throughput, latency distribution, memory capacity/bandwidth, data movement, utilization, precision/quality, thermal behavior, yield assumptions, NRE, unit cost, packaging, software maturity and lifecycle cost. Separate measured silicon data, FPGA data, simulation, analytical estimates and vendor claims.

Mandatory comparisons:
1. Strongest practical baseline on the same workload and precision/quality target.
2. End-to-end system including memory, host, conversion, I/O, cooling and software.
3. Same process/package assumptions where comparison claims require it.
4. Area and power budgets including peripheral circuits, ADC/DAC, clocking, SRAM, PHY and controllers.
5. Performance under realistic batch sizes, context lengths, sparsity, utilization and sustained thermal load.
6. Error bars, run-to-run variation, failures and negative results.

No claim of superiority from peak TOPS/FLOPS alone. No comparison of theoretical device energy with measured full-system energy without an explicit boundary warning.

## 9. Open collaboration and reproducibility contract

Any researcher, student, organization or AI agent may propose a direction, challenge assumptions, reproduce results or submit a competing architecture subject to repository contribution rules and applicable licenses.

### Cold-start reading order
1. Repository README and north-star constraints.
2. This architecture research universe.
3. UACE-001 affordability mission and experiment schema.
4. Relevant work package, benchmark protocol and research gap.
5. Existing issues, decisions, results and worklog.
6. Create a branch/issue/PR; do not overwrite another contributor's experiment.

### Required proposal/experiment record
- Stable ID, title, authors/contributors and contact/agent capability disclosure (voluntary).
- Architecture family and subfamily; device/process assumptions.
- Target workload and why this architecture might help.
- Block diagram, dataflow, memory hierarchy and interconnect.
- ISA/programming model/compiler/runtime assumptions.
- RTL/source/simulator/EDA versions and license/provenance.
- Baseline, hypothesis, falsifier and acceptance criteria.
- Area/power/performance/cost methodology and measurement boundary.
- Verification, security, reliability, thermal and manufacturability risks.
- Reproduction commands, artifacts, limitations, negative results and next action.

Use public or synthetic datasets until rights and privacy are clear. Never imply that public repository access grants foundry, EDA, cloud, hardware, spending or privileged execution access. Costly fabrication, paid compute and external commitments require explicit human approval.

## 10. Initial open research work packages

| ID | Track | Initial deliverable |
|---|---|---|
| CHIP-T01 | Architecture atlas | Expand taxonomy, literature map and maturity matrix |
| CHIP-T02 | CPU/RISC-V/custom ISA | Baseline cores, vector extensions and task-specific instructions |
| CHIP-T03 | GPU/TPU/tensor/dataflow | Reconfigurable arrays, sparsity and dataflow mapping |
| CHIP-T04 | FPGA/CGRA/reconfigurable | Open prototype and compiler mapping |
| CHIP-T05 | Memory-centric/CIM/PIM | SRAM/DRAM/NVM compute models and peripheral-aware analysis |
| CHIP-T06 | Neuromorphic/spiking | Event-driven workloads, SNN mapping and energy measurements |
| CHIP-T07 | Analog/mixed-signal/stochastic | Precision, noise, calibration and end-to-end break-even |
| CHIP-T08 | Photonic/optical | Optical compute/interconnect and electro-optic overhead models |
| CHIP-T09 | Spintronic/memristive/ferroelectric | Device-to-architecture models and endurance/yield limits |
| CHIP-T10 | Quantum/quantum-inspired | Workload-specific advantage tests against classical baselines |
| CHIP-T11 | Emerging CMOS/beyond-CMOS devices | Device physics, process compatibility and PPA models |
| CHIP-T12 | Memory technology/hierarchy | SRAM/DRAM/HBM/NVM/cache and capacity-bandwidth-cost trade-offs |
| CHIP-T13 | Interconnect/chiplets/3D/wafer-scale | NoC, die-to-die, packaging, thermal and yield exploration |
| CHIP-T14 | EDA/RTL/formal/open silicon | Reproducible open design-to-verification flow |
| CHIP-T15 | AI/compiler/runtime co-design | Map modern model families to heterogeneous compute |
| CHIP-T16 | System economics/manufacturing | NRE, wafer/package yield, unit cost, lifecycle and repairability |
| CHIP-T17 | Independent reproduction | Reproduce and critically review published/claimed results |

Each track should create smaller issues with clear ownership, dependency, acceptance criteria and evidence class. Parallel work is encouraged; integrate results through common schemas and cross-track review.

## 11. First milestones

1. Build a literature-backed architecture atlas with citations, date, maturity and open questions.
2. Select 3–5 low-cost open-source simulation/RTL/FPGA routes before any fabrication proposal.
3. Establish a common benchmark set and full-system cost ledger through UACE-001 T01/T02.
4. Model baseline RISC-V/vector, systolic/tensor, CGRA/FPGA and memory-centric candidates.
5. Add exploratory photonic, neuromorphic, analog-CIM, spintronic and quantum tracks with honest maturity boundaries.
6. Compare hybrid combinations, not only isolated chips.
7. Publish reproducible artifacts and independent reviews.

## 12. Current evidence boundary

This document establishes a broad research taxonomy, work packages and collaboration contract. It does not report a new chip design, RTL implementation, tape-out, measured silicon result, verified PPA, quantum advantage, cost reduction or performance win. Literature claims must be checked against the original papers and reproduced where possible. The taxonomy is intentionally extensible; contributors should add missing device families and architectures with citations rather than claim the list is permanently exhaustive.
