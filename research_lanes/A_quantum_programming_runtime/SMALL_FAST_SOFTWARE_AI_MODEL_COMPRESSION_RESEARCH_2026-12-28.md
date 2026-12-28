# Small, Fast Software and AI Models — Data-Center Capability on Phone-Class Hardware

**Track ID:** SFSC-001  
**Primary owner:** Lane A — Workloads, Software, Compiler and Runtime  
**Cross-lane dependencies:** Lane C (memory/state/data movement), Lane D (device/chip architecture), Lane E (power/thermal), Lane F (benchmarks/evidence/economics), Lane G (manufacturing)  
**Status:** RESEARCH_TARGET / DESIGN_AND_BENCHMARKS_REQUIRED  
**Relation to North Star:** A first-class software path toward compressing useful data-centre services into one phone-class physical device.

## 1. Research objective

Develop software, algorithms, runtimes and AI models that are dramatically smaller and more resource-efficient while retaining the useful capability, output quality, reliability and responsiveness of much larger systems on the same defined tasks.

The target is not merely a smaller download. It is a reduction in the complete execution footprint:
- model and application package size;
- peak and steady-state RAM/VRAM and persistent storage;
- compute operations and memory traffic;
- latency, including time-to-first-token and end-to-end task completion;
- energy per accepted task and sustained thermal load;
- external service, network and accelerator dependencies.

The central hypothesis is that software-level and algorithmic improvements can move a meaningful fraction of data-centre-class AI and software functions onto phone-class hardware. This must be tested workload by workload. It is not assumed that a small model can universally equal every large model.

## 2. Research questions

1. How much capability can be retained after reducing parameter count, numerical precision, activation memory and context footprint?
2. Which tasks can be solved by a much smaller specialized model, a collection of cooperating small models, or a routed mixture of experts instead of one general large model?
3. Can better algorithms, representations, search, planning and mathematical reformulation reduce the amount of computation required before hardware acceleration is considered?
4. Can compilation, operator fusion, memory planning, sparsity-aware kernels and data locality deliver higher sustained speed on the same phone hardware?
5. When do retrieval, external memory, caching, context compression or recomputation reduce total resource use without harming answer quality, freshness, privacy or reliability?
6. Can inference-time methods such as early exit, adaptive computation, speculative decoding and dynamic routing reduce average work while preserving output contracts?
7. Which techniques generalize across languages, domains, long contexts, multimodal inputs and out-of-distribution cases?
8. What is the smallest model/software stack that meets a predeclared quality and latency contract for each useful service?

## 3. Research workstreams

### A. Model compression and knowledge transfer
- Teacher–student distillation, including task-specific and multi-teacher approaches.
- Structured and unstructured pruning; neuron, channel, head and layer removal.
- Weight sharing, parameter tying, low-rank factorization and tensor decomposition.
- Quantization across weights, activations and KV cache, including mixed precision and quantization-aware training.
- Sparse models and hardware-aware sparsity; measure actual speed, not theoretical sparsity alone.
- Compact embeddings, tokenizer alternatives and vocabulary/sequence representation studies.
- Adapter, LoRA and modular fine-tuning approaches that avoid duplicating full model weights.

### B. Smaller architectures and conditional computation
- Small language and multimodal model architectures designed around mobile memory bandwidth and compute.
- Mixture-of-experts and conditional routing where only a small fraction of parameters are activated per token/task.
- Dynamic depth, early exits, adaptive token/compute allocation and cascaded small-to-large fallback.
- State-space, recurrent, convolutional, attention-efficient and hybrid architectures.
- Task-specific specialist models coordinated by a compact router.
- Shared backbones and reusable representations across multiple services.

### C. Algorithmic and software-level compression
- Replace unnecessarily expensive algorithms with lower-complexity or approximate methods under explicit error bounds.
- Simplify computation graphs and remove redundant operations or intermediate representations.
- Compile whole workloads rather than optimizing isolated operators only.
- Operator/kernel fusion, graph rewriting, constant folding, dead-code elimination and layout optimization.
- Cache reuse, memoization, incremental computation and selective recomputation.
- Reduce serialization, copying, data conversion, synchronization and host/device transfers.
- Compact software dependencies, runtime services and application packaging; measure startup time and resident memory.
- Use specialized algorithms or deterministic code instead of invoking a general AI model when the task does not need one.

### D. Inference and context efficiency
- KV-cache compression, eviction and reuse.
- Prompt/context compression with preservation tests for critical facts and instructions.
- Retrieval-augmented generation and external memory, with retrieval latency, storage and privacy included.
- Speculative decoding, parallel decoding where valid, batching and continuous batching.
- Adaptive routing by task difficulty, uncertainty and resource budget.
- Output verification and selective escalation to a larger model only when required.

### E. On-device runtime and system co-design
- CPU/GPU/NPU backend selection and heterogeneous scheduling.
- Memory-aware execution, operator placement, zero-copy paths and asynchronous pipelines.
- Thermal-aware sustained-performance control, battery-aware scheduling and graceful degradation.
- Offline-first operation, local persistence and interruption/recovery.
- Model loading, cold-start, update and rollback efficiency.
- Interoperability with the project's semantic IR and provider-neutral execution paths.

## 4. Benchmark and evidence contract

Every claimed improvement must compare a compact candidate with a strong, clearly identified larger baseline on the **same task, input set, output requirements and hardware boundary**, or explicitly disclose any unavoidable difference.

Record at minimum:
- model/software version, architecture, parameter count and artifact size;
- hardware, OS, runtime/compiler, backend, precision and configuration;
- peak and steady-state RAM/VRAM, storage footprint and load/startup time;
- task quality: exact correctness or task-specific quality metrics, plus human evaluation where appropriate;
- end-to-end latency (p50/p95), time-to-first-token, throughput/tokens per second where applicable;
- energy per accepted task, sustained power, temperature and throttling;
- context length, batch/concurrency, input/output lengths and failure rate;
- network/cloud calls, external memory, host support and all excluded resources;
- reproducibility artifacts, dataset provenance, uncertainty and limitations.

**Fairness rule:** Do not describe a candidate as “as capable” or “as fast as a large model” based on parameter count, theoretical FLOPS, a single short prompt, kernel-only timing or unverified vendor claims. Compare accepted task quality and end-to-end response time together. Report the quality–latency–memory–energy Pareto frontier and confidence/uncertainty.

## 5. Experimental ladder

1. Freeze representative tasks and acceptance criteria before tuning.
2. Establish a strong large-model baseline and an optimized software/runtime baseline.
3. Establish phone-class hardware baselines on available devices; record hardware limits rather than assuming them.
4. Apply one compression or algorithmic technique at a time, then test combinations.
5. Run ablations to identify which change caused each gain or quality loss.
6. Evaluate held-out tasks, multilingual coverage, long-context behavior, robustness and safety-relevant failure modes.
7. Measure sustained on-device end-to-end performance, including model load, memory, energy and thermal behavior.
8. Reproduce the result independently and publish negative results.
9. Promote only validated task-specific configurations into the phone-class integration portfolio.

## 6. Success criteria and gates

A work item succeeds only against a pre-registered workload contract. A candidate must:
- meet the task's minimum quality/correctness threshold;
- improve one or more of model size, memory, latency, energy or total cost without violating other mandatory limits;
- disclose trade-offs and failure cases;
- run within the declared device boundary, or label external dependencies explicitly;
- be reproducible from versioned code, model artifacts or hashes, data provenance and configuration.

The long-term ambition is a portfolio of compact software/model systems that jointly cover a growing set of data-centre-class services on one phone-class device. There is no universal percentage or speed-equivalence claim until measured. If a smaller candidate is slower or materially less capable for a task, record that result and retain a larger-model fallback where justified.

## 7. Lane integration

- **Lane A:** owns task selection, model/algorithm design, compression, compiler/runtime and execution.
- **Lane C:** quantifies weights, activations, KV cache, retrieval store, memory bandwidth and data movement.
- **Lane D:** maps compact workloads to mobile-class CPU/GPU/NPU and future integrated devices.
- **Lane E:** measures energy, battery, cooling and sustained thermal limits.
- **Lane F:** owns matched baselines, quality gates, uncertainty, total cost/useful-task and evidence promotion.
- **Lane G:** evaluates whether manufacturing and packaging constraints support the proposed memory/compute architecture.

## 8. Current evidence boundary

This document establishes a research direction and experimental contract. It does **not** claim that any particular compact model already matches a large model in general capability or speed, nor that a phone currently replaces a data centre. Published techniques are candidate methods; each implementation requires current source review and independent, workload-matched measurement.

## 9. Immediate next tasks

- Create a benchmark task set spanning assistant/chat, summarization, translation, retrieval, coding assistance, structured extraction and selected multimodal tasks.
- Select representative large-model and compact-model baselines with documented licenses and reproducible versions.
- Build a phone-device measurement harness for quality, p50/p95 latency, memory, energy and thermal throttling.
- Run a controlled first matrix: quantization × distillation × pruning × runtime/kernel optimization.
- Add a compact-model/software-compression scorecard to the shared A–H integration process.
- Link each experiment to a canonical gap/task record; do not create duplicate competing roadmaps.
