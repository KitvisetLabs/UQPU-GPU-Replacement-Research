# R100 model source intake

Research-owner: Kanutsanan Pongpanna

Five official publisher lists reopened 2026-12-31 ICT. Three distinct historical records, not new releases:
- [Qwen/Qwen3-32B-GGUF](https://huggingface.co/Qwen/Qwen3-32B-GGUF/commit/938a7432affaec9157f883a87164e2646ae17555): 2025-05-09; Exact upstream card Apache-2.0 label; README and params diff; main Q4_K_M 19.8 GB; repo127 GB across variants. Historical catalog, not a new release, actual weight bytes, resident memory or native execution; verify artifact rights/dependencies.
- [Qwen/Qwen3-VL-2B-Thinking-GGUF](https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking-GGUF/commit/76646427920e08bd278e46af11c5db8532e6a657): 2025-11-01; Exact upstream card Apache-2.0 label; README-only; main Q4_K_M 1.11 GB, distinct projector445/819 MB. Historical catalog, not a new release, actual weight bytes, resident memory or native execution; verify artifact rights/dependencies.
- [Qwen/Qwen3-VL-4B-Thinking-GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking-GGUF/commit/a55c03cbb1dad5a0c678efa066a8dbccf5a8d30e): 2025-11-01; Exact upstream card Apache-2.0 label; README-only; main Q4_K_M 2.5 GB, distinct projector454/836 MB. Historical catalog, not a new release, actual weight bytes, resident memory or native execution; verify artifact rights/dependencies.

304 full observed revisions; 12 code repositories; two code-license unknowns. Prior nine held candidates stay out; no model weights, inference, training, or device fit. Next: verify further official variant histories and artifact-specific licenses. Reproduce: python docs/model-registry/validate_registry.py (Kitviset).
