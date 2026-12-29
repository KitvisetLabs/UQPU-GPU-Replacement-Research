#!/usr/bin/env python3
"""Grouped finite serialized scale, exact RHS errors and payload accounting."""
import json,math
from qgr_exp05_rhs_quantization_sweep import exact_case
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
from qgr_exp05_serialized_scale import quantize
from fractions import Fraction as F
def packet():
    rows=[]
    for n in (512,1024):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            x,b=exact_case(n,shape);cells=[]
            for group in (16,64,n):
                for bits in (8,32,56):
                    for sb in (32,64):
                        chunks=[quantize(b[i:i+group],bits,sb)[0] for i in range(0,n,group)]
                        row={"group":group,"code_bits":bits,"scale_bits":sb,"scale_count":math.ceil(n/group),
                             "payload_bits_excluding_metadata":n*bits+math.ceil(n/group)*sb}
                        if any(q is None for q in chunks):row.update({"status":"scale-underflow","strict_joint_1e12":False})
                        else:
                            q=[v for g in chunks for v in g];y=green(q);assert apply(y)==q
                            r=inf(sub(q,b));e=inf(sub(y,x));assert e<=norm*r
                            row.update({"status":"exact-solve","residual_inf":float(r),"forward_inf":float(e),"strict_joint_1e12":max(r,e)<=F(1,10**12)})
                        cells.append(row)
            rows.append({"n":n,"shape":shape,"cells":cells})
    return {"evidence_class":"ACTUAL_HOST_GROUPED_SERIALIZED_SCALE_PAYLOAD","rows":rows,"strict_inverse_gate_relaxed":False,
            "frozen_b_e1_changed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
