#!/usr/bin/env python3
"""Matched max errors with different residual support and signed pattern."""
import json,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_canonical_zero_guard_shortcut import route
from qgr_exp05_streamed_full_residual import encode,encode_ref,apply,green,digest,inf,sub,STRICT
def packet():
    n=128;idx=[4,20,36,52,68,84,100,116];x=[F(0)]*n
    for i in idx:x[i]=F(1,256)
    b=apply(x);assert green(b)==x;rb=encode_ref(b);d=F(1,2**42)
    cases=[("first",[(idx[0],d)]),("last",[(idx[-1],d)]),("two-same",[(idx[0],d),(idx[-1],d)]),("two-opposite",[(idx[0],d),(idx[-1],-d)]),("all-alternating",[(i,d*(-1)**j) for j,i in enumerate(idx)])]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v";r.write_bytes(rb)
        for label,changes in cases:
            z=x.copy()
            for i,e in changes:z[i]+=e
            vb=encode(list(map(float,z)));v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),n)
            residual=sub(apply(z),b);forward=sub(z,x);assert inf(residual)==2*d and inf(forward)==d
            wide=route(*args,128,1000000);assert wide[0] and (F(*wide[0][0]),F(*wide[0][1]))==(2*d,d) and wide[0][2:]==(True,True)
            cap=route(*args,128,3000);assert (cap[0] is not None)==(wide[3]<=3000)
            rows.append(dict(case=label,rhs_nonzero=sum(y!=0 for y in b),output_nonzero=sum(y!=0 for y in z),residual_nonzero=sum(y!=0 for y in residual),forward_nonzero=sum(y!=0 for y in forward),reference_bytes=len(rb),output_bytes=len(vb),exact_residual_inf=str(2*d),exact_forward_inf=str(d),guarded_divisions=wide[3],operation_bound_bits=wide[1],cap3000_admitted=cap[0] is not None,quality_pass=True))
    assert {(a["rhs_nonzero"],a["output_nonzero"],a["reference_bytes"],a["output_bytes"]) for a in rows}=={(24,8,520,1032)}
    return dict(evidence_class="ACTUAL_HOST_MATCHED_MAX_ERROR_SUPPORT_COST",rows=rows,division_count_variation_observed=len({a["guarded_divisions"] for a in rows})>1,predeclared_cap3000=True,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
