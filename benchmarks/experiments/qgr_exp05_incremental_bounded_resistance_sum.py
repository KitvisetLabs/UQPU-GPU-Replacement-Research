#!/usr/bin/env python3
"""Bounded incremental positive rational addition without overflowing numerator sum."""
import json,math
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_refined_bounded_resistance_precheck import tight
def incremental(c,cap):
    g=Guard(cap,1000000);lim=(1<<cap)-1;A=0;B=1
    def q(a,b):
        p,r=g.div(a,b);assert r==0;return p
    def mul(a,b):
        g.check(a,b)
        if b and a>g.div(lim,b)[0]:raise ValueError("preproduct")
        return a*b
    def add(a,b):
        if a>lim-b:raise ValueError("normalized presummation")
        return a+b
    try:
        for x in c:
            p=x.denominator;d=x.numerator
            if d<=0:raise ValueError("nonpositive")
            g.check(p,d);k=g.gcd(B,d);s=q(d,k);t=q(B,k)
            X=mul(A,s);Y=mul(p,t);D=mul(B,s)
            # gcd(X+Y,D) via modular residue and bounded addition.
            _,u=g.div(X,D);_,v=g.div(Y,D)
            mod=u-(D-v) if u>=D-v else u+v
            reduce=g.gcd(mod,D)
            xa,ra=g.div(X,reduce);ya,rb=g.div(Y,reduce)
            carry=1 if ra>=reduce-rb else 0
            assert (ra==reduce-rb if carry else ra==rb==0)
            A=add(add(xa,ya),carry);B=q(D,reduce);g.check(A,B)
    except ValueError as e:return None,str(e),g.used
    return (A,B),None,g.used
def packet():
    cases=[("prior-T1",[F(3)]*3,2),("recovered-T2",[F(2)]*4,2),("true-oversize",[F(3)]*4,2),("prefix-adverse",[F(5),F(7)]+[F(5)]*4+[F(7)]*6,3),("common",[F(997)]*65,128)]
    rows=[]
    for label,c,cap in cases:
        exact=sum(1/x for x in c);old=tight(c,cap);new=incremental(c,cap)
        if new[0]:assert F(*new[0])==exact
        bits=max(width(exact.numerator),width(exact.denominator))
        rows.append(dict(case=label,cap=cap,prior_admitted=old[0] is not None,incremental_admitted=new[0] is not None,denial=new[1],guarded_divisions=new[2],exact_total=str(exact),normalized_bits=bits,remaining_false_rejection=new[0] is None and bits<=cap))
    assert [r["incremental_admitted"] for r in rows]==[True,True,False,False,True]
    assert not rows[1]["prior_admitted"] and rows[3]["remaining_false_rejection"]
    return dict(evidence_class="ACTUAL_HOST_INCREMENTAL_BOUNDED_RESISTANCE_SUM",rows=rows,modular_gcd_without_oversize_sum=True,thresholds_unchanged=True,internal_workspace_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
