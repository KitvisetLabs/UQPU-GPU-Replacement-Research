# Event transcript counter provenance (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R107 semantic counter scope](QGR_EXP05_CHECKPOINT_SEMANTIC_COUNTER_SCOPE_2026-12-31.md) exact 821757cfad6255cb0032d0e26378b38135d60320. Simulated first 50B segment log of requested count/returned count or pause sentinel, derive counters; omit pause events while preserving returned bytes and EOF to create plausible counters. Independent expected log digest denies omission; self-rehashed log may pass. Not protected event measurement, no physical I/O, strict inverse unchanged. Conditional adverse test.

Run `python benchmarks/experiments/qgr_exp05_event_transcript_counter_provenance.py`. Actual immutable CPU CI52812239477 passed: 16-event36B ledger derives59 requested/2 pauses; omitted events derive51/0, independent digest rejects omission, self-rehash revives. Protected event source null, simulated only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-event-transcript-counter-provenance-2026-12-31.json).
