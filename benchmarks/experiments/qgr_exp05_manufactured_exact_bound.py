#!/usr/bin/env python3
"""Independent exact rational Green-function solve and binary64 error separation."""
import json
from fractions import Fraction as F
import qgr_exp05_manufactured_rhs as m
import qgr_exp05_host_cpu_scalar_baseline as base
def apply(x):
    return [2*v-(x[i-1] if i else 0)-(x[i+1] if i+1<len(x) else 0) for i,v in enumerate(x)]
def inf(x):return max(map(abs,x))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def green(b):
    n=len(b);left=[];s=F(0)
    for i,v in enumerate(b):s+=(i+1)*v;left.append(s)
    right=[F(0)]*n;s=F(0)
    for i in range(n-1,-1,-1):right[i]=s;s+=(n-i)*b[i]
    return [(F(n-i,n+1)*left[i]+F(i+1,n+1)*right[i]) for i in range(n)]
def packet():
    rows=[]
    for n in (32,128,512):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            exact=[F((i+1)*(n-i),(n+1)**2) if shape=="smooth" else F((-1)**i*(i+1),n+1) for i in range(n)]
            b=apply(exact);bf=list(map(float,b));br=list(map(F.from_float,bf));xr=green(br)
            assert green(b)==exact and apply(xr)==br
            d=base.input_data(n);x=base.solve((*d[:3],bf),base.workspace(n));y,k=m.solve_cg(bf)
            out=[]
            for label,values in (("thomas",x),("cg",y)):
                v=list(map(F.from_float,values));r=inf(sub(apply(v),br));solver=inf(sub(v,xr));total=inf(sub(v,exact));inp=inf(sub(xr,exact))
                assert solver<=norm*r and total<=solver+inp
                out.append({"solver":label,"input_rounding_inf":float(inp),"solver_error_vs_rounded_rhs_inf":float(solver),
                            "total_forward_inf":float(total),"exact_residual_vs_rounded_rhs_inf":float(r),"rigorous_forward_bound_vs_rounded_rhs":float(norm*r),
                            "strict_true_forward_1e12":total<=F(1,10**12),"strict_rounded_forward_1e12":solver<=F(1,10**12)})
            rows.append({"n":n,"shape":shape,"inverse_inf_norm_exact":str(norm),"cg_iterations":k,"solvers":out})
    return {"evidence_class":"ACTUAL_HOST_EXACT_RATIONAL_MANUFACTURED_ERROR_BOUND","rows":rows,
            "strict_inverse_gate_relaxed":False,"frozen_b_e1_changed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
