# Batch 148 — Integrated photonic + quantum-photonic + neuromorphic AI architecture for smartphone-class systems

**Date:** 2026-12-14  
**Objective:** Add quantum photonic research to the existing photonic/GPU-replacement program and define a cross-lane architecture whose long-term target is to compress useful data-centre AI capabilities into smartphone-class hardware.

## New primary artifact
- [Integrated architecture and research plan](docs/architecture/2026-12-14-data-center-ai-capability-to-smartphone-integrated-photonic-quantum-neuromorphic.md)

## Literature added
- Nature 2025: manufacturable silicon photonic quantum-computing platform.
- npj Quantum Information 2025: universal logical quantum photonic neural-network processor proposal.
- Nature Photonics 2026: programmable integrated quantum photonics review.
- npj Nanophotonics 2026: large-scale integrated photonic quantum computation review, including QML.
- Nature Photonics 2025: experimental quantum-enhanced kernel-based ML on a photonic processor.
- Nature 2025: universal photonic AI acceleration, including ResNet, BERT and Atari DRL.
- 2026 integrated reconfigurable photonic tensor processor for DNN inference.

## Architecture integration
Classical CPU/NPU/GPU + classical photonic tensor acceleration + quantum photonic specialized coprocessor + neuromorphic sensing + memory-centric compute + heterogeneous runtime + model compression/sparse execution.

## Critical qualification
Quantum photonics is not assumed to be a general LLM accelerator or GPU replacement. Published photonic quantum platforms have significant state preparation, photon loss, heralding, detection, control and sometimes cryogenic requirements. Quantum advantage must be demonstrated against strong classical baselines with data loading, shots, readout and post-processing included.

The smartphone objective is capability compression, not literal replication of a hyperscale data centre's aggregate compute, storage, concurrency or reliability. The practical path starts with offline-first compact models on current phone hardware and adds optical/quantum/neuromorphic hardware only when end-to-end tests show positive benefit.

## Research lanes
A models/compiler/workloads; B quantum algorithms/QML; C memory and optical/electrical interconnect; D devices and fabrication; E energy/thermal; F matched benchmarks/economics; G manufacturing/yield; H heterogeneous runtime/security.

## First gates
1. Define frozen offline smartphone workload suite and current-phone baseline.
2. Optimize model quality per joule using distillation, quantization, sparse routing, KV-cache compression and retrieval.
3. Reproduce classical photonic AI benchmarks and account for conversion overhead.
4. Test one narrow quantum photonic kernel/sampling use case against best classical methods.
5. Integrate only components that pass end-to-end task, energy, thermal and cost gates.

No hardware prototype, procurement, or physical quantum experiment is claimed or authorized.

**Research-Sync:** main
