#!/usr/bin/env python3
"""Exact manufactured RHS fixed absolute quantization grid, no solver error."""
import json
from fractions import Fraction as F
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
def exact_case(n,shape):
    x=[F((i+1)*(n-i),(n+1)**2) if shape=="smooth" else F((-1)**i*(i+1),n+1) for i in range(n)]
    return x,apply(x)
def quantize(b,p):
    scale=2**p
    return [F(round(v*scale),scale) for v in b]
def packet():
    rows=[]
    for n in (32,128,512,1024):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            x,b=exact_case(n,shape);assert green(b)==x
            controls=[]
            for p in (16,24,32,40,48,56):
                q=quantize(b,p);y=green(q);assert apply(y)==q
                delta=inf(sub(q,b));error=inf(sub(y,x));bound=norm*delta
                assert error<=bound and delta<=F(1,2**(p+1))
                controls.append({"fractional_bits":p,"rhs_error_inf":float(delta),"forward_error_inf":float(error),
                                 "rigorous_bound":float(bound),"strict_1e12":error<=F(1,10**12),
                                 "all_rhs_zero":not any(q),"scalar_error_abs":float(abs(y[0]-x[0]))})
            rows.append({"n":n,"shape":shape,"controls":controls})
    assert any(c["all_rhs_zero"] for row in rows for c in row["controls"])
    return {"evidence_class":"ACTUAL_HOST_EXACT_FIXED_GRID_RHS_QUANTIZATION","rows":rows,
            "strict_inverse_gate_relaxed":False,"frozen_b_e1_changed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
