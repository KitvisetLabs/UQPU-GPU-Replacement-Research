# UACE-001-T03 — Source-to-Binary and Runtime Footprint Optimization

**Status:** protocol ready; no source tree or binary has been modified or benchmarked.

## Measure independently

- Source tree bytes and file count.
- Direct/transitive dependency count, size, licenses and security status.
- Binary/package/container size.
- Clean and incremental build time.
- Cold/warm startup.
- Steady-state and peak RSS/VRAM.
- CPU cycles/instructions and end-to-end latency.
- I/O/network transfer bytes and energy per accepted task where measurable.
- Correctness, security and reliability.

Source LOC and archive compression ratio are descriptive only; neither proves runtime efficiency.

## Candidate ablations

1. Dead-code elimination, tree shaking and unused module removal.
2. Dependency minimization and optional-feature separation.
3. Static versus dynamic linking.
4. LTO and PGO with documented training workload.
5. Compiler flags and target-specific code generation.
6. Constant folding, inlining, vectorization, loop transforms and operator fusion.
7. Data layout, allocator and object-allocation improvements.
8. Compact serialization, zero-copy and memory mapping.
9. AOT versus JIT and reusable kernel/graph caches.
10. Container and runtime image minimization.

Change one factor per ablation before testing combinations.

## Controls

Pin source commit, compiler/linker, flags, dependencies, OS, architecture and runtime. Archive build manifests and logs. Run identical correctness, integration, fuzz and security tests. Separate clean/incremental builds, cold/warm startup and idle/loaded operation. Keep required security mitigations enabled and preserve a reference build.

## Acceptance

Accept only if required tests pass, security/licensing/reliability remain acceptable, and a relevant deployment metric measurably improves. Consider reproducible builds, maintenance cost, portability and platform specificity. Report trade-offs.

## Deliverables and questions

Publish baseline/optimized commit hashes, build manifest, dependency/license inventory, commands, test results, size reports, runtime profiles, raw measurements and reproduction steps.

Questions: when does LTO/PGO pay back its build cost? Which dependencies dominate startup/RAM? Does smaller binary reduce transfer cost but increase runtime work? Which transformations help target hardware? When does static linking increase footprint? What happens to patching and security?