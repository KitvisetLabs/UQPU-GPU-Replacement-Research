#!/usr/bin/env python3
"""Strict index-permutation schedule binding, spatial operator unchanged."""
import json,struct,hashlib
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_resistance_coordinate_certificate import serialize,pin,certify
H=struct.Struct("<4sI32s")
def schedule(cp,indices):return H.pack(b"OSP1",len(indices),bytes.fromhex(cp))+struct.pack("<"+"H"*len(indices),*indices)
def admit(c,op,cp,wire,expected,cap):
    n=len(c)
    if pin(op)!=cp or op!=serialize(c,[F(0)]*(n-1)) or pin(wire)!=expected or len(wire)!=H.size+2*n:return None
    magic,size,bind=H.unpack_from(wire)
    if (magic,size,bind)!=(b"OSP1",n,bytes.fromhex(cp)):return None
    idx=struct.unpack_from("<"+"H"*n,wire,H.size)
    if set(idx)!=set(range(n)):return None
    return incremental([c[i] for i in idx],cap)
def packet():
    cases=[("two-five",[2,2,5,5,5,5,5],[2,3,4,5,6,0,1]),("three-four",[3,3,4,3,4,4,4],[0,1,3,2,4,5,6]),("two-three-four",[2,2,3,3,3,4,4],[0,2,3,4,5,6,1])]
    rows=[]
    for label,cc,idx in cases:
        c=list(map(F,cc));n=len(c);raw=serialize(c,[F(0)]*(n-1));cp=pin(raw);w=schedule(cp,idx);wp=pin(w)
        res=admit(c,raw,cp,w,wp,3);assert res and res[0] and F(*res[0])==sum(1/x for x in c)
        dup=idx.copy();dup[-1]=dup[0];out=idx.copy();out[-1]=n
        for bad in (schedule(cp,dup),schedule(cp,out),schedule(cp,idx[:-1]),w+b"x",schedule("0"*64,idx)):
            assert admit(c,raw,cp,bad,pin(bad),3) is None
        assert admit(c,raw,cp,w,"0"*64,3) is None
        original=certify(raw,cp,[F(1)]+[F(0)]*(n-2));assert original
        reordered=[c[i] for i in idx];other=serialize(reordered,[F(0)]*(n-1))
        assert admit(reordered,other,pin(other),w,wp,3) is None
        rows.append(dict(case=label,operator_pin=cp,schedule_pin=wp,schedule_bytes=len(w),indices=idx,exact_total=str(F(*res[0])),guarded_divisions=res[2],original_operator_forward=str(original[1]),duplicate_missing_range_trailing_wrong_operator_denied=True))
    return dict(evidence_class="ACTUAL_HOST_INDEX_PERMUTATION_SCHEDULE_SCOPE",rows=rows,full_unique_index_coverage_required=True,original_spatial_operator_retained=True,fixture_schedule_pins_not_external_authority=True,index_workspace_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
