#!/usr/bin/env python3
"""Exact two-pass signed residual Green certificate on full synthetic output."""
import hashlib,json,math,struct,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_streamed_full_residual import V,D,H,R,encode,encode_ref,green,apply,inf,sub,F,codec,decode,STRICT,ARCHIVE,load,digest

def scan(ref,rp,vec,vp,n,visit):
    hr=hashlib.sha256();hv=hashlib.sha256()
    with ref.open("rb") as rf,vec.open("rb") as vf:
        def read(f,h,k):
            x=f.read(k)
            if len(x)!=k:raise ValueError("short")
            h.update(x);return x
        def val():
            x=D.unpack(read(vf,hv,D.size))[0]
            if not math.isfinite(x):raise ValueError("nonfinite")
            return F.from_float(x)
        try:
            if H.unpack(read(rf,hr,H.size))!=(b"R161",n) or V.unpack(read(vf,hv,V.size))!=(b"QV64",n):return False
            left=F(0);cur=val();right=val() if n>1 else F(0)
            for i in range(n):
                p,q=R.unpack(read(rf,hr,R.size))
                if q==0 or math.gcd(p,q)!=1:return False
                visit(i,2*cur-left-right-F(p,q))
                left,cur=cur,right;right=val() if i+2<n else F(0)
            return not rf.read(1) and not vf.read(1) and hr.hexdigest()==rp and hv.hexdigest()==vp
        except (ValueError,struct.error):return False

def certify(ref,rp,vec,vp,n,between=lambda:None):
    total=F(0);res=F(0)
    def first(i,r):
        nonlocal total,res
        total+=(n-i)*r;res=max(res,abs(r))
    if not scan(ref,rp,vec,vp,n,first):return None
    between()
    left=F(0);right=total;peak=F(0);arg=0
    def second(i,r):
        nonlocal left,right,peak,arg
        left+=(i+1)*r;right-=(n-i)*r
        e=abs((F(n-i,n+1)*left+F(i+1,n+1)*right))
        if e>peak:peak=e;arg=i
    if not scan(ref,rp,vec,vp,n,second):return None
    assert right==0
    return res,peak,arg

def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    q=decode(codec(b,64,56,64),n,64,56,64);x=green(b);good=list(map(float,green(q)));bad=good.copy();bad[1]+=0.01
    raw=encode_ref(b);rp=load(ARCHIVE.read_bytes())[128]["reference_sha256"];assert digest(raw)==rp
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v";r.write_bytes(raw)
        for k,values in (("good",good),("corrupt",bad)):
            wire=encode(values);v.write_bytes(wire);pin=digest(wire)
            got=certify(r,rp,v,pin,n);assert got
            exact=list(map(F.from_float,values));res=inf(sub(apply(exact),b));err=inf(sub(exact,x))
            assert got[:2]==(res,err) and abs(exact[got[2]]-x[got[2]])==err
            rows.append(dict(case=k,exact_residual_inf=float(res),signed_full_forward_inf=float(err),worst_index=got[2],strict_forward_pass=err<=STRICT,canonical_residual_pass=res<=F(1,1000),input_bytes_two_scans=2*(len(raw)+len(wire)),reference_sha256=rp,vector_sha256=pin))
        gw=encode(good);bw=encode(bad);v.write_bytes(gw)
        assert certify(r,rp,v,digest(gw),n,lambda:v.write_bytes(bw)) is None
        v.write_bytes(gw+b"x");assert certify(r,rp,v,digest(gw+b"x"),n) is None
        v.write_bytes(gw[:-1]);assert certify(r,rp,v,digest(gw[:-1]),n) is None
    assert rows[0]["strict_forward_pass"] and not rows[1]["strict_forward_pass"]
    return dict(evidence_class="ACTUAL_HOST_FULL_SIGNED_RESIDUAL_GREEN_CERTIFICATE",rows=rows,between_pass_mutation_trailing_short_denied=True,streamed_certificate_fixed_number_of_rational_accumulators=True,physical_memory_peak=None,canonical_heldout_touched=False,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
