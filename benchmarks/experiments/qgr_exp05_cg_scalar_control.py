#!/usr/bin/env python3
"""Frozen Poisson b=e1 CG iteration diagnostics: scalar vs full vector."""
import json,math,time,statistics
from fractions import Fraction
import qgr_exp05_host_cpu_scalar_baseline as base
def matvec(x):
    n=len(x);return [2*v-(x[i-1] if i else 0)-(x[i+1] if i+1<n else 0) for i,v in enumerate(x)]
def diagnostics(x):
    n=len(x);ref=n/(n+1);a=matvec(x)
    return {"scalar_error":abs(x[0]-ref),"residual_inf":max(abs(v-(i==0)) for i,v in enumerate(a)),
            "forward_inf":max(abs(v-(n-i)/(n+1)) for i,v in enumerate(x))}
def solve(n):
    x=[0.0]*n;r=[1.0]+[0.0]*(n-1);p=r.copy();rr=1.;ref=n/(n+1);early=None
    for k in range(1,n+1):
        ap=matvec(p);alpha=rr/math.fsum(a*b for a,b in zip(p,ap))
        x=[a+alpha*b for a,b in zip(x,p)];r=[a-alpha*b for a,b in zip(r,ap)]
        if early is None and abs(x[0]-ref)<=.001:early={"iteration":k,**diagnostics(x)}
        new=math.fsum(a*a for a in r)
        if new<1e-30:break
        beta=new/rr;p=[a+beta*b for a,b in zip(r,p)];rr=new
    final=diagnostics(x);assert early and max(final.values())<=1e-12,(n,final)
    return {"iterations":k,"early_scalar_threshold":early,"final":final}
def packet():
    rows=[]
    for n in base.SIZES:
        times=[]
        for rep in range(3):
            t=time.perf_counter_ns();out=solve(n);times.append(time.perf_counter_ns()-t)
        data=base.input_data(n);work=base.workspace(n);x=base.solve(data,work);base.validate(n,x,n/(n+1))
        rows.append({"n":n,**out,"three_host_elapsed_ns":times,"median_ns":statistics.median(times)})
    assert any(x["early_scalar_threshold"]["forward_inf"]>.001 for x in rows)
    return {"evidence_class":"ACTUAL_HOST_EXP05_CG_SCALAR_VECTOR_CONTROL","rows":rows,"strict_inverse_gate_relaxed":False,
            "physical_gpu_runs":0,"physical_qpu_runs":0,"complete_EXP01":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
