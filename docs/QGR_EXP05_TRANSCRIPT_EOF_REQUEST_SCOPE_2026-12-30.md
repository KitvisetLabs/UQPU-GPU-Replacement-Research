# Transcript EOF request scope (2026-12-30 ICT)
Research owner: Kanutsanan Pongpanna.

[R96 stream cap](QGR_EXP05_SCOPED_TRANSCRIPT_STREAM_CAP_2026-12-30.md) exact d7981ec744bdfd3356ba1b8be4421338069fce18. The 100B serialized wire cap excluded EOF probe. Independent request budget counts every requested byte including zero-byte EOF response. Test cap100 vs101 and trailing byte. Actual toy file only, no physical I/O/OS buffer or workspace bound, strict inverse unchanged. Conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_transcript_eof_request_scope.py`. Proposed until immutable CI.
