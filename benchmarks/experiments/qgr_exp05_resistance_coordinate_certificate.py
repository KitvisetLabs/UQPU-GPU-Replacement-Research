#!/usr/bin/env python3
"""Exact positive conductance resistance-coordinate Green certificate, scoped."""
import json,hashlib
from fractions import Fraction as F
from qgr_exp05_weighted_maximum_principle_boundary import weighted,apply,solve
def serialize(c,reaction):return json.dumps({"c":list(map(str,c)),"reaction":list(map(str,reaction))},sort_keys=True,separators=(",",":")).encode()
def pin(raw):return hashlib.sha256(raw).hexdigest()
def certify(raw,expected,r):
    if pin(raw)!=expected:return None
    try:
        d=json.loads(raw);c=list(map(F,d["c"]));reaction=list(map(F,d["reaction"]))
        if serialize(c,reaction)!=raw or len(c)!=len(r)+1 or len(reaction)!=len(r) or any(x<=0 for x in c) or any(reaction):return None
    except (ValueError,KeyError,TypeError,ZeroDivisionError):return None
    T=sum(1/x for x in c);t=F(0);right=F(0);res=F(0)
    for a,v in zip(c,r):
        t+=1/a;right+=(T-t)*v;res=max(res,abs(v))
    t=F(0);left=F(0);maximum=F(0);nodes=0
    for a,v in zip(c,r):
        t+=1/a
        if not v:continue
        left+=t*v;right-=(T-t)*v;nodes+=1
        maximum=max(maximum,abs(((T-t)*left+t*right)/T))
    assert right==0
    return res,maximum,nodes
def packet():
    rows=[]
    cases=[("uniform",[1]*7,[0,1,0,0,-1,0]),("weighted",[1,2,5,3,7,2,1],[0,1,0,0,-1,0]),("weighted-edge",[1,2,5,3,7,2,1],[1,0,0,0,0,-1]),("contrast",[1,1000,1,1000,1,1000,1],[0,0,1,0,0,0]),("zero",[1,2,5,3,7,2,1],[0]*6)]
    for label,cc,rr in cases:
        c=list(map(F,cc));r=list(map(F,rr));reaction=[F(0)]*len(r);raw=serialize(c,reaction);expected=pin(raw)
        diag,off,b=weighted(c,reaction,r);x,piv=solve(diag,off,b);assert apply(diag,off,x)==r
        got=certify(raw,expected,r);assert got and got[:2]==(max(map(abs,r)),max(map(abs,x)))
        tampered=serialize(c[:-1]+[c[-1]+1],reaction);assert certify(tampered,expected,r) is None
        nz=serialize(c,[F(1)]+reaction[1:]);assert certify(nz,pin(nz),r) is None
        neg=serialize([-c[0]]+c[1:],reaction);assert certify(neg,pin(neg),r) is None
        rows.append(dict(case=label,operator_sha256=expected,exact_residual_inf=str(got[0]),exact_forward_inf=str(got[1]),nodes=got[2],independent_full_solve_agrees=True,wrong_operator_pin_and_nonzero_reaction_negative_edge_denied=True))
    return dict(evidence_class="ACTUAL_HOST_RESISTANCE_COORDINATE_CERTIFICATE",rows=rows,positive_conductance_zero_reaction_only=True,full_guarded_stream_not_integrated=True,fixture_operator_pin_not_external_authority=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
