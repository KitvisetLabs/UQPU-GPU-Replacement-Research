# UACE-001-T02 — Hardware Utilization and Bottleneck Profiling

**Status:** protocol ready; no device benchmark has been performed.

## Bottleneck classes

Classify each workload interval as compute-bound, memory-capacity-bound, memory-bandwidth/data-movement-bound, cache/locality-bound, storage/I/O-bound, network-bound, synchronization/launch-bound, queueing/utilization-bound, power/thermal-bound or unknown.

## Required observations

Where exposed by the platform, capture:
- CPU per-core/aggregate utilization, frequency, instructions and cycles;
- GPU/NPU utilization, occupancy, memory bandwidth and engine activity;
- RAM/VRAM allocation peaks, paging, swap and OOM events;
- cache hit/miss and memory-controller counters;
- storage IOPS, throughput, queue depth and latency;
- PCIe/interconnect and network bytes, bandwidth, latency and transfer overlap;
- power, energy, temperature, clocks and thermal throttling;
- queue, preprocessing, transfer, execution, postprocessing and retry time.

Mark each value measured, platform-reported, estimated or unavailable. Vendor counters may not share definitions.

## Profiling sequence

1. Verify baseline correctness.
2. Capture a low-overhead system trace.
3. Add targeted vendor counters only when supported.
4. Separate preprocessing, host-device transfer, kernel execution and postprocessing.
5. Compare cold/warm states and low/high concurrency.
6. Measure sustained behavior after thermal stabilization.
7. Produce a bottleneck timeline and uncertainty statement.
8. Choose one dominant bottleneck and one falsifiable intervention.

## Roofline-style analysis

For suitable kernels, estimate arithmetic intensity and compare achieved throughput/bandwidth with measured platform ceilings. State how ceilings were measured. Advertised peak specifications are not achieved performance. Include occupancy, launch overhead, sparsity overhead and host coordination.

## Safety and deliverables

Keep thermal protections enabled; do not overclock, undervolt or alter firmware for baseline profiling. Record ambient conditions and power source. Deliver inventory, commands, raw/privacy-safe traces, bottleneck evidence, timeline, next hypothesis and validated experiment record.

**Exit criterion:** dominant bottlenecks, uncertainty, telemetry gaps and next falsifiable experiment are documented. Utilization percentage alone is not a diagnosis.