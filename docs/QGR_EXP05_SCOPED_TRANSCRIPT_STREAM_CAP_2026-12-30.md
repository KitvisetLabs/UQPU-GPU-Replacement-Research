# Scoped transcript stream cap (2026-12-30 ICT)
Research owner: Kanutsanan Pongpanna.

[R95 ordered transcript scope](QGR_EXP05_ORDERED_TRANSCRIPT_TASK_SCOPE_2026-12-30.md) exact 1616a03ee3a15d1d5a689259cf1cc7eac79e8822. Temporary file tagged QIT1 header72B, per-record4B; predeclared scope/pin and serialized cap before consuming records, exact count and uniqueness, full digest before accepted T2. One-less cap header-only; malformed rehashed length/scope/short/trailing and wrong expected pin deny. Cap counts expected serialized wire only, excludes in-memory operator, set, Python workspace and EOF probe. No physical/native/hardware claim or strict inverse relaxation. Conditional adverse analysis.

Run `python benchmarks/experiments/qgr_exp05_scoped_transcript_stream_cap.py`. Actual immutable CPU CI52790602947 passed: tagged100B wire, 72B header, exact T2; one-less cap denies after header72B, rehashed malformed and wrong expected digest deny. Serialized cap only, no physical resource or strict inverse change. [Raw result](../benchmarks/results/qgr-exp05-scoped-transcript-stream-cap-2026-12-30.json).
