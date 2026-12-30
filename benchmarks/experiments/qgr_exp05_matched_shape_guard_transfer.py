#!/usr/bin/env python3
"""Matched manufactured sparse/dense exact outputs, route count and cap transfer."""
import json,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_canonical_zero_guard_shortcut import route
from qgr_exp05_guarded_strict_gate_trace import route as baseline
from qgr_exp05_streamed_full_residual import encode,encode_ref,apply,green,digest
def packet():
    n=128
    cases=[("zero",[F(0)]*n),("impulse",[F(1,256) if i==n//2 else F(0) for i in range(n)]),("plateau",[F(1,256)]*n),("alternating",[F((-1)**i,256) for i in range(n)])]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,x in cases:
            b=apply(x);assert green(b)==x
            rb=encode_ref(b);vb=encode(list(map(float,x)));r.write_bytes(rb);v.write_bytes(vb)
            args=(r,digest(rb),v,digest(vb),n)
            old=baseline(*args,128,1000000);new=route(*args,128,1000000)
            assert old[0]==new[0] and new[0][0:2]==((0,1),(0,1)) and new[0][2:]==(True,True)
            cap=route(*args,128,5000)
            assert (cap[0] is not None)==(new[3]<=5000)
            if cap[0] is None:assert cap[4]=="iteration cap"
            rows.append(dict(case=label,rhs_nonzero=sum(v!=0 for v in b),output_nonzero=sum(v!=0 for v in x),reference_bytes=len(rb),vector_bytes=len(vb),baseline_divisions=old[3],shortcut_divisions=new[3],shortcut_hits=new[5],cap5000_admitted=cap[0] is not None,strict_gates_pass_wide=True))
    assert len({r["reference_bytes"] for r in rows})==len({r["vector_bytes"] for r in rows})==1
    assert len({r["shortcut_divisions"] for r in rows})>=2 and any(r["cap5000_admitted"] for r in rows) and not all(r["cap5000_admitted"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_MATCHED_SHAPE_GUARD_TRANSFER",rows=rows,predeclared_division_cap=5000,exact_zero_residual_forward_all_shapes=True,physical_memory_peak=None,qpu_runs=0,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
