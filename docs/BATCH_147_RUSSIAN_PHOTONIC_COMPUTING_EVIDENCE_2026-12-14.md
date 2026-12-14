# Batch 147 — Russian photonic computing evidence and UQPU integration

**Date:** 2026-12-14  
**Scope:** literature surveillance and cross-lane research planning only  
**Evidence status:** mixed primary institutional reporting, peer-reviewed task-specific study, and secondary reporting; NOT REPRODUCED BY UQPU.

## New artifact

- [Literature watch — Russian photonic computing (Sarov, Sber, Samara)](docs/literature_watch/2026-12-14-russian-photonic-computing-sarov-sber-samara.md)

## Main findings

1. Sarov/NCPM (Rosatom) is reported to have integrated a photonic coprocessor with a conventional electronic computer. The latest public report gives just over 10^17 operations/s but does not define the operation/precision basis sufficiently for comparison with NVIDIA GPU FLOPS. The report says the 2024 two-year target was above 10^19 operations/s, so the current reported value is below that target.
2. Sber's optoelectronic tensor processor is reported at up to 1 TOPS, 600 MHz, using a 32×32 matrix-vector operation per clock cycle. This remains a prototype/company-reported figure.
3. Samara University's photonic image/video processor has a peer-reviewed 2026 task-specific comparison reporting roughly an order-of-magnitude lower power than GPU-class platforms for high-dimensional image/video recognition. This is not a general LLM or arbitrary workload result.
4. The Russian Altai neuromorphic chip is tracked as a neighboring electronic neuromorphic architecture, not mislabeled as photonics.

## Lane deltas

- A: freeze useful-output workload and compiler/offload interface; test transformer-relevant kernels only after vision benchmark replication.
- C: count memory, input encoding, E/O and O/E conversion, ADC/DAC, readout, buffering and host movement.
- D: compare diffractive optics, integrated photonic tensor cores and hybrid optoelectronic architectures; specify precision, wavelength, matrix shape, drift and calibration.
- E: require wall-plug and component-level energy including lasers, controls, detectors, conversion, host and cooling.
- F: compare matched accuracy, throughput, p50/p95 latency, joules and cost per accepted task against tuned GPU/CPU/NPU baselines.
- G: model photonic fabrication, alignment, packaging, test, yield and amortized cost.

## Decision and gates

**Disposition:** PROMISING SPECIALIZED ACCELERATOR / HYBRID BACKEND; NOT A GENERAL GPU REPLACEMENT. No 100× universal NVIDIA advantage accepted.

Next gates: source pinning; replicate the peer-reviewed video/image workload; freeze output quality and datasets; measure end-to-end wall-plug energy and latency; test held-out scenes/devices/wavelengths; only then investigate transformer kernels and tokens/s.

No physical hardware experiment, UQPU reproduction, procurement, paid service, or external spend was performed or authorized.

**Research-Sync:** main
