#!/usr/bin/env python3
"""Exact symmetric per-vector scaling; RHS magnitude vs shape matters."""
import json
from fractions import Fraction as F
from qgr_exp05_rhs_quantization_sweep import exact_case
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
def quantize(b,bits):
    maximum=inf(b);qmax=2**(bits-1)-1
    if maximum==0:return [F(0)]*len(b),F(0)
    step=maximum/qmax
    return [step*round(v/step) for v in b],step
def packet():
    rows=[]
    for n in (32,128,512,1024):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            x,b=exact_case(n,shape);controls=[]
            for bits in (8,16,24,32,40,48,56):
                q,step=quantize(b,bits);y=green(q);assert apply(y)==q
                delta=inf(sub(q,b));err=inf(sub(y,x));assert delta<=step/2 and err<=norm*delta
                if shape=="smooth":assert delta==0 and err==0
                controls.append({"signed_integer_bits":bits,"scale_exact":str(step),"rhs_error_inf":float(delta),
                    "forward_error_inf":float(err),"rigorous_bound":float(norm*delta),"strict_1e12":err<=F(1,10**12),
                    "scalar_error_abs":float(abs(y[0]-x[0]))})
            rows.append({"n":n,"shape":shape,"controls":controls})
    assert quantize([F(0)]*3,8)==([F(0)]*3,F(0))
    return {"evidence_class":"ACTUAL_HOST_EXACT_SCALED_RHS_QUANTIZATION","rows":rows,"scale_storage_precision_not_counted":True,
            "strict_inverse_gate_relaxed":False,"frozen_b_e1_changed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
