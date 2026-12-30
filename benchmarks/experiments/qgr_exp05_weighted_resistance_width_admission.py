#!/usr/bin/env python3
"""Guarded exact resistance-coordinate arithmetic on supplied residual fixtures."""
import json,math
from fractions import Fraction as F
from collections import namedtuple
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_weighted_maximum_principle_boundary import weighted,solve,apply
Rat=namedtuple("Rat","numerator denominator")
def route(c,r,cap,steps):
    g=Guard(cap,steps);peak=0;stage="T";zero=Rat(0,1)
    def pre(k):
        nonlocal peak
        peak=max(peak,k)
        if k>cap:raise ValueError("preop width")
    def q(a,b):
        x,y=g.div(a,b);assert y==0;return x
    def red(a,b):
        k=g.gcd(a,b);return Rat(q(a,k),q(b,k))
    def m(a,b):pre(width(a)+width(b));return a*b
    def add(a,b):
        k=g.gcd(a.denominator,b.denominator);s=q(b.denominator,k);t=q(a.denominator,k)
        x=m(a.numerator,s);y=m(b.numerator,t);pre(max(width(x),width(y))+1)
        return red(x+y,m(a.denominator,s))
    def mul(a,b):
        k=g.gcd(a.numerator,b.denominator);j=g.gcd(b.numerator,a.denominator)
        return red(m(q(a.numerator,k),q(b.numerator,j)),m(q(a.denominator,j),q(b.denominator,k)))
    def neg(a):return Rat(-a.numerator,a.denominator)
    def inv(a):
        if a.numerator<=0:raise ValueError("nonpositive")
        return Rat(a.denominator,a.numerator)
    def scalar(a):
        p=Rat(a.numerator,a.denominator);g.check(*p);return p
    def maximum(a,b):
        a=Rat(abs(a.numerator),a.denominator)
        return a if g.compare(a,b)>0 else b
    try:
        T=zero
        for a in c:T=add(T,inv(scalar(a)))
        stage="moments";t=zero;right=zero;left=zero;peak_r=zero;peak_e=zero
        for a,v in zip(c,r):
            t=add(t,inv(scalar(a)));v=scalar(v);right=add(right,mul(add(T,neg(t)),v));peak_r=maximum(v,peak_r)
        t=zero
        for a,v in zip(c,r):
            t=add(t,inv(scalar(a)));v=scalar(v)
            if v==zero:continue
            left=add(left,mul(t,v));right=add(right,neg(mul(add(T,neg(t)),v)))
            e=mul(add(mul(add(T,neg(t)),left),mul(t,right)),inv(T));peak_e=maximum(e,peak_e)
        assert right==zero
    except ValueError as e:return None,peak,g.peak,g.used,stage,str(e)
    return (F(*peak_r),F(*peak_e)),peak,g.peak,g.used,None,None
def packet():
    n=64;primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:n+1];assert len(primes)==n+1
    cases=[("common-zero",[F(997)]*(n+1),[F(0)]*n),("distinct-zero",list(map(F,primes)),[F(0)]*n),("common-impulse",[F(997)]*(n+1),[F(1) if i==32 else F(0) for i in range(n)]),("distinct-impulse",list(map(F,primes)),[F(1) if i==32 else F(0) for i in range(n)])]
    rows=[]
    for label,c,r in cases:
        diag,off,b=weighted(c,[F(0)]*n,r);x,_=solve(diag,off,b);assert apply(diag,off,x)==r
        wide=route(c,r,4096,2000000);assert wide[0]==(max(map(abs,r)),max(map(abs,x)))
        capped=route(c,r,128,1000000);assert capped[0] is None or capped[0]==wide[0]
        rows.append(dict(case=label,n=n,wide_operation_bound_bits=wide[1],wide_operand_bits=wide[2],wide_divisions=wide[3],cap128_admitted=capped[0] is not None,denial_stage=capped[4],denial_reason=capped[5],exact_residual_inf=str(wide[0][0]),exact_forward_inf=str(wide[0][1])))
    assert [r["cap128_admitted"] for r in rows]==[True,False,True,False]
    assert rows[1]["denial_stage"]==rows[3]["denial_stage"]=="T"
    return dict(evidence_class="ACTUAL_HOST_WEIGHTED_RESISTANCE_WIDTH_ADMISSION",rows=rows,exact_supplied_residual_only=True,python_workspace_unbounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
