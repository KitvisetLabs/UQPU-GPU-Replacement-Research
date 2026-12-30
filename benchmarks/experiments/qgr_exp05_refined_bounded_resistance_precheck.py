#!/usr/bin/env python3
"""Exact bounded preproduct and positive sum avoids one conservative rejection."""
import json,math
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_resistance_total_preflight_bound import preflight
def tight(c,cap):
    g=Guard(cap,1000000);limit=(1<<cap)-1;D=1;S=0;products=0
    def exact_div(a,b):
        q,r=g.div(a,b);assert r==0;return q
    def mul(a,b):
        nonlocal products
        g.check(a,b)
        if b and a>g.div(limit,b)[0]:raise ValueError("exact preproduct")
        products+=1;return a*b
    try:
        if any(x<=0 for x in c):raise ValueError("nonpositive")
        for x in c:
            p=x.numerator;q=x.denominator;g.check(p,q)
            D=mul(exact_div(D,g.gcd(D,p)),p)
        for x in c:
            term=mul(exact_div(D,x.numerator),x.denominator)
            if S>limit-term:raise ValueError("exact presummation")
            S+=term;g.check(S)
        z=g.gcd(S,D);out=(exact_div(S,z),exact_div(D,z))
    except ValueError as e:return None,str(e),g.used,products
    return out,None,g.used,products
def packet():
    primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:65]
    cases=[("common",[F(997)]*65,128),("distinct",list(map(F,primes)),128),("small-recovered",[F(3)]*3,2),("unreduced-still-denied",[F(2)]*4,2),("small-oversize",[F(3)]*4,2)]
    rows=[]
    for label,c,cap in cases:
        exact=sum(1/x for x in c);old=preflight(c,cap);new=tight(c,cap)
        if new[0]:assert F(*new[0])==exact and max(width(new[0][0]),width(new[0][1]))<=cap
        rows.append(dict(case=label,cap=cap,prior_admitted=old[0] is not None,refined_admitted=new[0] is not None,refined_denial=new[1],guarded_divisions=new[2],admitted_products=new[3],exact_total=str(exact),normalized_bits=max(width(exact.numerator),width(exact.denominator)),false_rejection_remaining=new[0] is None and max(width(exact.numerator),width(exact.denominator))<=cap))
    assert [r["refined_admitted"] for r in rows]==[True,False,True,False,False]
    assert not rows[2]["prior_admitted"] and rows[3]["false_rejection_remaining"]
    return dict(evidence_class="ACTUAL_HOST_REFINED_BOUNDED_RESISTANCE_PRECHECK",rows=rows,exact_product_limit_division_before_multiply=True,unreduced_positive_sum_limit=True,internal_workspace_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
