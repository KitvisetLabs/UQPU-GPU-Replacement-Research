# Event sequence provenance scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R108 event counter](QGR_EXP05_EVENT_TRANSCRIPT_COUNTER_PROVENANCE_2026-12-31.md) exact a2b0666ad2069732d54529b3ffa1bcbc1d394890. Simulated 50-byte stream with numbered events. Compare omissions/reordering and renumbered variants against independently expected event count, sequence and digest. Exact count/sequence alone cannot detect reorder with renumbering. No protected log source or physical I/O, strict inverse unchanged. Conditional adverse test.

Run `python benchmarks/experiments/qgr_exp05_event_sequence_provenance_scope.py`. Proposed until immutable CI.
