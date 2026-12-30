#!/usr/bin/env python3
"""Toy frame manifest version and source epoch separate from identity."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    rows=[b"ABC",b"DEFG",b"HIJ"];identity=b"toy-A"
    wire=b"".join(struct.pack(">IH",i,len(b))+b for i,b in enumerate(rows))
    base=struct.pack(">H",len(identity))+identity+struct.pack(">II",len(rows),sum(map(len,rows)))+wire
    def manifest(version,epoch):return struct.pack(">BI",version,epoch)+base
    a=manifest(1,2);old=manifest(1,1);other=manifest(2,2)
    def weak(m):return pin(m[5:])==pin(base)
    def admit(m,expect):return weak(m) and pin(m)==expect
    assert all(weak(m) for m in (a,old,other))
    assert admit(a,pin(a)) and not admit(old,pin(a)) and not admit(other,pin(a))
    assert admit(old,pin(old)) and admit(other,pin(other))
    return dict(evidence_class="ACTUAL_HOST_FRAME_MANIFEST_VERSION_EPOCH_SCOPE",base_bytes=len(base),scoped_bytes=len(a),unscoped_old_epoch_and_other_version_match=True,independent_scope_pin_denies_both=True,caller_replaced_pin_accepts=True,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
