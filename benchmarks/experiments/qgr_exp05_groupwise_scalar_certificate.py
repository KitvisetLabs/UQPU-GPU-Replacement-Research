#!/usr/bin/env python3
"""Independent exact per-group certificate for selected scalar outputs."""
import json,struct
from fractions import Fraction as F
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
def coefficient(n,i,j):
    return F((min(i,j)+1)*(n-max(i,j)),n+1)
def packet():
    rows=[];strict=F(1,10**12)
    for shape in PINS:
        b,_,indices,_=inputs(shape);n=len(b);reference=green(b);assert apply(reference)==b
        for bits in (8,32,56):
            wire=codec(b,64,bits,64);q=decode(wire,n,64,bits,64)
            encoded=green(q);assert apply(encoded)==q
            e=sub(q,b);groups=[inf(e[j:j+64]) for j in range(0,n,64)]
            global_bound=[];group_bound=[];actual=[]
            for i in indices:
                coeff=[coefficient(n,i,j) for j in range(n)]
                signed=sum(c*v for c,v in zip(coeff,e));assert signed==encoded[i]-reference[i]
                rounding=abs(F.from_float(float(encoded[i]))-encoded[i])
                total=abs(F.from_float(float(encoded[i]))-reference[i])
                gb=sum(coeff)*max(groups)+rounding
                lb=sum(g*sum(coeff[j:j+64]) for j,g in zip(range(0,n,64),groups))+rounding
                assert total<=abs(signed)+rounding<=lb<=gb
                global_bound.append(gb);group_bound.append(lb);actual.append(total)
            rows.append(dict(shape=shape,bits=bits,wire_bytes=len(wire),coordinates=len(indices),group_max_error_bounds=sum(g>0 for g in groups),actual_max=float(max(actual)),global_bound_max=float(max(global_bound)),group_bound_max=float(max(group_bound)),actual_pass=sum(x<=strict for x in actual),global_certified=sum(x<=strict for x in global_bound),group_certified=sum(x<=strict for x in group_bound)))
    assert any(r["group_bound_max"]<r["global_bound_max"] for r in rows)
    assert any(r["actual_pass"]<r["coordinates"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_GROUPWISE_SCALAR_CERTIFICATE",rows=rows,strict_selected_gate="1e-12",strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
