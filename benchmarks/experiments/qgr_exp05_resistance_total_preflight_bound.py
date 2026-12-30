#!/usr/bin/env python3
"""Conservative resistance total pre-admission with explicit false rejection."""
import json,math
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
def preflight(c,cap):
    g=Guard(cap,1000000);D=1;peak=0
    try:
        if any(x<=0 for x in c):return None,"nonpositive",peak,g.used
        for x in c:
            p=x.numerator;q=x.denominator;g.check(p,q)
            k=g.gcd(D,p);a,rem=g.div(D,k);assert rem==0
            bound=width(a)+width(p);peak=max(peak,bound)
            if bound>cap:return None,"lcm preproduct",peak,g.used
            D=a*p;g.check(D)
        term=0
        for x in c:
            a,rem=g.div(D,x.numerator);assert rem==0
            term=max(term,width(a)+width(x.denominator))
        bound=term+(len(c)-1).bit_length();peak=max(peak,bound,width(D))
        if bound>cap:return None,"numerator sum bound",peak,g.used
    except ValueError:return None,"operand or iteration",peak,g.used
    return (D,bound),None,peak,g.used
def packet():
    primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:65]
    cases=[("common",[F(997)]*65,128),("distinct",list(map(F,primes)),128),("repeated-mixed",[F(2,3),F(7,5),F(2,3),F(7,5)]*16,128),("conservative-small",[F(3)]*3,2),("nonpositive",[F(1),F(0)],128)]
    rows=[]
    for label,c,cap in cases:
        got,why,bound,div=preflight(c,cap)
        actual=sum(1/x for x in c) if all(x>0 for x in c) else None
        exact_bits=max(width(actual.numerator),width(actual.denominator)) if actual is not None else None
        if got:assert actual is not None and exact_bits<=cap and actual.denominator<=got[0] and width(actual.numerator)<=got[1]
        rows.append(dict(case=label,edges=len(c),cap=cap,pre_admitted=got is not None,denial=why,bound_max_bits=bound,explicit_divisions=div,exact_normalized_bits=exact_bits,conservative_false_rejection=got is None and exact_bits is not None and exact_bits<=cap))
    assert [r["pre_admitted"] for r in rows]==[True,False,True,False,False]
    assert rows[3]["conservative_false_rejection"] and not rows[1]["conservative_false_rejection"]
    return dict(evidence_class="ACTUAL_HOST_RESISTANCE_TOTAL_PREFLIGHT_BOUND",rows=rows,positive_conductance_only=True,bounds_unreduced_sum_and_lcm_not_full_certificate=True,internal_workspace_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
