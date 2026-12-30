#!/usr/bin/env python3
"""Binary64 predecode width and guarded residual construction, no physical cap."""
import hashlib,json,math,struct,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_streamed_full_residual import V,D,H,R,encode,encode_ref,green,apply,inf,sub,codec,decode,STRICT,ARCHIVE,load,digest
def width(x):return abs(x).bit_length()
def scan(ref,rp,vec,vp,n,cap):
    peak=0;stage="decode";denial=None;maximum=F(0)
    def guard(k):
        nonlocal peak,denial
        peak=max(peak,k)
        if k>cap:denial=stage;raise ValueError("width")
    def mulint(a,b):
        guard(width(a)+width(b));return a*b
    def add(a,b):
        g=math.gcd(a.denominator,b.denominator);s=b.denominator//g;t=a.denominator//g
        p=mulint(a.numerator,s);q=mulint(b.numerator,t)
        guard(max(width(p),width(q))+1)
        return F(p+q,mulint(a.denominator,s))
    def decode64(raw):
        u=int.from_bytes(raw,"little");sign=-1 if u>>63 else 1
        exp=(u>>52)&2047;m=u&((1<<52)-1)
        if exp==2047:raise ValueError("nonfinite")
        if exp:m|=1<<52;power=exp-1075
        else:power=-1074
        if not m:return F(0)
        trailing=(m&-m).bit_length()-1;m>>=trailing;power+=trailing
        if power>=0:guard(width(m)+power);return F(sign*(m<<power))
        guard(max(width(m),1-power));return F(sign*m,1<<(-power))
    hr=hashlib.sha256();hv=hashlib.sha256()
    try:
        with ref.open("rb") as rf,vec.open("rb") as vf:
            def read(f,h,k):
                x=f.read(k)
                if len(x)!=k:raise ValueError("short")
                h.update(x);return x
            def val():
                nonlocal stage
                stage="decode";return decode64(read(vf,hv,D.size))
            if H.unpack(read(rf,hr,H.size))!=(b"R161",n) or V.unpack(read(vf,hv,V.size))!=(b"QV64",n):return None,peak,denial
            left=F(0);cur=val();right=val() if n>1 else F(0)
            for i in range(n):
                p,q=R.unpack(read(rf,hr,R.size))
                if q==0 or math.gcd(p,q)!=1:raise ValueError("ref")
                stage="residual";guard(max(width(p),width(q)))
                r=add(add(add(cur,cur),-left),-right);r=add(r,-F(p,q))
                maximum=max(maximum,abs(r));left,cur=cur,right;right=val() if i+2<n else F(0)
            if rf.read(1) or vf.read(1) or hr.hexdigest()!=rp or hv.hexdigest()!=vp:raise ValueError("pin")
    except (ValueError,struct.error):return None,peak,denial
    return maximum,peak,denial
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    good=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    assert digest(encode_ref(b))==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    cases=[("prior",b,good),("zero",[F(0)],[0.0]),("min-subnormal",[F(0)],[float.fromhex("0x0.0000000000001p-1022")]),("max-finite",[F(0)],[float.fromhex("0x1.fffffffffffffp+1023")]),("mixed-rhs",[F(1,65521)],[2.0**-120])]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v"
        for label,bb,z in cases:
            rb=encode_ref(bb);vb=encode(z);r.write_bytes(rb);v.write_bytes(vb);args=(r,digest(rb),v,digest(vb),len(bb))
            wide,w,_=scan(*args,4096);assert wide==inf(sub(apply(list(map(F.from_float,z))),bb))
            got,p,d=scan(*args,128);assert got is None or got==wide
            rows.append(dict(case=label,wide_bound_peak_bits=w,cap128_admitted=got is not None,cap128_max_attempted_bound_bits=p,denial_stage=d,canonical_residual_pass=wide<=F(1,1000)))
    assert [r["cap128_admitted"] for r in rows]==[True,True,False,False,False]
    assert [r["denial_stage"] for r in rows[2:]]==["decode","decode","residual"]
    return dict(evidence_class="ACTUAL_HOST_PREDECODE_RESIDUAL_WIDTH",rows=rows,guarded_products_additions_and_binary64_shift_only=True,rational_comparison_and_gcd_workspace_not_bounded=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
