#!/usr/bin/env python3
"""Toy finite total and consecutive pause retry limits."""
import struct,json
from fractions import Fraction as F
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(records))+records
    def route(pauses,total_cap,consecutive_cap):
        f=Pauses(wire,pauses);stats={"calls":0,"requested":0,"returned":0,"pauses":0,"max_consecutive":0};streak=0
        def read(k):
            nonlocal streak
            while stats["calls"]<40 and stats["requested"]+k<=120:
                stats["calls"]+=1;stats["requested"]+=k;b=f.read(k)
                if b is not None:streak=0;stats["returned"]+=len(b);return b
                streak+=1;stats["pauses"]+=1;stats["max_consecutive"]=max(stats["max_consecutive"],streak)
                if stats["pauses"]>total_cap or streak>consecutive_cap:raise ValueError("pause cap")
            raise ValueError("work cap")
        try:
            buf=bytearray()
            while len(buf)<len(wire):
                b=read(min(4,len(wire)-len(buf)))
                if not b:raise ValueError("short")
                buf.extend(b)
            if read(1) or pin(buf)!=pin(wire):return None,stats
            r=incremental((F(v) for _,v in struct.iter_unpack("<HH",buf[H.size:])),3)
            return str(F(*r[0])),stats
        except ValueError:return None,stats
    good,a=route({1,3,5},3,2);bad,b=route({1,2,3},3,2);again,c1=route({1,2,3},3,3);bad2,d=route({1,3,5},2,3)
    assert good==again=="2" and bad is bad2 is None
    assert a["pauses"]==b["pauses"]==c1["pauses"]==d["pauses"]==3 and b["returned"]==0
    return dict(evidence_class="ACTUAL_HOST_FRAGMENTED_PAUSE_STREAK_SCOPE",spread=a,burst_consecutive2=b,burst_consecutive3=c1,spread_total2=d,exact_total=good,simulated_stream_only=True,clock_or_network_not_tested=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
