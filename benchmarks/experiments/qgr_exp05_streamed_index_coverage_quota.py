#!/usr/bin/env python3
"""Streamed schedule index permutation with explicit seen-bitset cap."""
import json,struct,hashlib,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_index_permutation_schedule_scope import H,schedule
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_resistance_coordinate_certificate import serialize,pin
def streamed(c,op,cp,path,expected,arith_cap,index_cap):
    n=len(c);need=(n+7)//8;stats={"read_bytes":0,"max_read":0,"bitset_bytes":0,"complete":False}
    if n>65536 or pin(op)!=cp or op!=serialize(c,[F(0)]*(n-1)) or need>index_cap:return None,stats
    def values():
        seen=bytearray(need);stats["bitset_bytes"]=len(seen);h=hashlib.sha256()
        with path.open("rb") as f:
            def read(k):
                b=f.read(k);stats["read_bytes"]+=len(b);stats["max_read"]=max(stats["max_read"],k)
                if len(b)!=k:raise ValueError("short schedule")
                h.update(b);return b
            if H.unpack(read(H.size))!=(b"OSP1",n,bytes.fromhex(cp)):raise ValueError("header")
            for _ in range(n):
                idx=struct.unpack("<H",read(2))[0]
                if idx>=n:raise ValueError("range")
                a,b=divmod(idx,8)
                if seen[a]&(1<<b):raise ValueError("duplicate")
                seen[a]|=1<<b;yield c[idx]
            extra=f.read(1);stats["read_bytes"]+=len(extra)
            if extra or h.hexdigest()!=expected:raise ValueError("tail or digest")
            stats["complete"]=True
    g=values()
    try:res=incremental(g,arith_cap)
    finally:g.close()
    if not stats["complete"] or res[0] is None:return None,stats
    return res,stats
def packet():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"s"
        for label,cc,idx,ac,ic in [("seven",[2,2,5,5,5,5,5],[2,3,4,5,6,0,1],3,1),("nine",[2]*9,list(range(9)),16,2)]:
            c=list(map(F,cc));n=len(c);op=serialize(c,[F(0)]*(n-1));cp=pin(op);raw=schedule(cp,idx);p=pin(raw);path.write_bytes(raw)
            res,stats=streamed(c,op,cp,path,p,ac,ic);assert res and F(*res[0])==sum(1/a for a in c) and stats["read_bytes"]==len(raw)
            deny,st=streamed(c,op,cp,path,p,ac,ic-1);assert deny is None and st["read_bytes"]==st["bitset_bytes"]==0
            dup=idx.copy();dup[-1]=dup[0]
            for bad in (schedule(cp,dup),raw[:-1],raw+b"x"):
                path.write_bytes(bad);assert streamed(c,op,cp,path,pin(bad),ac,ic)[0] is None
            path.write_bytes(raw);assert streamed(c,op,cp,path,"0"*64,ac,ic)[0] is None
            rows.append(dict(case=label,n=n,schedule_bytes=len(raw),exact_total=str(F(*res[0])),index_bitset_bytes=stats["bitset_bytes"],largest_parser_read=stats["max_read"],all_read_bytes=stats["read_bytes"],bitset_one_less_denied_preallocation=True,rehashed_duplicate_short_trailing_and_wrong_pin_denied=True))
    return dict(evidence_class="ACTUAL_HOST_STREAMED_INDEX_COVERAGE_QUOTA",rows=rows,complete_schedule_before_result=True,operator_materialization_and_python_overhead_not_bounded=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
