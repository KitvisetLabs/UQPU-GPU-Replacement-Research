#!/usr/bin/env python3
"""Matched support/bytes, perturb residual within and outside strict forward gate."""
import json,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_canonical_zero_guard_shortcut import route
from qgr_exp05_streamed_full_residual import encode,encode_ref,apply,green,digest,inf,sub,STRICT
def packet():
    n=128;idx=[4,20,36,52,68,84,100,116];x=[F(0)]*n
    for i in idx:x[i]=F(1,256)
    b=apply(x);assert green(b)==x
    rb=encode_ref(b);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v";r.write_bytes(rb)
        for label,delta in [("exact",F(0)),("tiny",F(1,2**44)),("below",F(1,2**42)),("above",F(1,2**39))]:
            z=x.copy();z[idx[0]]+=delta;encoded=encode(list(map(float,z)));v.write_bytes(encoded)
            args=(r,digest(rb),v,digest(encoded),n);wide=route(*args,128,1000000);assert wide[0]
            res=inf(sub(apply(z),b));err=inf(sub(z,x))
            assert (F(*wide[0][0]),F(*wide[0][1]))==(res,err)==(2*delta,delta)
            assert wide[0][2:]==(res<=F(1,1000),err<=STRICT)
            cap=route(*args,128,3000);assert (cap[0] is not None)==(wide[3]<=3000)
            rows.append(dict(case=label,delta=str(delta),rhs_nonzero=sum(y!=0 for y in b),output_nonzero=sum(y!=0 for y in z),reference_bytes=len(rb),output_bytes=len(encoded),guarded_divisions=wide[3],shortcut_hits=wide[5],operation_bound_bits=wide[1],resource_cap3000_admitted=cap[0] is not None,canonical_residual_pass=wide[0][2],strict_forward_pass=wide[0][3]))
    assert {(a["rhs_nonzero"],a["output_nonzero"],a["reference_bytes"],a["output_bytes"]) for a in rows}=={(24,8,520,1032)}
    assert [a["strict_forward_pass"] for a in rows]==[True,True,True,False]
    return dict(evidence_class="ACTUAL_HOST_MATCHED_SUPPORT_RESIDUAL_COST",rows=rows,division_count_variation_observed=len({a["guarded_divisions"] for a in rows})>1,predeclared_cap3000=True,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
