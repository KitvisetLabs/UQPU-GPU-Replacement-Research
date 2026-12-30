#!/usr/bin/env python3
"""Rational accumulator bit-width admission, distinct from byte/memory claims."""
import json,math,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_streamed_signed_full_certificate import scan
from qgr_exp05_streamed_full_residual import encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest

def bounded(ref,rp,vec,vp,n,cap=None):
    peak=0;total=F(0);res=F(0);left=F(0);right=F(0);err=F(0)
    def check(*vals):
        nonlocal peak
        for a in vals:
            peak=max(peak,a.numerator.bit_length(),a.denominator.bit_length())
        if cap is not None and peak>cap:raise ValueError("bit cap")
    def first(i,r):
        nonlocal total,res
        total+=(n-i)*r;res=max(res,abs(r));check(r,total,res)
    if not scan(ref,rp,vec,vp,n,first):return None,peak
    right=total
    def second(i,r):
        nonlocal left,right,err
        left+=(i+1)*r;right-=(n-i)*r
        e=(F(n-i,n+1)*left+F(i+1,n+1)*right);err=max(err,abs(e))
        check(r,left,right,e,err)
    if not scan(ref,rp,vec,vp,n,second):return None,peak
    return (res,err),peak

def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    primes=[a for a in range(1009,2000) if all(a%d for d in range(2,math.isqrt(a)+1))][:64];assert len(primes)==64
    cases=[("prior-common",b,good),("new-common",[F(1,997)]*64,[0.0]*64),("new-distinct",[F(1,a) for a in primes],[0.0]*64)]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb)
            args=(r,digest(rb),v,digest(vb),len(bb))
            exact,peak=bounded(*args);assert exact
            vals=list(map(F.from_float,z));assert exact==(inf(sub(apply(vals),bb)),inf(sub(vals,green(bb))))
            admitted,observed=bounded(*args,128)
            assert (admitted is not None)==(peak<=128)
            rows.append(dict(case=label,n=len(bb),reference_bytes=len(rb),vector_bytes=len(vb),max_observed_rational_component_bits=peak,cap128_admitted=admitted is not None,cap_run_peak_bits=observed,exact_residual_inf=float(exact[0]),exact_forward_inf=float(exact[1]),strict_forward_pass=exact[1]<=STRICT))
    assert rows[0]["cap128_admitted"] and rows[1]["cap128_admitted"] and not rows[2]["cap128_admitted"]
    return dict(evidence_class="ACTUAL_HOST_RATIONAL_ACCUMULATOR_WIDTH_ADMISSION",rows=rows,cap_checks_post_operation_not_physical_allocation=True,no_result_on_cap_breach=True,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
