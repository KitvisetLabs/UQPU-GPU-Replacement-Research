#!/usr/bin/env python3
"""Exact rational CG truncated Krylov solution and scalar acceptance gap."""
import json
from fractions import Fraction as F
from pathlib import Path
def state(n,k):
    return [F(k-i,k+1) if i<k else F(0) for i in range(n)]
def check(n,k):
    x=state(n,k);v=[F(n-i,n+1) for i in range(n)]
    residual=[2*a-(x[i-1] if i else 0)-(x[i+1] if i+1<n else 0)-(i==0) for i,a in enumerate(x)]
    scalar=abs(x[0]-v[0]);r=max(map(abs,residual));forward=max(abs(a-b) for a,b in zip(x,v))
    assert scalar==F(1,k+1)-F(1,n+1)
    assert r==(F(1,k+1) if k<n else 0)
    assert forward==(F(n-k,n+1) if k<n else 0)
    return scalar,r,forward
def first(n,tol,mode):
    for k in range(1,n+1):
        scalar=F(1,k+1)-F(1,n+1);r=F(1,k+1) if k<n else F(0);forward=F(n-k,n+1) if k<n else F(0)
        if (scalar if mode=="scalar" else max(scalar,r,forward))<=tol:return k
    raise AssertionError
def packet():
    root=Path(__file__).resolve().parents[1]
    prior=json.loads((root/"results/qgr-exp05-cg-scalar-control-2026-12-29.json").read_text())
    rows=[]
    for r in prior["rows"]:
        n=r["n"];k=first(n,F(1,1000),"scalar");assert k==r["early_scalar_threshold"]["iteration"]
        values=check(n,k)
        for key,value in zip(("scalar_error","residual_inf","forward_inf"),values):assert abs(float(value)-r["early_scalar_threshold"][key])<1e-12
        controls=[]
        for t in (F(1,100),F(1,1000),F(1,10000)):
            a=first(n,t,"scalar");b=first(n,t,"joint")
            av=check(n,a);bv=check(n,b);assert av[0]<=t and max(bv)<=t
            controls.append({"threshold":str(t),"scalar_first":a,"joint_first":b,"scalar_first_forward":str(av[2]),"scalar_first_residual":str(av[1])})
        # Adverse: correct first coordinate, zero other entries is not solution.
        wrong=[F(n,n+1)]+[F(0)]*(n-1);assert wrong[0]==F(n,n+1)
        assert max(abs(2*a-(wrong[i-1] if i else 0)-(wrong[i+1] if i+1<n else 0)-(i==0)) for i,a in enumerate(wrong))>F(1,1000)
        rows.append({"n":n,"actual_cg_early_match":True,"controls":controls,"forged_scalar_vector_rejected":True})
    return {"evidence_class":"ACTUAL_HOST_EXACT_RATIONAL_CG_TRUNCATION_CONTROL","rows":rows,"strict_inverse_gate_relaxed":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
