#!/usr/bin/env python3
"""Exact weighted tridiagonal maximum principle and SPD counterexample."""
import json
from fractions import Fraction as F
def apply(diag,off,x):
    n=len(x);return [diag[i]*x[i]+(off[i-1]*x[i-1] if i else 0)+(off[i]*x[i+1] if i<n-1 else 0) for i in range(n)]
def solve(diag,off,b):
    d=list(map(F,diag));r=list(map(F,b));off=list(map(F,off));piv=[]
    for i in range(len(d)-1):
        assert d[i]!=0;piv.append(d[i]);w=off[i]/d[i];d[i+1]-=w*off[i];r[i+1]-=w*r[i]
    assert d[-1]!=0;piv.append(d[-1])
    x=[F(0)]*len(d);x[-1]=r[-1]/d[-1]
    for i in range(len(d)-2,-1,-1):x[i]=(r[i]-off[i]*x[i+1])/d[i]
    return x,piv
def weighted(c,reaction,b):
    n=len(c)-1;diag=[F(c[i])+c[i+1]+reaction[i] for i in range(n)];off=[-F(v) for v in c[1:-1]]
    return diag,off,b
def packet():
    cases=[("uniform",*weighted([1]*7,[0]*6,[0,1,0,0,-1,0])),("weighted",*weighted([1,2,5,3,7,2,1],[0]*6,[0,1,0,0,-1,0])),("nonnegative-reaction",*weighted([1,2,5,3,7,2,1],[0,1,0,2,0,1],[0,1,0,0,-1,0])),("weighted-edge",*weighted([1,2,5,3,7,2,1],[0]*6,[1,0,0,0,0,-1])),("spd-negative-reaction",[F(3),F(1),F(3)],[F(-1),F(-1)],[F(1),F(0),F(1)])]
    rows=[]
    for label,diag,off,b in cases:
        x,piv=solve(diag,off,b);assert apply(diag,off,x)==b
        maximum=max(map(abs,x));nodes=max([abs(x[i]) for i,v in enumerate(b) if v]+[F(0)])
        weak_diag=all(diag[i]>=(-off[i-1] if i else 0)+(-off[i] if i<len(off) else 0) for i in range(len(x)))
        assert all(z>0 for z in piv)
        rows.append(dict(case=label,positive_ldl_pivots=list(map(str,piv)),weak_diagonal_dominance=weak_diag,full_max=str(maximum),nonzero_rhs_node_max=str(nodes),node_extrema_valid=maximum==nodes,exact_solution=list(map(str,x))))
    assert [r["node_extrema_valid"] for r in rows]==[True,True,True,True,False]
    assert rows[-1]["full_max"]=="2" and rows[-1]["nonzero_rhs_node_max"]=="1"
    return dict(evidence_class="ACTUAL_HOST_WEIGHTED_MAXIMUM_PRINCIPLE_BOUNDARY",rows=rows,spd_alone_insufficient=True,nonuniform_route_not_integrated=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
