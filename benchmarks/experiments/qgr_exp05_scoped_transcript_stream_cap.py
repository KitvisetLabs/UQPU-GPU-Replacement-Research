#!/usr/bin/env python3
"""Toy tagged transcript read with predeclared scope and exact cap."""
import json,hashlib,struct,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
H=struct.Struct("<4s32s32sI")
def pin(b):return hashlib.sha256(b).digest()
def packet():
    vals=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*vals);task=pin(b"toy-rhs-A")
    records=struct.pack("<"+"HH"*7,*(v for i in idx for v in (i,vals[i])))
    wire=H.pack(b"QIT1",pin(op),task,len(records))+records;expected=pin(wire)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"toy";path.write_bytes(wire)
        def route(cap,pin_expected):
            stats={"read":0,"max_read":0};h=hashlib.sha256();seen=set()
            with path.open("rb") as f:
                def read(n):
                    b=f.read(n);stats["read"]+=len(b);stats["max_read"]=max(stats["max_read"],n);h.update(b)
                    if len(b)!=n:raise ValueError("short")
                    return b
                try:
                    if cap<H.size:return None,stats
                    magic,operator,scope,n=H.unpack(read(H.size))
                    if (magic,operator,scope)!=(b"QIT1",pin(op),task) or n!=4*len(vals) or H.size+n>cap:return None,stats
                    def values():
                        for _ in vals:
                            i,v=struct.unpack("<HH",read(4))
                            if i>=len(vals) or i in seen:raise ValueError("coverage")
                            seen.add(i);yield F(v)
                    res=incremental(values(),3)
                    if not res[0] or len(seen)!=len(vals) or f.read(1) or h.digest()!=pin_expected:return None,stats
                    return str(F(*res[0])),stats
                except ValueError:return None,stats
        good,stats=route(len(wire),expected);assert good=="2" and stats["read"]==len(wire)
        deny,short=route(len(wire)-1,expected);assert deny is None and short["read"]==H.size
        for bad in (wire[:-1],wire+b"x",H.pack(b"QIT1",pin(op),task,65535)+records,H.pack(b"QIT1",pin(op),pin(b"other"),len(records))+records):
            path.write_bytes(bad);assert route(len(bad),pin(bad))[0] is None
        path.write_bytes(wire);assert route(len(wire),b"0"*32)[0] is None
    return dict(evidence_class="ACTUAL_HOST_SCOPED_TRANSCRIPT_STREAM_CAP",wire_bytes=len(wire),header_bytes=H.size,exact_total=good,positive=stats,one_less_cap_header_only=short,malformed_rehashed_and_wrong_pin_denied=True,cap_only_counts_serialized_expected_wire=True,operator_provenance_fixture_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
