#!/usr/bin/env python3
"""Toy pause budget across segments; reset counters do not prove full admission."""
import struct,json,hashlib
from fractions import Fraction as F
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(records))+records
    def route(global_cap):
        stats={"pauses":0,"requested":0,"returned":0,"completed_segments":0};buf=bytearray()
        for segment in (wire[:50],wire[50:]):
            f=Pauses(segment,{1,3});local=0;part=bytearray()
            while True:
                k=1 if len(part)==len(segment) else min(4,len(segment)-len(part))
                stats["requested"]+=k;b=f.read(k)
                if b is None:
                    local+=1;stats["pauses"]+=1
                    if local>2 or (global_cap is not None and stats["pauses"]>global_cap):return None,stats
                    continue
                stats["returned"]+=len(b)
                if not b:
                    if len(part)!=len(segment):return None,stats
                    break
                part.extend(b)
            buf.extend(part);stats["completed_segments"]+=1
        if pin(buf)!=pin(wire):return None,stats
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",buf[H.size:])),3)
        return str(F(*r[0])),stats
    local,a=route(None);deny,b=route(3);good,c1=route(4)
    assert local==good=="2" and deny is None and a["pauses"]==4 and b["completed_segments"]==1
    assert c1==a
    return dict(evidence_class="ACTUAL_HOST_FRAGMENTED_PAUSE_SEGMENT_SCOPE",local_reset_only=a,global_cap3=b,global_cap4=c1,exact_total=good,local_accept_not_global_budget=True,simulated_stream_only=True,physical_io_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
