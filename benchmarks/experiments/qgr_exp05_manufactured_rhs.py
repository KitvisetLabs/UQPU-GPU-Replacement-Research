#!/usr/bin/env python3
"""Separate manufactured RHS: same tridiagonal matrix, nontrivial vectors."""
import json,math,time,statistics
from fractions import Fraction as F
import qgr_exp05_host_cpu_scalar_baseline as base
import qgr_exp05_cg_scalar_control as cg
def exact_case(n,shape):
    x=[F((i+1)*(n-i),(n+1)**2) if shape=="smooth" else F((-1)**i*(i+1),n+1) for i in range(n)]
    b=[2*a-(x[i-1] if i else 0)-(x[i+1] if i+1<n else 0) for i,a in enumerate(x)]
    return list(map(float,x)),list(map(float,b))
def diagnostics(x,b,ref):
    r=max(abs(a-v) for a,v in zip(cg.matvec(x),b));f=max(abs(a-v) for a,v in zip(x,ref))
    return {"residual_inf":r,"forward_inf":f,"strict_1e12_accepted":max(r,f)<=1e-12}
def solve_cg(b):
    n=len(b);x=[0.]*n;r=b.copy();p=r.copy();rr=math.fsum(v*v for v in r)
    for k in range(1,2*n+1):
        ap=cg.matvec(p);alpha=rr/math.fsum(a*v for a,v in zip(p,ap))
        x=[a+alpha*v for a,v in zip(x,p)];r=[a-alpha*v for a,v in zip(r,ap)]
        if max(map(abs,r))<=1e-12:break
        new=math.fsum(v*v for v in r);beta=new/rr;p=[a+beta*v for a,v in zip(r,p)];rr=new
    return x,k
def packet():
    rows=[]
    for n in (32,128,512):
        for shape in ("smooth","alternating"):
            ref,b=exact_case(n,shape);parts=base.input_data(n);data=(*parts[:3],b);tr=[];ct=[]
            for rep in range(3):
                t=time.perf_counter_ns();x=base.solve(data,base.workspace(n));tr.append(time.perf_counter_ns()-t)
                t=time.perf_counter_ns();y,k=solve_cg(b);ct.append(time.perf_counter_ns()-t)
            td=diagnostics(x,b,ref);cd=diagnostics(y,b,ref)
            assert all(math.isfinite(v) for v in (td["residual_inf"],td["forward_inf"],cd["residual_inf"],cd["forward_inf"]))
            rows.append({"n":n,"shape":shape,"thomas":td,"cg":cd,"cg_iterations":k,"thomas_elapsed_ns":tr,"cg_elapsed_ns":ct,
                         "thomas_median_ns":statistics.median(tr),"cg_median_ns":statistics.median(ct)})
    return {"evidence_class":"ACTUAL_HOST_EXP05_SEPARATE_MANUFACTURED_RHS","rows":rows,
            "frozen_b_e1_changed":False,"strict_inverse_gate_relaxed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
