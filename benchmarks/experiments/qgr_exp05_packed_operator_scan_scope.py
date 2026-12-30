#!/usr/bin/env python3
"""Bounded packed integer operator scan plus random-access schedule, toy only."""
import json,struct,hashlib,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_index_permutation_schedule_scope import H,schedule
def pin(x):return hashlib.sha256(x).hexdigest()
def packet():
    vals=[2,2,5,5,5,5,5];order=[2,3,4,5,6,0,1];raw=struct.pack("<7H",*vals);cp=pin(raw);sc=schedule(cp,order)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"operator";p.write_bytes(raw)
        def route(expected,cap,mutate=False):
            stats=dict(scan_bytes=0,access_bytes=0,max_read=0)
            with p.open("r+b") as f:
                def scan():
                    f.seek(0);h=hashlib.sha256()
                    for _ in vals:
                        b=f.read(2);stats["scan_bytes"]+=len(b);stats["max_read"]=2
                        if len(b)!=2:return None
                        h.update(b)
                    return h.hexdigest() if not f.read(1) else None
                if scan()!=expected:return None,stats
                if len(sc)>cap:return None,stats
                if H.unpack(sc[:H.size])!=(b"OSP1",len(vals),bytes.fromhex(expected)):return None,stats
                def values():
                    seen=set()
                    for off in range(H.size,len(sc),2):
                        i=struct.unpack("<H",sc[off:off+2])[0]
                        if i in seen or i>=len(vals):raise ValueError("index")
                        seen.add(i);f.seek(i*2);b=f.read(2);stats["access_bytes"]+=len(b)
                        yield F(struct.unpack("<H",b)[0])
                if mutate:f.seek(4);f.write(struct.pack("<H",4));f.flush()
                res=incremental(values(),3)
                if scan()!=expected:return None,stats
                return res[0],stats
        good,a=route(cp,len(sc));assert F(*good)==2 and a["scan_bytes"]==28 and a["access_bytes"]==14
        assert route(cp,len(sc)-1)[0] is None and route("0"*64,len(sc))[0] is None
        bad,b=route(cp,len(sc),True);assert bad is None and b["scan_bytes"]==28
    return dict(evidence_class="ACTUAL_HOST_PACKED_OPERATOR_SCAN_SCOPE",operator_bytes=len(raw),schedule_bytes=len(sc),exact_total=str(F(*good)),positive=a,stable_mutation_denied=True,mutation_scan=b,wrong_pin_and_schedule_cap_denied=True,transient_restored_mutation_not_excluded=True,operator_values_not_materialized_in_route=True,schedule_and_index_set_materialized=True,fixture_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
