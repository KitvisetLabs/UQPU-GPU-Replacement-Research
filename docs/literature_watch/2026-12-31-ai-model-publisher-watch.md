# Official AI model publisher watch — 2026-12-31

**Evidence class:** publisher metadata / technical-report review only.  
**Starting main SHA:** `a94cf375204c36afd3f714f02fd12883ac469878` (pre-change exact-head CI: five push workflows succeeded).  
**Scope:** NVIDIA, Alibaba/Qwen, DeepSeek and Wan official model, code, API and report sources.  
**Safety / cost boundary:** no model weights downloaded; no inference, training or benchmark run; no paid cloud/QPU/API calls; no personal ChatGPT conversation data uploaded.

## Executive delta

1. **Three exact model revisions were added to the model registry:** NVIDIA CodonFM EnCodon-5B, EnCodon-5B-CDWT and Alpamayo2-Edge. All are research-reference-only; their weights were not downloaded.
2. **DeepSeek-V4.1-Flash-1214 is open weights, not API-only.** The 2026-12-14 changelog updates the Web/App/API alias to 1214; separately, the pinned HF model card and technical report expose the checkpoint. The HF card labels the repository MIT and lists 48 safetensors shards totalling 510 GB. The existing registry row was corrected. No bytes were downloaded or hashed.
3. **C-RADIOv5-B/H were already in the registry.** This watch adds the important license split: NVIDIA Open Model License for weights versus a non-commercial NVIDIA Source Code License for the NVlabs/RADIO source repository.
4. **Wan2.7 and Wan3.0 are hosted/API products in the official Model Studio documentation, not public open-weight checkpoints.** Wan2.2-Animate-2 remains the latest verified open Wan checkpoint found.
5. **GR00T 2 and Nemotron 4 Super remain announcement/whitepaper-stage for this registry:** no exact public checkpoint revision was verified. No model execution or full A–H integration cycle is claimed.

## 1. NVIDIA — newly admitted exact checkpoints

### CodonFM EnCodon 5B and 5B-CDWT

- NVIDIA Technical Blog announcement: **2026-12-02**, “Boost Protein Expression and Predict Variant Effects with CodonFM 5B.” It announces two 5-billion-parameter codon-sequence models, random codon masking and codon-weighted masking.
- Exact immutable checkpoint-upload revisions:
  - [nvidia/CodonFM-Encodon-5B-v1](https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1/tree/9b0f243a7b342cd87aa553d5771a747e8fcf0d85) — `9b0f243a7b342cd87aa553d5771a747e8fcf0d85`.
  - [nvidia/CodonFM-Encodon-5B-CDWT-v1](https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1/tree/52edb5681a3ff45f218467b298328072d1960e03) — `52edb5681a3ff45f218467b298328072d1960e03`. This is the full checkpoint-upload commit; the current main display exposes only an abbreviated head, so the registry pins the full weight commit rather than guessing the abbreviated head.
- **Classification:** open weights under the custom NVIDIA Open Model License Agreement; not OSI-approved open-source. The [NVIDIA-BioNeMo/CodonFM code repository](https://github.com/NVIDIA-BioNeMo/CodonFM/tree/db0689a057334efb8138c5c599ee5521743c1b13) is Apache-2.0; code and weight licenses are separate.
- **Data:** the official 2025 CodonFM preprint describes about 131 million protein-coding sequences from more than 22,000 species drawn from NCBI RefSeq. No standalone downloadable training-corpus release or separate dataset license was located. That preprint covers the earlier 80M–1B family; no separate 5B technical report was found.
- **Runtime / scale:** model card reports about 4.85B parameters and a 19.4 GB FP32 checkpoint; 40 GB GPU or larger is recommended, with A100 testing and Ampere/Hopper-class NVIDIA support. The official example uses CUDA. This is a specialized biological sequence model, not a phone-class general assistant.
- **Evidence boundary:** NVIDIA's blog reports GFP/luciferase expression and variant-scoring results; those are publisher-reported biological experiments, not UQPU project results. No model weights or biological datasets were downloaded.

### Alpamayo2-Edge

- The official [NVlabs/alpamayo2-edge README](https://github.com/NVlabs/alpamayo2-edge/tree/02f55a7aeabc1a2b9f7a80445c08e40bddc89f5e) pins [nvidia/Alpamayo2-Edge](https://huggingface.co/nvidia/Alpamayo2-Edge/tree/f8951d095de3589b3face1dec3f4394c8ecedb38) at `f8951d095de3589b3face1dec3f4394c8ecedb38`.
- The HF card dates the checkpoint **2026-11-10**; NVIDIA DRIVE Downloads lists package v1.0 on **2026-12-03**. These are different publication/package surfaces and are both retained rather than collapsed into one inferred date.
- **Classification:** open weights under OpenMDW 1.1 (custom terms), with Apache-2.0 source code. It is not an unrestricted OSI-open-source model.
- **Scale / runtime:** about 2.45B backbone parameters plus a 0.2B action expert; public model metadata reports about 5.3 GB. The source README states a 16 GB GPU minimum; the DRIVE package page cites H100 80 GB validation. It is a specialized vision-language-action driving model, not a phone runtime.
- **Data / scope:** PhysicalAI-Autonomous-Vehicles and PhysicalAI-Autonomous-Vehicles-NuRec dataset access/terms are separate from model weights. No data or weights were downloaded. No dedicated Alpamayo2-Edge technical report was located in the official card/repository. The related Alpamayo2-Edge-Robotics variant has a research-only NVIDIA license and no full immutable checkpoint SHA verified in this pass, so it was not admitted.
- **Decision:** registry-only research reference. No autonomous-driving or robotics integration is proposed.

### C-RADIOv5-B/H — already registered; new license/runtime interpretation

- Official HF cards date both variants **2026-12-28**:
  - [C-RADIOv5-B](https://huggingface.co/nvidia/C-RADIOv5-B/tree/f149b7fd8b6d75bc8fa261c305f64b675039ff7c), revision `f149b7fd8b6d75bc8fa261c305f64b675039ff7c`, 86M ViT-B/16 backbone.
  - [C-RADIOv5-H](https://huggingface.co/nvidia/C-RADIOv5-H/tree/0f319589a7fffbcb60d8f4c3d91c12989c087028), revision `0f319589a7fffbcb60d8f4c3d91c12989c087028`, 652M ViT-H/16 backbone.
- The cards describe distillation from SigLIP2 so400m NaFlex, DINOv3-7B, SAM ViT-H and Depth Anything 3 Mono-Large. The B backbone count is not the whole deployment footprint: adaptor/decoder components and, for text tasks, an external SigLIP2 text tower add dependencies.
- **Weights:** NVIDIA Open Model License Agreement (custom). **Source code:** [NVlabs/RADIO](https://github.com/NVlabs/RADIO/tree/22e6bdf89b6e62400d048cefe9f738b9174b6f79) at `22e6bdf89b6e62400d048cefe9f738b9174b6f79` is under the NVIDIA Source Code License, which restricts code use to non-commercial research/evaluation. Do not infer commercial rights for the code from the model-weight license.
- **Data:** the cards describe NV-CC-Img-Text-Dataset at roughly 2B images and synthetic annotations/captions; no standalone public dataset artifact or dataset license was located. The cards list ImageNet, ADE20K, Pascal VOC, RefCOCO/gRefCOCO and depth/scene datasets for evaluation.
- **Runtime:** PyTorch, Transformers and torch.hub are documented; the HF path uses `trust_remote_code=True`. The cards report A100 testing and NVIDIA GPU/TAO support, but no Android/phone runtime or phone-class latency, RAM, energy or thermal measurement. No dedicated C-RADIOv5 technical report surfaced; the cards cite earlier RADIO/AM-RADIO, PHI-S, FeatSharp and C-RADIOv4 work. The project registry's general-visual-reference-only boundary remains in force: do not expand into detection, targeting, robotics or remote-code execution.
- Vendor-reported zero-shot/KNN and dense-task improvements are not independent UQPU measurements. No weights or remote code were executed.

### Other NVIDIA checkpoints and announcements already tracked

- [Qwen4-35B-A3B-FP4-Local](https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local/tree/06e1b4b830f9964d31ced556565973f779aeed24), revision `06e1b4b830f9964d31ced556565973f779aeed24` — model card release **2026-12-21**, Apache-2.0, about **34.3 GB**; a Blackwell-local quantized checkpoint, not a phone-size model.
- [Qwen3.8-Flash-Next-FP4-Local](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local/commit/fa08c786a1d0239a9fd81aa1c6c6f2c2973d0418), revision `fa08c786a1d0239a9fd81aa1c6c6f2c2973d0418` — release **2026-10-05**, about **96 GiB**, 125B total / 6B active plus 51B n-gram embeddings and 4B MTP; vLLM validation only on RTX PRO 6000 Blackwell and DGX Spark. Its NVFP4 scale format still requires NVIDIA containers; upstream vLLM support is not yet available. Download terms are NVIDIA Open Model Agreement plus the base Qwen Community License 1.0. The card lists calibration/training subsets of Nemotron-Post-Training-Dataset-v3, Nemotron-Post-Training-Dataset-v2 and Nemotron-Pretraining-Dataset, with 500M text tokens repeated for 3 epochs; no separate new dataset release was found. Not phone-class and not deployed through an HF Inference Provider.
- [Nemotron 3.5 Decision 8B BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/cb83b363e8cbef0b2345a5f656eee0c5fc820146), revision `cb83b363e8cbef0b2345a5f656eee0c5fc820146`; [NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4/tree/0fd7092f83574b762c23aef162fe79b1c651b368), revision `0fd7092f83574b762c23aef162fe79b1c651b368` — release **2026-12-15**, 8.49B parameters and 128K context; BF16 is listed around 17 GB and NVFP4 around 7.09 GB. OpenMDW 1.1 is a custom weight license, not OSI-approved open source. Official runtime references include Transformers 5.23+, vLLM and SGLang; NVFP4 is Blackwell-oriented.
- [Nemotron 4 Super announcement](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) — announced **2026-12-01** for early 2027; announcement only, no public checkpoint revision verified. Do not list as released.
- [GR00T 2 research page](https://research.nvidia.com/labs/gear/gr00t-2/) — November 2026 whitepaper/announcement, with “Code Available in December” wording. The official [NVIDIA/Isaac-GR00T repository](https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f) was checked at commit `83485ee431d67abd90f3d7032e917df368bef05f` (2026-12-08); its tree has no GR00T 2 paths. No public exact GR00T 2 checkpoint or code revision was verified by 2026-12-31. The page reports a 2B GR00T 2 Lightning variant and 124 ms onboard Jetson Thor prediction, plus Human-1M-100K open data; these are publisher-reported robotics results, not project measurements.

## 2. Alibaba / Qwen

- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8): official release **2026-12-04**, Apache-2.0. The model card notes a **2026-12-07 MTP-module update** while main weights remained unchanged. The official [Qwen4 repository](https://github.com/QwenLM/Qwen4/tree/a2d8b7b6ebc9500b13725877f2cefacae5e72e25) includes `tech_report.pdf`; the report file is present, but its contents were not parsed in this cycle. The repository has no standalone LICENSE file, so do not infer separate repository-code rights from the weight license.
- [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/812d96e10a0dd82b69d749e68693698cf6c36daa): the **2026-08-26** release remains tracked. It is downloadable open weights under the custom Qwen Community License 1.0, not unrestricted OSI-open-source; check commercial-service/AI-work-assistant restrictions before use.
- No additional exact Qwen checkpoint revision was admitted in this cycle. Qwen4/Qwen3.8 entries were not duplicated.

## 3. DeepSeek

- [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522), exact revision `1589ebaad349c28fa53ee02584ff0b48c1728522`, corresponds to the official **2026-12-14** update. The official changelog records the Web/App/API update and unchanged API alias; the pinned HF model card and technical report separately establish the open-weight checkpoint. The HF card labels both repository and weights **MIT**; it is therefore open weights plus hosted API, not API-only.
- The HF file tree lists **48 safetensors shards** and about **510 GB** total. This is metadata only; no shard was downloaded or hashed. The HF card lists Transformers, vLLM, SGLang and Docker Model Runner paths, and a 1M context / at least 256K output window.
- The [technical report](https://arxiv.org/abs/2609.19969), published **2026-09-17**, describes a 552B backbone, 8B active parameters during prefill, 16B during decode, a 45T-token multimodal pretraining corpus, 890 bytes/token global KV cache, and persistent KV cache around one-eighth of the earlier V4-Flash footprint. The HF card's “763B params” display and the report's “552B backbone” are not reconciled; retain both definitions rather than silently treating them as the same count.
- The official [deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe/tree/935817c66f5d6e64838f419692545f06787e485f) repository is MIT and supplies Rust/Python prompt encoding and response parsing; it does not supply the inference engine or transport. No model execution or API request was made.

## 4. Wan

- The latest verified open Wan checkpoint in this cycle remains [Wan2.2-Animate-2-14B](https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B/tree/6e8f1973bf0abc2aafd517992e8b6d88c3c46e69), released **2026-08-07**, with Apache-2.0 weights and inference code. The official repo documents multi-A800 inference requirements; it is not a phone checkpoint.
- Official Alibaba Cloud Model Studio's new-models page dates the Wan2.7 snapshot release **2026-07-01** for service IDs `wan2.7-t2v-2026-06-12` and `wan2.7-r2v-2026-06-12` (snapshots as of 2026-06-12). The current model catalogue was updated **2026-12-25** and lists additional mutable aliases. These are hosted/API model versions, not immutable weight commits; no public Wan2.7 weight revision or model license was found.
- Alibaba Cloud Model Studio's official new-models page dates `wan3.0-video` to **2026-08-06** and `wan3.0-video-prime` to **2026-08-20**. The API reference was updated **2026-12-01** and the model catalogue **2026-12-25**. These are hosted/API products; no public Wan3.0 checkpoint, Git revision or model-weight license was found.
- The official Wan-Animate-2 README has a valid [arXiv:2608.06009 badge/link](https://arxiv.org/abs/2608.06009), but its BibTeX block still contains the stale placeholder `TODO.06009`. Use the badge-linked paper, not the stale BibTeX identifier.

## 5. A–H impact and evidence boundary

| Lane | Literature impact | Evidence / blocker |
|---|---|---|
| A — Quantum programming/runtime | DeepSeek KV-cache compression is a model/runtime design input; C-RADIOv5-B is a small visual-feature candidate; CodonFM and Alpamayo are specialized references. | Literature only; no new software fixture or quantum-cloud result. Keep the existing software-first quantum-cloud priority unchanged. |
| B — Cloud/QPU providers | DeepSeek and Wan expose hosted APIs; no provider was called and no paid route was tested. | No credentials, provider execution or QPU cost evidence. |
| C — State/memory/data movement | DeepSeek report gives concrete HBM/SSD cache claims; large checkpoint and context metadata matter. | Paper-reported bytes/token only; no independent cache or memory measurement. |
| D — Device/chip/fabrication | Cards identify A100/H100/Blackwell/Jetson support boundaries. | No phone, CPU/NPU, PPA, silicon or physical measurement. |
| E — Materials/energy/cooling | No new evidence. | No joules/task, battery, thermal or cooling measurement. |
| F — Economics/benchmarks/evidence | License distinctions, file sizes, parameter-count discrepancy and data provenance are recorded. | No matched project benchmark, total-cost or commercial-rights clearance. |
| G — Manufacturing/equipment | No new evidence. | No process, yield, equipment or manufacturing-cost data. |
| H — Strategy/finance/future industries | Domain-specific candidates and API-only products are separated from phone-class claims. | No commercial deployment, market-size or ROI claim. |

This is a **targeted literature-watch delta**, not a completed integrated A–H experiment cycle. The automated cold-start audit enumerated all 28 A–H pair opportunities and all eight lanes; this watch did not run pairwise integration experiments or validate a new cross-lane architecture. Inaccessible branch/fork source-to-main coverage remains unclaimed. No model was run.

## 6. Reproducible cold-start handoff

### Primary next task — UACE-001-T04-DSV41-KV-001

**Goal:** independently reconstruct the DeepSeek-V4.1-Flash paper's KV-cache accounting without downloading the 510 GB model or using paid compute.

1. Re-read the canonical [README](../../README.md), [scope audit](../RESEARCH_SCOPE_AUDIT_2026-12-29.md), [AIR-001](../AI_RESEARCH_UNIVERSE_JEPA_WORLD_MODELS_AND_OPEN_AGENTS.md), [UACE-001](../UNIVERSAL_AI_COST_REDUCTION_FULL_STACK_EFFICIENCY.md), [SFSC-001](../../research_lanes/A_quantum_programming_runtime/SMALL_FAST_SOFTWARE_AI_MODEL_COMPRESSION_RESEARCH_2026-12-28.md), this watch and the current model registry before starting.
2. Read arXiv:2609.19969 and extract the CED, CSA2, FP4-KV and SWA Bounded Replay assumptions. Separate global HBM KV from persistent SSD/host KV.
3. Recompute the reported 890 bytes/token and roughly 1/8 persistent-cache ratio from the paper's definitions. Build a transparent worksheet for 128K and 1M context, batch 1/2/4, and the stated V4-Flash baseline. Keep units, layer/head counts, precision and cache residency explicit; do not invent missing values.
4. Compare the paper-derived accounting with the existing UACE-001-T04 cache/memory protocol. Identify which savings are architecture-specific and which might transfer to smaller models.
5. Record evidence as PAPER_MODEL / PUBLISHER_REPORTED, not measured. Acceptance requires reproducible arithmetic, cited assumptions, an independent calculation check and explicit unknowns. No latency, energy or cost claim without measurement.

**Hard stop:** no 510 GB checkpoint download, no hosted API, no cloud/QPU spend and no model execution without explicit approval.

### Queued follow-up — UACE-001-T05-C-RADIOv5-01

Metadata/license/runtime gate for C-RADIOv5-B as a general image-feature encoder only. First reconcile the NVIDIA model-weight license, the non-commercial NVlabs/RADIO source-code license, third-party notices and `trust_remote_code=True` requirement. Do not execute remote code or download weights. If commercial rights or a permitted runtime remain unclear, record a license/runtime blocker and stop. Any future evaluation must use a predeclared general image-classification/retrieval task and matched baseline; no detection, targeting or robotics scope.

### Cold-start invariants

- Keep AIR-001, UACE-001 and SFSC-001 as supporting programs; do not replace the primary software-first quantum-cloud execution priority.
- Preserve all eight A–H lanes, the evidence taxonomy, negative controls and no-claim gates.
- Re-read canonical scope and task documents at the start of the next cycle; use exact pinned revisions, not mutable `main` aliases.
- Do not download large weights, execute remote code, call paid APIs/QPU/cloud or upload personal conversation data without explicit approval.
- Never convert publisher-reported benchmarks, model-card sizes or paper arithmetic into UQPU measurements.

## Sources

- [NVIDIA CodonFM 5B technical blog — 2026-12-02](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/) · [CodonFM-5B](https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1/tree/9b0f243a7b342cd87aa553d5771a747e8fcf0d85) · [CodonFM-5B-CDWT](https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1/tree/52edb5681a3ff45f218467b298328072d1960e03) · [CodonFM 2025 preprint](https://research.nvidia.com/labs/dbr/assets/data/manuscripts/nv-codonfm-preprint.pdf) · [NVIDIA-BioNeMo/CodonFM code](https://github.com/NVIDIA-BioNeMo/CodonFM/tree/db0689a057334efb8138c5c599ee5521743c1b13)
- [NVIDIA C-RADIOv5-B](https://huggingface.co/nvidia/C-RADIOv5-B/tree/f149b7fd8b6d75bc8fa261c305f64b675039ff7c) · [C-RADIOv5-H](https://huggingface.co/nvidia/C-RADIOv5-H/tree/0f319589a7fffbcb60d8f4c3d91c12989c087028) · [NVlabs/RADIO license at pinned commit](https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/LICENSE)
- [NVIDIA GR00T 2 whitepaper/research page](https://research.nvidia.com/labs/gear/gr00t-2/) · [Isaac-GR00T repository checked at 2026-12-08 head](https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f)
- [Qwen4 official repository / tech report](https://github.com/QwenLM/Qwen4/tree/a2d8b7b6ebc9500b13725877f2cefacae5e72e25) · [Qwen4 model card](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8) · [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/812d96e10a0dd82b69d749e68693698cf6c36daa)
- [DeepSeek 2026-12-14 changelog](https://api-docs.deepseek.com/updates/) · [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522) · [DeepSeek technical report](https://arxiv.org/abs/2609.19969) · [deepseek-recipe code](https://github.com/deepseek-ai/deepseek-recipe/tree/935817c66f5d6e64838f419692545f06787e485f)
- [Wan2.2-Animate-2 repository](https://github.com/Wan-Video/Wan-Animate-2/tree/3ad2fef7d61d6200c9c653e0fe47be7616b323f3) · [Wan2.2-Animate-2 model card](https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B/tree/6e8f1973bf0abc2aafd517992e8b6d88c3c46e69) · [Wan3.0 API reference](https://help.aliyun.com/en/model-studio/wan3-video-generation-api-reference) · [Wan model catalogue](https://help.aliyun.com/en/model-studio/model-list-video-generation/)
- [Nemotron 3.5 Decision BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/cb83b363e8cbef0b2345a5f656eee0c5fc820146) · [Qwen4 FP4 Local](https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local/tree/06e1b4b830f9964d31ced556565973f779aeed24) · [Alpamayo2-Edge model](https://huggingface.co/nvidia/Alpamayo2-Edge/tree/f8951d095de3589b3face1dec3f4394c8ecedb38) · [Alpamayo2-Edge code](https://github.com/NVlabs/alpamayo2-edge/tree/02f55a7aeabc1a2b9f7a80445c08e40bddc89f5e)