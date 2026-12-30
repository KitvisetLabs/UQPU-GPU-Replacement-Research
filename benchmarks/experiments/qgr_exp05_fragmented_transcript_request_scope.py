#!/usr/bin/env python3
"""Toy fragmented reads: requested allowance distinct from returned-byte length."""
import json,io,struct
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_scoped_transcript_stream_cap import H,pin
class Fragment(io.BytesIO):
    def read(self,n=-1):return super().read(min(n,4) if n>=0 else n)
def packet():
    vals=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*vals);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,vals[i])))
    wire=H.pack(b"QIT1",pin(op),task,len(records))+records
    def route(cap,chunk):
        f=Fragment(wire);stats={"requested":0,"returned":0,"calls":0}
        def exact(n):
            out=bytearray()
            while len(out)<n:
                k=min(n-len(out),chunk)
                if stats["requested"]+k>cap:raise ValueError("cap")
                stats["requested"]+=k;stats["calls"]+=1;b=f.read(k);stats["returned"]+=len(b)
                if not b:raise ValueError("short")
                out.extend(b)
            return bytes(out)
        try:
            head=exact(H.size);assert H.unpack(head)==(b"QIT1",pin(op),task,len(records))
            body=exact(len(records));r=incremental((F(v) for _,v in struct.iter_unpack("<HH",body)),3)
            if stats["requested"]+1>cap:raise ValueError("eof cap")
            stats["requested"]+=1;stats["calls"]+=1
            tail=f.read(1);stats["returned"]+=len(tail)
            if tail or pin(head+body)!=pin(wire):return None,stats
            return str(F(*r[0])),stats
        except ValueError:return None,stats
    denied,a=route(101,72);good,b=route(101,4);wide,c=route(1000,72)
    assert denied is None and good==wide=="2" and b["requested"]==101 and b["returned"]==100
    assert c["requested"]>b["requested"] and c["returned"]==100
    return dict(evidence_class="ACTUAL_HOST_FRAGMENTED_TRANSCRIPT_REQUEST_SCOPE",wire_bytes=len(wire),wide_cap101=a,chunk4_cap101=b,wide_cap1000=c,exact_total=good,simulated_fragmented_stream_only=True,buffer_and_physical_io_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
