#!/usr/bin/env python3
"""Integrated guarded signed moment route; scanner residual and Python internals excluded."""
import json,math,tempfile
from pathlib import Path
from collections import namedtuple
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_streamed_signed_full_certificate import scan
from qgr_exp05_streamed_full_residual import encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest
Rat=namedtuple("Rat","numerator denominator")
def route(ref,rp,vec,vp,n,cap,steps):
    g=Guard(cap,steps);peak=0;reason=None
    zero=Rat(0,1);total=left=right=res=err=zero
    def pre(k):
        nonlocal peak
        peak=max(peak,k)
        if k>cap:raise ValueError("multiply/add bound")
    def mulint(a,b):pre(width(a)+width(b));return a*b
    def reduce(p,q):
        k=g.gcd(p,q);return Rat(p//k,q//k)
    def add(a,b):
        k=g.gcd(a.denominator,b.denominator);s=b.denominator//k;t=a.denominator//k
        p=mulint(a.numerator,s);q=mulint(b.numerator,t)
        pre(max(width(p),width(q))+1);return reduce(p+q,mulint(a.denominator,s))
    def mul(a,b):
        k=g.gcd(a.numerator,b.denominator);j=g.gcd(b.numerator,a.denominator)
        return reduce(mulint(a.numerator//k,b.numerator//j),mulint(a.denominator//j,b.denominator//k))
    def scalar(x):return Rat(x.numerator,x.denominator)
    def bigger(a,b):
        a=Rat(abs(a.numerator),a.denominator)
        return a if g.compare(a,b)>0 else b
    def first(i,r):
        nonlocal total,res,reason
        try:
            a=scalar(r);total=add(total,mul(Rat(n-i,1),a));res=bigger(a,res)
        except ValueError as e:reason=str(e);raise
    if not scan(ref,rp,vec,vp,n,first):return None,peak,g.peak,g.used,reason
    right=total
    def second(i,r):
        nonlocal left,right,err,reason
        try:
            a=scalar(r);left=add(left,mul(Rat(i+1,1),a));right=add(right,mul(Rat(i-n,1),a))
            e=add(mul(reduce(n-i,n+1),left),mul(reduce(i+1,n+1),right));err=bigger(e,err)
        except ValueError as e:reason=str(e);raise
    if not scan(ref,rp,vec,vp,n,second):return None,peak,g.peak,g.used,reason
    assert right==zero
    return (F(*res),F(*err)),peak,g.peak,g.used,reason
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:64]
    cases=[("prior",b,good),("common",[F(1,997)]*64,[0.0]*64),("distinct",[F(1,a) for a in primes],[0.0]*64)]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),len(bb))
            ref=route(*args,4096,2000000);assert ref[0]
            vals=list(map(F.from_float,z));assert ref[0]==(inf(sub(apply(vals),bb)),inf(sub(vals,green(bb))))
            got=route(*args,128,1000000);tight=route(*args,128,32)
            assert got[0] is None or got[0]==ref[0];assert tight[0] is None and tight[4]=="iteration cap"
            rows.append(dict(case=label,wide_operation_bound_bits=ref[1],wide_euclidean_operand_bits=ref[2],wide_euclidean_divisions=ref[3],cap128_million_divisions_admitted=got[0] is not None,cap_reason=got[4],tight32_denied=True,strict_forward_pass=ref[0][1]<=STRICT))
    assert [r["cap128_million_divisions_admitted"] for r in rows]==[True,True,False]
    return dict(evidence_class="ACTUAL_HOST_INTEGRATED_MOMENT_EUCLIDEAN_ADMISSION",rows=rows,scanner_residual_not_guarded=True,python_internal_workspace_unknown=True,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
