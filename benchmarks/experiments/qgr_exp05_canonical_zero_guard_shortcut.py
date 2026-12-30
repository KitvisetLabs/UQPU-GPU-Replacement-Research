#!/usr/bin/env python3
"""Exact canonical zero/equality fast paths under operand and division guards."""
import json,math,tempfile,hashlib,struct,time,tracemalloc
from pathlib import Path
from collections import namedtuple
from fractions import Fraction as F
from qgr_exp05_euclidean_admission import Guard,width
from qgr_exp05_streamed_full_residual import V,D,H,R,encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest
Rat=namedtuple("Rat","numerator denominator")
def route(ref,rp,vec,vp,n,cap,steps):
    g=Guard(cap,steps);peak=0;reason=None;shortcuts=0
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
        nonlocal shortcuts
        g.check(a.numerator,a.denominator,b.numerator,b.denominator)
        if a==zero or b==zero:
            shortcuts+=1;return b if a==zero else a
        k=g.gcd(a.denominator,b.denominator);s=exact_div(b.denominator,k);t=exact_div(a.denominator,k)
        p=mulint(a.numerator,s);q=mulint(b.numerator,t)
        pre(max(width(p),width(q))+1);return reduce(p+q,mulint(a.denominator,s))
    def mul(a,b):
        nonlocal shortcuts
        g.check(a.numerator,a.denominator,b.numerator,b.denominator)
        if a==zero or b==zero:
            shortcuts+=1;return zero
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
        nonlocal shortcuts
        a=Rat(abs(a.numerator),a.denominator)
        g.check(a.numerator,a.denominator,b.numerator,b.denominator)
        if a==b or a==zero or b==zero:
            shortcuts+=1;return b if a==zero else a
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
    return (res,err,residual_pass,forward_pass),peak,g.peak,g.used,reason,shortcuts
from qgr_exp05_guarded_strict_gate_trace import route as baseline
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    cases=[("prior",b,good),("zero",[F(0)]*64,[0.0]*64),("nonzero",[F(1,997)]*64,[0.0]*64)]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),len(bb))
            t=time.perf_counter_ns();old=baseline(*args,128,2000000);oldtime=time.perf_counter_ns()-t
            t=time.perf_counter_ns();new=route(*args,128,2000000);newtime=time.perf_counter_ns()-t
            assert old[0]==new[0] and old[0] is not None
            assert new[3]<=old[3] and new[5]>0
            assert route(*args,128,new[3])[0]==new[0] and route(*args,128,new[3]-1)[0] is None
            rows.append(dict(case=label,baseline_divisions=old[3],shortcut_divisions=new[3],shortcut_hits=new[5],baseline_elapsed_ns=oldtime,shortcut_elapsed_ns=newtime,strict_forward_pass=new[0][3],residual_pass=new[0][2],exact_result_equal=True,exact_new_budget_replays=True,one_less_denied=True))
    assert all(r["shortcut_divisions"]<r["baseline_divisions"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_CANONICAL_ZERO_GUARD_SHORTCUT",rows=rows,operand_checks_retained=True,shortcut_counts_route_specific=True,single_timing_pair_only=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
