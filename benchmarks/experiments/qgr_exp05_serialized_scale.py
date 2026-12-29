#!/usr/bin/env python3
"""Exact manufactured quantizer using finite IEEE scale serialization."""
import json,struct
from fractions import Fraction as F
from qgr_exp05_rhs_quantization_sweep import exact_case
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
FORMATS={16:"e",32:"f",64:"d"}
def stored_scale(ideal,scale_bits):
    # Binary64 conversion then struct encodes target width; this is the actual tested pipeline.
    return F.from_float(struct.unpack("<"+FORMATS[scale_bits],struct.pack("<"+FORMATS[scale_bits],float(ideal)))[0])
def quantize(b,bits,scale_bits):
    qmax=2**(bits-1)-1;ideal=inf(b)/qmax;s=stored_scale(ideal,scale_bits)
    if s==0:return None,s,ideal
    codes=[max(-qmax,min(qmax,round(v/s))) for v in b]
    return [s*q for q in codes],s,ideal
def packet():
    rows=[]
    for n in (32,128,512,1024):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            x,b=exact_case(n,shape);cells=[]
            for bits in (8,16,32,56):
                for sb in (16,32,64):
                    q,s,ideal=quantize(b,bits,sb)
                    row={"signed_integer_bits":bits,"scale_bits":sb,"payload_bits_excluding_metadata":n*bits+sb,
                         "stored_scale":str(s),"ideal_scale":str(ideal)}
                    if q is None:row.update({"status":"scale-underflow","strict_joint_1e12":False})
                    else:
                        y=green(q);assert apply(y)==q
                        r=inf(sub(q,b));e=inf(sub(y,x));assert e<=norm*r
                        row.update({"status":"exact-solve-quantized-input","residual_inf":float(r),"forward_inf":float(e),
                                    "strict_joint_1e12":max(r,e)<=F(1,10**12),"bound":float(norm*r)})
                    cells.append(row)
            rows.append({"n":n,"shape":shape,"cells":cells})
    assert any(x["status"]=="scale-underflow" for r in rows for x in r["cells"])
    return {"evidence_class":"ACTUAL_HOST_EXACT_SERIALIZED_SCALE_CONTROL","rows":rows,"strict_inverse_gate_relaxed":False,
            "frozen_b_e1_changed":False,"scale_conversion_via_binary64":True,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
