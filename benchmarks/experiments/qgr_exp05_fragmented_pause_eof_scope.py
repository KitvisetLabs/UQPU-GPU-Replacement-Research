#!/usr/bin/env python3
"""Toy fragmented stream would-block sentinel vs EOF, bounded retries."""
import io,struct,json
from fractions import Fraction as F
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_incremental_bounded_resistance_sum import incremental
class Pauses(io.BytesIO):
    def __init__(self,data,pause_at):super().__init__(data);self.pause_at=set(pause_at);self.calls=0
    def read(self,n):
        self.calls+=1
        if self.calls in self.pause_at:return None
        return super().read(min(n,4))
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(records))+records
    def route(data,pauses,byte_cap,call_cap,retry):
        f=Pauses(data,pauses);stats={"requested":0,"returned":0,"calls":0,"pauses":0}
        def read(k):
            while True:
                if stats["requested"]+k>byte_cap or stats["calls"]>=call_cap:raise ValueError("budget")
                stats["requested"]+=k;stats["calls"]+=1;b=f.read(k)
                if b is not None:stats["returned"]+=len(b);return b
                stats["pauses"]+=1
                if not retry:raise ValueError("pause")
        try:
            b=bytearray()
            while len(b)<len(wire):
                part=read(min(4,len(wire)-len(b)))
                if not part:raise ValueError("short")
                b.extend(part)
            if read(1) or pin(b)!=pin(wire):return None,stats
            r=incremental((F(v) for _,v in struct.iter_unpack("<HH",b[H.size:])),3)
            return str(F(*r[0])),stats
        except ValueError:return None,stats
    denied,a=route(wire,{1,27},101,28,True)
    good,b=route(wire,{1,27},106,28,True)
    exhausted,c1=route(wire,{1,27},106,27,True)
    assert denied is None and good=="2" and exhausted is None
    assert b==dict(requested=106,returned=100,calls=28,pauses=2)
    assert route(wire,{1},106,28,False)[0] is None
    assert route(wire+b"x",{1,27},106,28,True)[0] is None
    assert route(wire[:-1],set(),106,28,True)[0] is None
    return dict(evidence_class="ACTUAL_HOST_FRAGMENTED_PAUSE_EOF_SCOPE",byte_cap101=a,byte_cap106=b,call_cap27=c1,exact_total=good,pause_without_retry_short_trailing_denied=True,simulated_stream_only=True,physical_io_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
