# Open AI Model Landscape & Reproducible Research Plan
**Research snapshot:** 2026-12-30  
**Repository:** KitvisetLabs/UQPU-GPU-Replacement-Research  
**Status:** literature watch / candidate registry only. No model weights downloaded, no inference benchmark run, and no hardware result claimed.

## 1. Purpose and continuation contract
Track open-weight and genuinely open-source AI model releases from NVIDIA and Alibaba, including Qwen, DeepSeek and Wan. Connect this work to AIR-001 (universal AI), UACE-001 (cost per accepted useful task), SFSC-001 (small/fast models), and the repository's eight A–H research lanes.

Every contribution must be reproducible and useful to a cold-start researcher:
- Record exact upstream model ID, immutable revision/commit, release date, source URL, license and permitted uses.
- Distinguish open source, open weights, open data/recipes, hosted API-only, preview/announcement and unverified claims.
- Preserve model card, technical report, config/tokenizer hashes, inference software versions, quantization, hardware and prompt/evaluation fixtures where licensing permits.
- Never commit model weights or private/personal datasets into Git; use upstream links, checksums and access-controlled storage.
- Report measured results separately from vendor claims. No apples-to-oranges leaderboard comparisons.
- Include setup instructions, exact commands, expected outputs, failure modes, limitations, data provenance and a next-task handoff.
- Review the exact license for each checkpoint and dataset; do not assume every model family is commercially unrestricted.

## 2. First-pass model watch (2026-12-30)

### NVIDIA
| Family / checkpoint | Evidence seen | Research treatment |
|---|---|---|
| Nemotron 3.5 Super VL 120B-A12B | NVIDIA announced 2026-10-15; multimodal text/image/video, hybrid Mamba-2/Transformer MoE; NVFP4 and BF16 variants documented | High-priority VLM/agent candidate. Test document QA, video understanding, tool use, context scaling, quantization and end-to-end cost. |
| Nemotron 3.5 Lightning 30B-A3B | NVIDIA developer material dated 2026-08-11; 30B total / 3B active; MoE, MTP and efficient agent execution | High-priority efficiency and local-serving candidate; test latency/quality/memory and small-footprint deployment. |
| Nemotron 3 Ultra 550B-A55B | HF model card indicates June 2026, 550B total / 55B active, 1M context, OpenMDW 1.1 | Large-scale agent/reasoning comparator; likely infrastructure-heavy, not assumed suitable for a single workstation. |
| Nemotron 4 Super | NVIDIA newsroom announcement dated 2026-12-01 says first family model is expected early 2027 | Announcement only; do not mark as released or benchmarkable until weights and technical artifacts are available. |
| GR00T 2, Cosmos, Alpamayo 2 Edge, CodonFM 5B, Nemotron 3.5 Decision | NVIDIA newsroom lists these open model initiatives on 2026-12-01 | Add to modality-specific watchlists; verify individual weights, licenses, code and reproducibility before promotion to runnable registry. |

### Alibaba / Qwen
| Family / checkpoint | Evidence seen | Research treatment |
|---|---|---|
| Qwen4-35B-A3B | Official Qwen HF model card; released Dec 2026; Apache-2.0; hybrid multimodal MoE, text/image/video input, ~1M context; MTP update 2026-12-07 | Highest-priority current open-weight candidate. Verify upstream architecture/parameter accounting, runtime support, Thai/multilingual quality, video input and actual memory/latency. |
| Qwen3.8-27B and Qwen3.8-Flash-Next | Qwen repository release notes dated Aug 2026 | Retain as predecessor/architecture comparators; do not assume they supersede Qwen4. |
| Qwen family beyond language | Track vision, audio, embedding, reranking, coding and agent checkpoints separately | Build a modality/task matrix; do not collapse all Qwen artifacts into one model entry. |

### DeepSeek
| Family / checkpoint | Evidence seen | Research treatment |
|---|---|---|
| DeepSeek V4.1 Flash-1214 | Official API changelog dated 2026-12-14; updated hosted model endpoint | Latest version found in official changelog, but this is API/service evidence, not proof that matching weights are openly downloadable. Keep in hosted-model watchlist; separately verify any open-weight release. |
| DeepSeek V4.1 Flash-1017 / V4.1 Flash | Official changelog documents Sept/Oct 2026 release lineage | Preserve as version lineage and benchmark baseline only where downloadable artifacts and license are verified. |

### Wan / Alibaba video
| Family / checkpoint | Evidence seen | Research treatment |
|---|---|---|
| Wan2.2 (including TI2V-5B, Animate-14B, S2V-14B) | Official Wan-Video GitHub; Apache-2.0; code/weights and technical material described | Current confirmed open video-generation baseline found. Test generation quality, temporal consistency, controllability, VRAM, throughput and energy. |
| HappyWan | Alibaba Cloud video announcement dated 2026-12-07 describes 45-second generation and up to 70 multimodal references | Treat as announced/hosted product until public weights, code and license are confirmed. Do not label open source. |

## 3. Research questions and experiments
1. Model openness audit: What exactly is open (weights, code, data, recipe, evals)? What license obligations apply?
2. Quality-cost frontier: For a fixed task suite, compare quality/safety/freshness against end-to-end latency, peak RAM/VRAM, energy and cost per accepted useful task.
3. Local and edge feasibility: Determine the smallest quantized/distilled variants that fit available hardware and phone-class targets without assuming hardware capability not yet inventoried.
4. Thai and multilingual capability: Evaluate Thai instructions, Thai-English code switching, long Thai documents, retrieval, summarization and structured extraction with a held-out dataset.
5. Agent reliability: Tool selection, multi-step task completion, recovery from tool errors, prompt injection resistance and reproducibility.
6. Multimodal: Image/document/video understanding for Nemotron Super VL and Qwen4; keep generative video metrics separate from VLM understanding.
7. Model lifecycle: Track upstream releases, security advisories, license changes, deprecations, runtime compatibility and immutable revision hashes.

### Minimum benchmark protocol
- Freeze task definitions, prompts, dataset split and scoring before running.
- Include at least one strong baseline and one smaller/cheaper baseline.
- Record hardware SKU, RAM/VRAM, driver, OS, runtime, model revision, precision/quantization, batch, context and decoding parameters.
- Run warm-up plus repeated trials; publish median and dispersion, not only best run.
- Score task correctness/blind human quality, safety, latency (TTFT and end-to-end), throughput, peak memory, energy and total cost.
- Include failed runs and missing measurements. Use NOT_RUN, DATA_BLOCKED, LICENSE_BLOCKED or UNVERIFIED rather than inventing results.

## 4. Repository layout proposal
- model_registry/README.md — index and inclusion criteria
- model_registry/nvidia/*.yaml
- model_registry/alibaba_qwen/*.yaml
- model_registry/deepseek/*.yaml
- model_registry/wan/*.yaml
- benchmarks/model_eval/README.md — frozen protocol and score schema
- benchmarks/model_eval/manifests/ — immutable run manifests
- benchmarks/model_eval/results/ — machine-readable results
- docs/literature_watch/YYYY-MM-DD-open-model-watch.md — dated release deltas
- datasets/personal_conversation/README.md — schema, consent, redaction, export and provenance policy; no raw personal conversations committed publicly.

## 5. Personal ChatGPT conversation dataset — privacy and ingestion boundary
The assistant does not have direct access to every conversation in the user's ChatGPT account and cannot silently export the account history. The user must obtain an official ChatGPT data export and provide the archive/file through this conversation or an authorized storage connector. Only then can it be parsed, deduplicated, normalized and packaged.

Recommended stages:
1. Obtain the account export using ChatGPT Settings → Data Controls → Export data (or the official privacy portal).
2. Keep the raw export private; never publish it in this public research repository.
3. Create a local/private dataset with conversation IDs pseudonymized, timestamps normalized, roles separated, attachments referenced by hashes, and duplicates detected.
4. Apply user-approved redaction for names, contact details, credentials, exact locations, financial identifiers and other sensitive content. Exclude secrets and third-party private information.
5. Create a public research derivative only from explicitly approved, sanitized material; retain provenance and a data card. Respect OpenAI terms, third-party rights and platform restrictions.
6. Validate JSONL schema, encoding, leakage scan, train/eval contamination and deletion workflow.
7. Upload to Love Money AI only after its exact service URL, account/workspace, API/import mechanism, visibility, retention, licensing and access controls are confirmed. No upload has been performed.

Suggested JSONL fields: record_id, conversation_id_pseudonymous, created_at, role, content_text, content_type, language, topic_tags, project_tags, source_export_hash, redaction_status, sharing_permission, license. Preserve user and assistant turns as separate records and keep the original private archive untouched.

## 6. Cold-start handoff checklist
A new researcher or AI agent should:
1. Read repository README and current research scope audit first.
2. Read AIR-001, UACE-001 and SFSC-001 before selecting a model task.
3. Check the model registry for duplicate entries and newest upstream revision.
4. Verify official sources, exact model revision and license.
5. Select one open task, post a proposed experiment manifest, and freeze it before execution.
6. Run reproducibly; attach logs, hashes, raw metrics and limitations.
7. Submit a PR with a concise finding, evidence class, unresolved questions and next handoff.
8. Never change the project's north-star or claim hardware/quantum advantage based on a model-only result.

## 7. Sources checked
- NVIDIA newsroom, 2026-12-01: https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
- NVIDIA Nemotron 3.5 Super VL announcement, 2026-10-15: https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/
- NVIDIA Nemotron 3.5 Lightning technical blog, 2026-08-11: https://developer.nvidia.com/blog/Nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/
- NVIDIA Nemotron Hugging Face organization: https://huggingface.co/nvidia
- Qwen4 official repository: https://github.com/QwenLM/Qwen4
- Qwen4-35B-A3B model card: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4 release overview: https://huggingface.co/blog/qwen4
- DeepSeek official changelog: https://api-docs.deepseek.com/updates/
- Wan2.2 official repository: https://github.com/Wan-Video/Wan2.2
- Alibaba HappyWan announcement: https://www.youtube.com/watch?v=-WJvhER4bxs

## 8. Immediate next tasks
- MREG-001: create normalized YAML entries with immutable upstream revision, license and modality for each candidate above.
- MREG-002: check official GitHub/HF/ModelScope sources for any later Dec 30 releases and record exact timestamps.
- BENCH-TH-001: freeze Thai + English task set and blind scoring rubric.
- BENCH-EDGE-001: inventory target hardware before selecting runnable model sizes.
- DATA-CHAT-001: user supplies official ChatGPT export; process privately, sanitize, and produce a data card.
- DATA-LM-001: user confirms exact Love Money AI destination and upload method; do not transmit personal data before this.
