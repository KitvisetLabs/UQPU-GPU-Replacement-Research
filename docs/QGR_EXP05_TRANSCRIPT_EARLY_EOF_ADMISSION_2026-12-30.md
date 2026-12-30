# Transcript early EOF admission (2026-12-30 ICT)
Research owner: Kanutsanan Pongpanna.

[R97 EOF request scope](QGR_EXP05_TRANSCRIPT_EOF_REQUEST_SCOPE_2026-12-30.md) exact 7bdb53cfbf7f1d3c44fdb34b87639ded340d1194. Use known declared100B wire and EOF probe requirement to deny insufficient request cap after verified72B header rather than consuming seven arithmetic records first. Valid101 cap exact T2, trailing deny. Logical read requests and record count only, no physical I/O or hardware resource claim. Strict inverse unchanged; conditional adverse check.

Run `python benchmarks/experiments/qgr_exp05_transcript_early_eof_admission.py`. Actual immutable CPU CI52794448228 passed: cap100 late100 requested/7 arithmetic vs early72/0, cap101 exact T2 and trailing denied. Logical requests only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-transcript-early-eof-admission-2026-12-30.json).
