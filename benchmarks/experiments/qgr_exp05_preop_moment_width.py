#!/usr/bin/env python3
"""Pre-operation conservative integer width for signed moment arithmetic only."""
import json,math,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_streamed_signed_full_certificate import scan
from qgr_exp05_streamed_full_residual import encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest
def width(x):return abs(x).bit_length()
def route(ref,rp,vec,vp,n,cap):
    peak=0;denied=None;total=F(0);left=F(0);right=F(0);err=F(0);res=F(0)
    def guard(k):
        nonlocal peak,denied
        peak=max(peak,k)
        if k>cap:
            denied=k;raise ValueError("pre-operation moment bound")
    def mulint(a,b):
        guard(width(a)+width(b));return a*b
    def add(a,b):
        g=math.gcd(a.denominator,b.denominator);s=b.denominator//g;t=a.denominator//g
        p=mulint(a.numerator,s);q=mulint(b.numerator,t)
        guard(max(width(p),width(q))+1)
        return F(p+q,mulint(a.denominator,s))
    def mul(a,b):
        g=math.gcd(a.numerator,b.denominator);h=math.gcd(b.numerator,a.denominator)
        return F(mulint(a.numerator//g,b.numerator//h),mulint(a.denominator//h,b.denominator//g))
    def first(i,r):
        nonlocal total,res
        total=add(total,mul(F(n-i),r));res=max(res,abs(r))
    if not scan(ref,rp,vec,vp,n,first):return None,peak,denied
    right=total
    def second(i,r):
        nonlocal left,right,err
        left=add(left,mul(F(i+1),r));right=add(right,mul(F(i-n),r))
        e=add(mul(F(n-i,n+1),left),mul(F(i+1,n+1),right));err=max(err,abs(e))
    if not scan(ref,rp,vec,vp,n,second):return None,peak,denied
    assert right==0
    return (res,err),peak,denied
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:64]
    cases=[("prior-common",b,good),("new-common",[F(1,997)]*64,[0.0]*64),("new-distinct",[F(1,a) for a in primes],[0.0]*64)]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),len(bb))
            exact,wide,_=route(*args,2048);assert exact
            vals=list(map(F.from_float,z));assert exact==(inf(sub(apply(vals),bb)),inf(sub(vals,green(bb))))
            got,peak,deny=route(*args,128);assert got is None or got==exact
            rows.append(dict(case=label,wide_bound_peak_bits=wide,cap128_admitted=got is not None,first_preoperation_denial_bound_bits=deny,cap128_max_attempted_bound_bits=peak,strict_forward_pass=exact[1]<=STRICT))
    assert rows[0]["cap128_admitted"] and rows[1]["cap128_admitted"] and not rows[2]["cap128_admitted"]
    return dict(evidence_class="ACTUAL_HOST_PREOP_MOMENT_WIDTH_ADMISSION",rows=rows,moment_integer_multiply_add_only=True,residual_construction_not_prebounded=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
