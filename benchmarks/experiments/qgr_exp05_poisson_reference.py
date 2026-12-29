#!/usr/bin/env python3
"""EXP-05 scalar-only reference: no quantum execution or timing claim."""
import json
import math
from fractions import Fraction
from pathlib import Path

SIZES=(16,32,64,128,256,512,1024)
DIAGNOSTIC_TOL=1e-12

def require(ok, message):
    if not ok:
        raise ValueError(message)

def solve(n, number):
    # Thomas elimination with a separate RHS; exact or IEEE binary64.
    require(type(n) is int and n in SIZES, "outside frozen sweep")
    a=number(2)
    c=[-number(1)/a]
    d=[number(1)/a]
    for i in range(1,n):
        pivot=number(2)+c[-1]
        c.append(-number(1)/pivot if i<n-1 else number(0))
        d.append(d[-1]/pivot)
    x=[number(0)]*n
    x[-1]=d[-1]
    for i in range(n-2,-1,-1):
        x[i]=d[i]-c[i]*x[i+1]
    return x

def residual(x):
    zero=x[0]*0
    return max(abs(2*v-(x[i-1] if i else zero)
                   -(x[i+1] if i+1<len(x) else zero)-(1 if i==0 else 0))
               for i,v in enumerate(x))

def packet():
    rows=[]
    for n in SIZES:
        x=solve(n,Fraction)
        y=solve(n,float)
        reference=Fraction(n,n+1)
        require(x[0]==reference and residual(x)==0,"exact scalar or residual mismatch")
        require(all(v==Fraction(n-i,n+1) for i,v in enumerate(x)),"exact vector diagnostic")
        err=abs(y[0]-float(reference))
        res=residual(y)
        forward=max(abs(v-float(w)) for v,w in zip(y,x))
        require(max(err,res,forward)<=DIAGNOSTIC_TOL,"binary64 diagnostic failed")
        # Stable half-angle forms for the analytic eigenvalue endpoints.
        t=math.pi/(2*(n+1))
        lo=4*math.sin(t)**2
        hi=4*math.cos(t)**2
        rows.append({"N":n,"scalar_exact":str(reference),"exact_residual":str(residual(x)),
                     "binary64_scalar":y[0],"scalar_abs_error":err,"residual_inf":res,
                     "forward_error_inf":forward,"lambda_min_analytic_binary64":lo,
                     "lambda_max_analytic_binary64":hi,"condition_2_analytic_binary64":hi/lo,
                     "state_index_bits":n.bit_length()-1,"logical_qubits_total":None,
                     "physical_qubits":None,"block_encoding_alpha":None,
                     "oracle_construction":None,"state_preparation_cost":None,
                     "qsvt_degree":None,"gate_count":None,"two_qubit_count":None,
                     "depth":None,"ancillas":None,"shots":None,"routing":None,
                     "qec_assumptions":None,"measurement_postprocessing":None,
                     "host_work_quantum":None,"energy":None,"cost":None})
    # No fabricated timing. The diagnostic computes full vector internally;
    # the frozen accepted classical output is only x[0].
    for n in (0,15,24,2048,True):
        try: solve(n,Fraction)
        except ValueError: continue
        raise AssertionError("non-frozen size accepted")
    wrong=[Fraction(0)]*16
    require(residual(wrong)==1,"deliberately wrong solution not detected")
    return {"evidence_class":"SOFTWARE_CONTRACT_AND_MODEL_ONLY_CLASSICAL_REFERENCE",
            "size_controls_passed":len(rows),"negative_controls_rejected":6,
            "binary64_diagnostic_abs_tolerance":DIAGNOSTIC_TOL,
            "accepted_output":"scalar x[0] only","timing":None,
            "timing_reason":"not a tuned physical benchmark; no resident/accepted timing protocol",
            "quantum_resource_null_reason":"no verified block encoding, access model, precision or target",
            "qpu_runs":0,"gpu_runs":0,"rows":rows}

if __name__=="__main__":
    print(json.dumps(packet(),indent=2))
