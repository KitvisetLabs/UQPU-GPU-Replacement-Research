#!/usr/bin/env python3
"""Toy frame transcript identity separate from content and frame metadata."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    rows=[b"ABC",b"DEFG",b"HIJ"]
    wire=b"".join(struct.pack(">IH",i,len(b))+b for i,b in enumerate(rows))
    def manifest(identity):
        return struct.pack(">H",len(identity))+identity+struct.pack(">II",len(rows),sum(map(len,rows)))+wire
    a=manifest(b"toy-A");b=manifest(b"toy-B")
    def weak(m):return pin(m[7:])==pin(a[7:])
    assert weak(a) and weak(b) and len(a)==len(b)
    def admit(m,expected):return weak(m) and pin(m)==expected
    assert admit(a,pin(a)) and not admit(b,pin(a)) and admit(b,pin(b))
    return dict(evidence_class="ACTUAL_HOST_FRAME_MANIFEST_IDENTITY_SCOPE",wire_bytes=len(wire),manifest_bytes=len(a),same_frame_count_total_and_payload=True,unscoped_identity_alias=True,independent_manifest_pin_denies=True,caller_replaced_pin_accepts=True,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
