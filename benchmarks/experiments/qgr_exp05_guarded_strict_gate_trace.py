#!/usr/bin/env python3
"""Integrated predecode, residual and moment pair guard with explicit quotient budget."""
import json,math,tempfile,hashlib,struct,time,tracemalloc
from pathlib import Path
from collections import namedtuple
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_streamed_full_residual import V,D,H,R,encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest
Rat=namedtuple("Rat","numerator denominator")
def route(ref,rp,vec,vp,n,cap,steps):
    g=Guard(cap,steps);peak=0;reason=None
    zero=Rat(0,1);total=left=right=res=err=zero
    def pre(k):
        nonlocal peak
        peak=max(peak,k)
        if k>cap:raise ValueError("multiply/add bound")
    def mulint(a,b):pre(width(a)+width(b));return a*b
    def exact_div(p,q):
        a,b=g.div(p,q);assert b==0;return a
    def reduce(p,q):
        k=g.gcd(p,q);return Rat(exact_div(p,k),exact_div(q,k))
    def add(a,b):
        k=g.gcd(a.denominator,b.denominator);s=exact_div(b.denominator,k);t=exact_div(a.denominator,k)
        p=mulint(a.numerator,s);q=mulint(b.numerator,t)
        pre(max(width(p),width(q))+1);return reduce(p+q,mulint(a.denominator,s))
    def mul(a,b):
        k=g.gcd(a.numerator,b.denominator);j=g.gcd(b.numerator,a.denominator)
        return reduce(mulint(exact_div(a.numerator,k),exact_div(b.numerator,j)),mulint(exact_div(a.denominator,j),exact_div(b.denominator,k)))
    def scalar(x):return x
    def neg(x):return Rat(-x.numerator,x.denominator)
    def decode64(raw):
        u=int.from_bytes(raw,"little");sign=-1 if u>>63 else 1
        exp=(u>>52)&2047;m=u&((1<<52)-1)
        if exp==2047:raise ValueError("nonfinite")
        if exp:m|=1<<52;power=exp-1075
        else:power=-1074
        if not m:return zero
        trailing=(m&-m).bit_length()-1;m>>=trailing;power+=trailing
        if power>=0:pre(width(m)+power);return Rat(sign*(m<<power),1)
        pre(max(width(m),1-power));return Rat(sign*m,1<<(-power))
    def scan(ref,rp,vec,vp,n,visit):
        nonlocal reason
        hr=hashlib.sha256();hv=hashlib.sha256()
        try:
            with ref.open("rb") as rf,vec.open("rb") as vf:
                def read(f,h,k):
                    x=f.read(k)
                    if len(x)!=k:raise ValueError("short")
                    h.update(x);return x
                def val():return decode64(read(vf,hv,D.size))
                if H.unpack(read(rf,hr,H.size))!=(b"R161",n) or V.unpack(read(vf,hv,V.size))!=(b"QV64",n):raise ValueError("header")
                l=zero;c=val();r=val() if n>1 else zero
                for i in range(n):
                    p,q=R.unpack(read(rf,hr,R.size))
                    if q==0 or g.gcd(p,q)!=1:raise ValueError("reference")
                    rr=add(add(add(c,c),neg(l)),neg(r));rr=add(rr,Rat(-p,q))
                    visit(i,rr);l,c=c,r;r=val() if i+2<n else zero
                if rf.read(1) or vf.read(1) or hr.hexdigest()!=rp or hv.hexdigest()!=vp:raise ValueError("pin")
        except (ValueError,struct.error) as e:reason=str(e);return False
        return True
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
    try:
        residual_pass=g.compare(res,Rat(1,1000))<=0
        forward_pass=g.compare(err,Rat(1,10**12))<=0
    except ValueError as e:return None,peak,g.peak,g.used,str(e)
    return (res,err,residual_pass,forward_pass),peak,g.peak,g.used,reason
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    cases=[("prior",b,good),("residual-boundary",[F(1,1000)],[0.0]),("forward-below",[F(0)],[2.0**-40]),("forward-above",[F(0)],[2.0**-39])]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),len(bb))
            t=time.perf_counter_ns();ref=route(*args,128,2000000);elapsed=time.perf_counter_ns()-t;assert ref[0]
            vals=list(map(F.from_float,z));res,err=inf(sub(apply(vals),bb)),inf(sub(vals,green(bb)))
            assert (F(*ref[0][0]),F(*ref[0][1]))==(res,err) and ref[0][2:]==(res<=F(1,1000),err<=STRICT)
            tight=route(*args,128,ref[3]-1);assert tight[0] is None and tight[4]=="iteration cap"
            tracemalloc.start();traced=route(*args,128,2000000);_,peak=tracemalloc.get_traced_memory();tracemalloc.stop();assert traced==ref
            rows.append(dict(case=label,guarded_divisions=ref[3],operation_bound_bits=ref[1],canonical_residual_pass=ref[0][2],strict_forward_pass=ref[0][3],one_less_denied_in_final_gate=True,untraced_elapsed_ns=elapsed,tracemalloc_peak_bytes=peak))
    assert [(r["canonical_residual_pass"],r["strict_forward_pass"]) for r in rows]==[(True,True),(True,False),(True,True),(True,False)]
    return dict(evidence_class="ACTUAL_HOST_GUARDED_STRICT_GATE_TRACE",rows=rows,final_gate_guarded=True,reference_validation_and_fixture_generation_outside_trace=True,tracemalloc_not_process_rss_or_physical_cap=True,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
