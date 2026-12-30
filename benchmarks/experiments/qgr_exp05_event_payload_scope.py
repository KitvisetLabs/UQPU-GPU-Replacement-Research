#!/usr/bin/env python3
"""Toy event metadata digest is not identity of consumed bytes."""
import json,struct
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    a=bytes(range(50));b=a[::-1]
    def read(data):
        f=Pauses(data,{1,3});events=[];buf=bytearray()
        while True:
            k=1 if len(buf)==50 else min(4,50-len(buf));x=f.read(k);events.append((len(events),k,255 if x is None else len(x)))
            if x is None:continue
            if not x:break
            buf.extend(x)
        return b"QEV2"+b"".join(struct.pack("<HBB",*x) for x in events),bytes(buf)
    ea,ba=read(a);eb,bb=read(b)
    assert ea==eb and ba!=bb and pin(ba)!=pin(bb)
    def bind(events,data,scope):return pin(struct.pack("<4s32s32s32s",b"QES1",pin(scope),pin(events),pin(data)))
    expected=bind(ea,ba,b"toy-source-A")
    assert bind(eb,bb,b"toy-source-A")!=expected and bind(ea,ba,b"toy-source-B")!=expected
    return dict(evidence_class="ACTUAL_HOST_EVENT_PAYLOAD_SCOPE",event_bytes=len(ea),payload_bytes=len(ba),metadata_digest_same_for_distinct_payloads=True,combined_payload_scope_digest_denies_changed_payload=True,combined_digest_denies_changed_declared_scope=True,byte_identity_not_external_source_identity=True,protected_event_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
