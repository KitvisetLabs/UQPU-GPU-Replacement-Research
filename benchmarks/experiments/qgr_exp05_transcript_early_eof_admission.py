#!/usr/bin/env python3
"""Toy early EOF-inclusive read admission vs after-work denial."""
import json,hashlib,struct,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_scoped_transcript_stream_cap import H,pin
def packet():
    vals=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1]
    op=struct.pack("<7H",*vals);task=pin(b"toy-rhs-A");records=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,vals[i])))
    wire=H.pack(b"QIT1",pin(op),task,len(records))+records;expected=pin(wire)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";p.write_bytes(wire)
        def route(cap,early):
            stats={"requested":0,"arithmetic_records":0};h=hashlib.sha256()
            with p.open("rb") as f:
                def read(n):
                    if stats["requested"]+n>cap:raise ValueError("request cap")
                    stats["requested"]+=n;b=f.read(n);h.update(b);return b
                try:
                    if H.unpack(read(H.size))!=(b"QIT1",pin(op),task,len(records)):return None,stats
                    if early and H.size+len(records)+1>cap:return None,stats
                    seen=set()
                    def values():
                        for _ in vals:
                            i,v=struct.unpack("<HH",read(4))
                            if i>=len(vals) or i in seen:raise ValueError("coverage")
                            seen.add(i);stats["arithmetic_records"]+=1;yield F(v)
                    r=incremental(values(),3)
                    if not r[0] or len(seen)!=len(vals) or read(1) or h.digest()!=expected:return None,stats
                    return str(F(*r[0])),stats
                except (ValueError,struct.error):return None,stats
        late,l=route(100,False);early,e=route(100,True);good,g=route(101,True)
        assert late is early is None and l==dict(requested=100,arithmetic_records=7) and e==dict(requested=72,arithmetic_records=0)
        assert good=="2" and g==dict(requested=101,arithmetic_records=7)
        p.write_bytes(wire+b"x");assert route(101,True)[0] is None
    return dict(evidence_class="ACTUAL_HOST_TRANSCRIPT_EARLY_EOF_ADMISSION",late_cap100=l,early_cap100=e,cap101=g,exact_total=good,trailing_denied=True,host_read_request_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
