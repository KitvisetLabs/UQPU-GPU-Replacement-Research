# ULTIMATE NORTH STAR — Data Center to One Phone

## Highest long-term mission

The highest long-term objective of the UQPU/UQCS research program is to investigate whether the **useful computing and service capability of an extraordinarily large conventional data-center-scale system can ultimately be compressed into one phone-class physical device**.

The project owner expresses the ambition scale as conventional infrastructure whose present-era value would be on the order of **US$10 trillion to US$100 trillion**, while the future end-user device should cost only **tens of thousands of Thai baht**.

> **This is the project's ultimate long-horizon research target. All other technical, economic, materials, manufacturing, cloud-QPU and strategic work is intended to become a stepping stone toward this objective.**

## Evidence boundary

The US$10T–US$100T number is a **user-defined ambition/scale proxy**. It is **not** a claim that an individual present-day data center actually has that valuation. The project must translate the ambition into measurable useful-service contracts rather than equating financial value directly with computing power.

Likewise, a future phone-class implementation is a target, not a claim about present quantum hardware. Current cloud QPUs, cryogenic systems, classical controls, networking and data-center infrastructure are not phone-class systems.

## Cross-cutting affordability mission

Every phase must also pursue **the lowest defensible total cost per accepted useful AI task**. This is a whole-stack objective, not a model-size-only target. The canonical program is `docs/UNIVERSAL_AI_COST_REDUCTION_FULL_STACK_EFFICIENCY.md` (UACE-001), covering algorithmic work reduction, source/binary/runtime footprint, compiler and kernel optimization, hardware utilization, heterogeneous scheduling, cache and memory hierarchy, KV/prefix/result/embedding caches, storage, networking, distributed serving, energy/cooling, lifecycle cost and end-user affordability.

A proposed optimization counts only when it passes the same workload's quality/safety/reliability requirements and its end-to-end benefit remains after including decompression, recomputation, cache misses, host/device transfers, network, cooling, operations, retries and amortization. Source-code length, parameter count, peak TOPS/FLOPS and cache compression ratio are not substitutes for measured cost per accepted task.

## What must be compressed

A credible path must progressively replace, eliminate, transform or semantically absorb the useful roles of the conventional stack, including:

- GPU compute;
- CPU/general compute;
- NPU/AI accelerator compute;
- RAM;
- VRAM/HBM/accelerator-local memory;
- HDD/SSD/persistent-storage functions;
- interconnect/network/data movement;
- orchestration/control functions;
- AI, HPC, simulation, graphics/media and other application services;
- reliability, recovery and persistence when the application contract requires them.

The project does **not** require the future system to reproduce the internal mechanism of a classical data center. It may use quantum-native algorithms, semantic compilation, compressed state representations, recomputation, photonics, new devices or other scientifically defensible methods if the final application-visible contract is satisfied.

## Phone-boundary rule

The final North-Star claim may count only if the physical and economic boundary is explicit. Any required external resources must be accounted for, including:

- remote cloud/QPU dependency;
- host CPU/GPU/NPU servers;
- external RAM/storage;
- cryogenic plant;
- control electronics;
- network services;
- power conversion/cooling;
- maintenance and replacement;
- state preparation, QEC/error mitigation, shots/retries and output reconstruction.

A handset that merely acts as a terminal to a remote data center does **not** satisfy the ultimate physical-compression goal.

## Evidence-gated development schedule

This roadmap is milestone-gated rather than calendar-promised because the required scientific breakthroughs are not yet known.

### Gate 0 — Current foundation
Software-first quantum programming, provider-neutral cloud-QPU execution, workload contracts, classical baselines, state/I/O accounting and evidence discipline.

### Gate 1 — Verified narrow workload wins
At least one useful workload must achieve accepted output on a real QPU/hybrid path with competitive classical comparison and complete cost accounting.

### Gate 2 — Subsystem functional replacement
Demonstrate progressively stronger contracts for GPU, CPU, NPU, RAM, VRAM/HBM and persistent-storage roles. Literal emulation is not required; application-visible equivalence is.

### Gate 3 — 100× to 100,000,000× economic/computational compression
Progress through measured multiplier tiers while preserving identical useful-output contracts. The project specifically maintains the moonshot hypothesis that one UQPU system may replace approximately 100,000,000 conventional subsystem units for suitable workloads with >=100,000,000× lower total cost.

### Gate 4 — Multi-subsystem node/rack replacement
Combine compute, memory/state, storage, networking and orchestration contracts into one integrated UQPU/UQCS system boundary.

### Gate 5 — Data-center-class service replacement
Demonstrate a growing portfolio of data-center services under measurable throughput, latency, quality, reliability, persistence, energy and lifecycle-cost contracts.

### Gate 6 — Extreme data-center-scale compression
Test whether the integrated architecture can cover the owner-defined US$10T–US$100T conventional-infrastructure capability envelope through actual service/capacity metrics rather than financial analogy.

### Gate 7 — Phone-class physical integration
Reduce the complete required physical system—compute/state/storage/control/interconnect/power/thermal support—to a phone-class device boundary.

### Gate 8 — Affordable end-user economics
Target a device price in the tens of thousands of Thai baht while preserving required useful capability, reliability and lifecycle economics.

## Software and model compression is a first-class path

The North Star explicitly includes a software-first route: develop much smaller software systems and AI models that preserve the useful capability and responsiveness of larger systems for defined workloads. Research must optimize algorithms, representations, model architecture, parameter/activation/KV-cache footprint, compiler/runtime, memory movement and energy together. A smaller artifact alone is not sufficient; accepted task quality and end-to-end latency must be measured on the same declared hardware boundary. This is a workload-by-workload hypothesis, not a claim of universal equivalence. The canonical program is `research_lanes/A_quantum_programming_runtime/SMALL_FAST_SOFTWARE_AI_MODEL_COMPRESSION_RESEARCH_2026-12-28.md`.

## Relation to the Eight-Lane research system

Every lane contributes to this North Star:

- **A — Quantum Programming / Compiler / Runtime:** find semantic and algorithmic transformations that collapse classical work and state requirements.
- **B — Cloud QPU / Provider Integration:** use today's QPUs as the fastest experimental platform on the path toward future compact hardware.
- **C — Memory / State / Storage / Data Movement:** determine what can be eliminated, compressed, recomputed or represented differently while preserving application semantics.
- **D — Devices / Chip Architecture / Fabrication / Packaging:** derive the physical architecture needed for progressively smaller integrated systems.
- **E — Materials / Biomass / Energy / Cooling / Infrastructure:** reduce material, thermal, energy and infrastructure burden.
- **F — Economics / Benchmark / Evidence / Integration:** prevent false compression claims and measure total cost/useful service.
- **G — Manufacturing Equipment & Software:** develop the production systems required to manufacture compact future quantum/photonic/electronic hardware economically.
- **H — Ketskaew Chulamani / Kanusanan Pongpanna Model:** align financing, industry-building and long-horizon strategic development around the ultimate mission.

## Permanent interpretation

The project's earlier goals—100× minimum economic advantage, 100,000,000× moonshot, 100-million-unit subsystem replacement, quantum-cloud programming, NPU/GPU/CPU replacement, memory/storage research, materials, fabrication and strategic financing—are **not separate end goals**. They are research layers and milestones toward the ultimate objective:

```text
Conventional data-center-scale useful capability
        -> semantic/algorithmic compression
        -> quantum/UQPU subsystem replacement
        -> integrated UQCS
        -> extreme physical + economic compression
        -> one phone-class device
        -> affordable end-user price
```

## Scientific status

**Status: LONG-HORIZON MOONSHOT / NOT_YET_DEMONSTRATED.**

No current result in this repository establishes data-center-to-phone equivalence, 100-million-unit universal replacement, or 100,000,000× end-to-end advantage. Progress must remain falsifiable, benchmarked and openly documented, including negative or impossible results.
