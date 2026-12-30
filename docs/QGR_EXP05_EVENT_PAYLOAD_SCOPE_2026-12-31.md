# Event payload scope (2026-12-31 ICT)
Research owner: Kanutsanan Pongpanna.

[R109 event sequence](QGR_EXP05_EVENT_SEQUENCE_PROVENANCE_SCOPE_2026-12-31.md) exact 8de2eea9161b65b2dd8420f21e388037002949cf. Two different toy 50B payloads with identical simulated read/pause event metadata and same event digest. Independently expected combined declared-scope + event + payload digest distinguishes payload and scope, but not external identity. No protected event source or physical I/O, strict inverse unchanged. Conditional adverse test.

Run `python benchmarks/experiments/qgr_exp05_event_payload_scope.py`. Actual immutable CPU CI52815698705 passed: different50B payloads identical68B event metadata digest, combined expected payload/scope digest denies altered bytes/scope. Byte identity not external source identity, protected event source null, simulated only, strict inverse unchanged. [Raw result](../benchmarks/results/qgr-exp05-event-payload-scope-2026-12-31.json).
