#!/usr/bin/env python3
"""Toy read-event transcript-derived counters and independent provenance."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from fractions import Fraction as F
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec
    f=Pauses(wire[:50],{1,3});events=[];prefix=bytearray()
    while True:
        k=1 if len(prefix)==50 else min(4,50-len(prefix));b=f.read(k)
        events.append((k,255 if b is None else len(b)))
        if b is None:continue
        if not b:break
        prefix.extend(b)
    def encode(v):return b"QEV1"+b"".join(struct.pack("<BB",*x) for x in v)
    def count(v):
        if not v or v[-1]!=(1,0) or any(k<1 or k>4 or (n!=255 and n>k) for k,n in v):return None
        returned=sum(n for _,n in v if n!=255)
        if returned!=50:return None
        return sum(k for k,_ in v),sum(n==255 for _,n in v)
    expected=pin(encode(events));fake=[x for x in events if x[1]!=255]
    assert count(events)==(59,2) and count(fake)==(51,0)
    def resume(v,expect):
        if pin(encode(v))!=expect:return None,"pin"
        t=count(v)
        if not t:return None,"semantic"
        bc,pc=t;g=Pauses(wire[50:],{1,3});buf=bytearray()
        while True:
            k=1 if len(buf)==50 else min(4,50-len(buf))
            if bc+k>117:return None,"byte"
            bc+=k;b=g.read(k)
            if b is None:
                pc+=1
                if pc>3:return None,"pause"
            elif not b:break
            else:buf.extend(b)
        assert pin(prefix+buf)==pin(wire)
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(prefix+buf)[H.size:])),3)
        return str(F(*r[0])),"complete"
    assert resume(events,expected)==(None,"pause") and resume(fake,expected)==(None,"pin") and resume(fake,pin(encode(fake)))==("2","complete")
    return dict(evidence_class="ACTUAL_HOST_EVENT_TRANSCRIPT_COUNTER_PROVENANCE",actual_events=len(events),actual_transcript_bytes=len(encode(events)),actual_counters=count(events),omitted_pause_counters=count(fake),independent_event_pin_rejects_omission=True,self_rehashed_omission_revives=True,protected_event_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
