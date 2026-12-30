#!/usr/bin/env python3
"""Euclidean quotient comparison/gcd scoped width and iteration admission."""
import json,math
from fractions import Fraction as F
def width(a):return abs(a).bit_length()
class Guard:
    def __init__(self,cap,steps):self.cap=cap;self.limit=steps;self.peak=0;self.used=0
    def check(self,*a):
        self.peak=max(self.peak,*map(width,a))
        if self.peak>self.cap:raise ValueError("operand width")
    def div(self,a,b):
        self.check(a,b)
        if self.used>=self.limit:raise ValueError("iteration cap")
        self.used+=1;q,r=divmod(a,b);self.check(q,r);return q,r
    def gcd(self,a,b):
        a,b=abs(a),abs(b);self.check(a,b)
        while b:_,r=self.div(a,b);a,b=b,r
        return a
    def compare(self,a,b):
        x,y=a.numerator,a.denominator;u,v=b.numerator,b.denominator
        self.check(x,y,u,v)
        if x<0<=u:return -1
        if u<0<=x:return 1
        sign=-1 if x<0 else 1;x,u=abs(x),abs(u)
        while True:
            p,r=self.div(x,y);q,s=self.div(u,v)
            if p!=q:return sign*((p>q)-(p<q))
            if not r or not s:return sign*((r>0)-(s>0))
            x,y,u,v=y,r,v,s;sign=-sign

def fib(n):
    a,b=0,1
    for _ in range(n):a,b=b,a+b
    return a
def packet():
    cases=[("wide-product",F((1<<100)-1,(1<<100)+1),F((1<<100)-2,(1<<100)+3)),("negative",F(-5,7),F(-2,3)),("equal",F(6,9),F(2,3)),("fibonacci-close",F(fib(92),fib(93)),F(fib(93),fib(94))),("oversize",F(1,1<<140),F(1,3))]
    rows=[]
    for label,a,b in cases:
        ref=(a>b)-(a<b);cross=max(width(a.numerator)+width(b.denominator),width(b.numerator)+width(a.denominator))
        wide=Guard(4096,4096);assert wide.compare(a,b)==ref
        g=Guard(128,32)
        try:got=g.compare(a,b)
        except ValueError as e:why=str(e);got=None
        else:why=None;assert got==ref
        rows.append(dict(case=label,unrestricted_result=ref,cross_product_upper_bits=cross,euclidean_operand_peak_bits=wide.peak,euclidean_divisions=wide.used,cap128_steps32_result=got,denial=why))
    assert rows[0]["cross_product_upper_bits"]>128 and rows[0]["cap128_steps32_result"]==1
    assert rows[3]["denial"]=="iteration cap" and rows[4]["denial"]=="operand width"
    gs=[]
    for a,b in [(1009*997,1009*991),(fib(93),fib(94))]:
        wide=Guard(128,4096);got=wide.gcd(a,b);assert got==math.gcd(a,b)
        g=Guard(128,32)
        try:result=g.gcd(a,b)
        except ValueError as e:result=None;why=str(e)
        else:why=None;assert result==got
        gs.append(dict(expected_gcd=got,divisions=wide.used,operand_peak_bits=wide.peak,capped_result=result,denial=why))
    assert gs[0]["capped_result"]==1009 and gs[1]["denial"]=="iteration cap"
    return dict(evidence_class="ACTUAL_HOST_EUCLIDEAN_WIDTH_ITERATION_ADMISSION",comparison_rows=rows,gcd_rows=gs,python_divmod_internal_workspace_unknown=True,integrated_stream_guard=False,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
