# UACE-001-T04 — Cache, Memory Hierarchy and Compression Laboratory

**Status:** protocol ready; no cache policy or compression method has been benchmarked.

## Layers to inventory

CPU L1/L2/L3; GPU cache/registers/shared memory; SRAM, HBM, DRAM and unified memory; weights and activations; transformer KV cache; prefix/prompt cache; result/response, embedding, feature, retrieval-index and compiled-kernel caches; SSD/NVMe and remote object storage. Record only layers actually present and observable.

## Candidate techniques

- Cache-aware layout, tiling, locality, prefetching and allocator tuning.
- Admission, eviction, TTL, invalidation and tenant isolation.
- Lossless block/dictionary/entropy compression.
- Lossy quantization or low-rank compression with task-specific gates.
- KV-cache quantization, token eviction, paging, sharing, prefix reuse and offload.
- Prompt/context compression, compact embeddings and retrieval indexes.
- Deduplication, content-addressable storage and safe result memoization.
- Recompute-versus-store and compression-aware data movement.

Label transformations lossless or lossy for the exact representation and scope. Approximate semantic reuse is not lossless.

## Experimental matrix

Compare no-cache baseline, warm cache, cold cache, candidate policy/compression, low/high concurrency, short/long context, capacity pressure/eviction, freshness invalidation and multi-tenant isolation. Keep workload, model, hardware and acceptance tests constant.

## Metrics

Hit/miss rate and penalty; cache bytes and metadata overhead; compression ratio; encode/decode time; bytes read/written/transferred; bandwidth; fragmentation; recomputation; p50/p95/p99 latency; correctness/quality; stale-hit rate; cross-tenant leakage; energy and cost per accepted task. For KV cache, include context length, batch/concurrency, tokens retained, bytes/token, paging traffic and generation quality.

## Mandatory gates

- Exact equivalence for methods claimed lossless.
- Predeclared task-specific quality/safety thresholds for lossy methods.
- TTL/invalidation after source, model or data changes.
- Tenant/user-boundary, cache-poisoning and key-collision tests.
- Clear deletion/retention behavior for sensitive entries.

Calculate whether saved memory/I/O exceeds compression/decompression, metadata, invalidation, recomputation and management overhead. Compare cold/warm behavior and publish workload-specific break-even points. No universal cache policy is assumed.

## Deliverables

Cache hierarchy inventory, exact configuration, workload trace, scripts, raw counters/logs, correctness/privacy/freshness tests, validated experiment record, break-even analysis and reproduction instructions.