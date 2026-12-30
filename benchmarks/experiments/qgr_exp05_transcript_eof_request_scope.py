#!/usr/bin/env python3
"""Toy exact wire read versus EOF-probe requested-byte budget."""
import json,hashlib,struct,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_scoped_transcript_stream_cap import H,pin
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1]
    op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])))
    wire=H.pack(b"QIT1",pin(op),task,len(records))+records;expected=pin(wire)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";p.write_bytes(wire)
        def route(cap):
            stats={"requested":0,"returned":0,"eof_probe":False}
            h=hashlib.sha256();seen=set()
            with p.open("rb") as f:
                def read(n):
                    if stats["requested"]+n>cap:raise ValueError("request budget")
                    stats["requested"]+=n;b=f.read(n);stats["returned"]+=len(b);h.update(b);return b
                try:
                    if H.unpack(read(H.size))!=(b"QIT1",pin(op),task,len(records)):return None,stats
                    def values():
                        for _ in c:
                            i,v=struct.unpack("<HH",read(4))
                            if i>=len(c) or i in seen:raise ValueError("coverage")
                            seen.add(i);yield F(v)
                    r=incremental(values(),3)
                    if not r[0] or len(seen)!=len(c):return None,stats
                    b=read(1);stats["eof_probe"]=True
                    if b or h.digest()!=expected:return None,stats
                    return str(F(*r[0])),stats
                except (ValueError,struct.error):return None,stats
        total,a=route(101);assert total=="2" and a==dict(requested=101,returned=100,eof_probe=True)
        denied,b=route(100);assert denied is None and b==dict(requested=100,returned=100,eof_probe=False)
        p.write_bytes(wire+b"x");denied,c1=route(101);assert denied is None and c1["returned"]==101
    return dict(evidence_class="ACTUAL_HOST_TRANSCRIPT_EOF_REQUEST_SCOPE",expected_wire_bytes=len(wire),exact_total=total,request101=a,request100=b,trailing101=c1,serialized_wire_and_requested_byte_budgets_distinct=True,file_buffer_and_physical_io_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
