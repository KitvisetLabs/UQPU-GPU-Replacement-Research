#!/usr/bin/env python3
"""Input precision vs solve precision: exact manufactured RHS, no gate relaxation."""
import json,time
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
def solve(b):
    n=len(b);u=[D(0)]*n;v=[D(0)]*n;x=[D(0)]*n
    u[0]=D(-1)/D(2);v[0]=b[0]/D(2)
    for i in range(1,n):
        pivot=D(2)+u[i-1];u[i]=D(-1)/pivot if i<n-1 else D(0);v[i]=(b[i]+v[i-1])/pivot
    x[-1]=v[-1]
    for i in range(n-2,-1,-1):x[i]=v[i]-u[i]*x[i+1]
    return x
def packet():
    rows=[]
    for n in (512,1024):
        x=[F((-1)**i*(i+1),n+1) for i in range(n)];b=apply(x);br=[F.from_float(float(v)) for v in b]
        xr=green(br);assert apply(xr)==br
        for prec in (16,20,28,50):
            for mode in ("exact-rational-rhs-rounded-at-context","binary64-rhs-preserved"):
                with localcontext() as ctx:
                    ctx.prec=prec
                    d=[D(v.numerator)/D(v.denominator) for v in (b if mode.startswith("exact") else br)]
                    t=time.perf_counter_ns();result=solve(d);elapsed=time.perf_counter_ns()-t
                got=list(map(F,result));input_actual=list(map(F,d));reference=green(input_actual)
                assert apply(reference)==input_actual
                true=inf(sub(got,x));inp=inf(sub(reference,x));solver=inf(sub(got,reference))
                rows.append({"n":n,"precision_digits":prec,"input_mode":mode,"input_rounding_inf":float(inp),
                             "solver_error_inf":float(solver),"true_forward_inf":float(true),"strict_1e12_accepted":true<=F(1,10**12),"elapsed_ns":elapsed})
    a=[r for r in rows if r["n"]==512 and r["precision_digits"]==50]
    assert next(r for r in a if r["input_mode"].startswith("exact"))["strict_1e12_accepted"]
    assert not next(r for r in a if r["input_mode"].startswith("binary"))["strict_1e12_accepted"]
    return {"evidence_class":"ACTUAL_HOST_MANUFACTURED_INPUT_PRECISION_LADDER","rows":rows,
            "frozen_b_e1_changed":False,"strict_inverse_gate_relaxed":False,"gpu_runs":0,"qpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
