#!/usr/bin/env python3
"""Matched support counts but distinct magnitudes/locations under exact guard."""
import json,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_canonical_zero_guard_shortcut import route
from qgr_exp05_streamed_full_residual import encode,encode_ref,apply,green,digest
def packet():
    n=128;locations=[4,20,36,52,68,84,100,116];shifted=[6,22,38,54,70,86,102,118]
    cases=[("same-sign",locations,[F(1,256)]*8),("alternate-sign",locations,[F((-1)**i,256) for i in range(8)]),("small-amplitude",locations,[F(1,32768)]*8),("mixed-dyadic",locations,[F(1,2**(8+i)) for i in range(8)]),("shifted",shifted,[F(1,256)]*8)]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,idx,val in cases:
            x=[F(0)]*n
            for i,z in zip(idx,val):x[i]=z
            b=apply(x);assert green(b)==x
            rb=encode_ref(b);vb=encode(list(map(float,x)));r.write_bytes(rb);v.write_bytes(vb)
            args=(r,digest(rb),v,digest(vb),n);wide=route(*args,128,1000000)
            assert wide[0] and wide[0][:2]==((0,1),(0,1)) and wide[0][2:]==(True,True)
            capped=route(*args,128,3000);assert (capped[0] is not None)==(wide[3]<=3000)
            rows.append(dict(case=label,rhs_nonzero=sum(y!=0 for y in b),output_nonzero=sum(y!=0 for y in x),reference_bytes=len(rb),output_bytes=len(vb),guarded_divisions=wide[3],shortcut_hits=wide[5],operation_bound_bits=wide[1],cap3000_admitted=capped[0] is not None,exact_quality_pass=True))
    assert {(r["rhs_nonzero"],r["output_nonzero"],r["reference_bytes"],r["output_bytes"]) for r in rows}=={(24,8,520,1032)}
    hypothesis=len({r["guarded_divisions"] for r in rows})>1
    return dict(evidence_class="ACTUAL_HOST_MATCHED_SUPPORT_COST_TRANSFER",rows=rows,predeclared_division_count_variation_hypothesis=hypothesis,predeclared_cap_divisions=3000,canonical_heldout_touched=False,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
