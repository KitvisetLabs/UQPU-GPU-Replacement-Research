#!/usr/bin/env python3
"""Full tridiagonal residual via bounded three-value window, separate forward bound."""
import hashlib,json,math,struct,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
from qgr_exp05_packed_reference_codec import encode_ref,H,R,STRICT
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,load,digest
V=struct.Struct("<4sI");D=struct.Struct("<d")
def encode(v):return V.pack(b"QV64",len(v))+b"".join(D.pack(x) for x in v)
def residual(ref,rp,vec,vp,n):
    hr=hashlib.sha256();hv=hashlib.sha256();biggest=0
    with ref.open("rb") as rf,vec.open("rb") as vf:
        def read(f,h,k):
            nonlocal biggest
            biggest=max(biggest,k);x=f.read(k)
            if len(x)!=k:raise ValueError("short")
            h.update(x);return x
        def val():
            x=D.unpack(read(vf,hv,D.size))[0]
            if not math.isfinite(x):raise ValueError("nonfinite")
            return F.from_float(x)
        try:
            if H.unpack(read(rf,hr,H.size))!=(b"R161",n) or V.unpack(read(vf,hv,V.size))!=(b"QV64",n):return None
            left=F(0);cur=val();right=val() if n>1 else F(0);mx=F(0)
            for i in range(n):
                p,q=R.unpack(read(rf,hr,R.size))
                if q==0 or math.gcd(p,q)!=1:return None
                mx=max(mx,abs(2*cur-left-right-F(p,q)))
                left,cur=cur,right;right=val() if i+2<n else F(0)
            if rf.read(1) or vf.read(1) or hr.hexdigest()!=rp or hv.hexdigest()!=vp:return None
        except (ValueError,struct.error):return None
    return mx,biggest
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    q=decode(codec(b,64,56,64),n,64,56,64);x=green(b);good=list(map(float,green(q)));bad=good.copy();bad[1]+=0.01
    raw=encode_ref(b);pins=load(ARCHIVE.read_bytes());rp=pins[128]["reference_sha256"];assert digest(raw)==rp
    goodwire=encode(good);goodpin=digest(goodwire);rows=[];norm=max(F((i+1)*(n-i),2) for i in range(n))
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v";r.write_bytes(raw)
        for kind,values in (("good",good),("unselected-corrupt",bad)):
            wire=encode(values);v.write_bytes(wire);pin=digest(wire)
            got=residual(r,rp,v,pin,n);assert got
            exact_values=list(map(F.from_float,values));res=inf(sub(apply(exact_values),b));err=inf(sub(exact_values,x));assert res==got[0] and err<=norm*res
            if kind=="unselected-corrupt":assert residual(r,rp,v,goodpin,n) is None and res>F(1,1000)
            rows.append(dict(kind=kind,reference_bytes=len(raw),full_vector_bytes=len(wire),vector_sha256=pin,largest_parser_read=got[1],saved_vector_values=3,residual_inf=float(res),canonical_residual_1e3_pass=res<=F(1,1000),independent_exact_forward_inf=float(err),separate_forward_1e12_pass=err<=STRICT,global_forward_bound=float(norm*res),global_bound_certifies_1e12=norm*res<=STRICT))
        v.write_bytes(goodwire+b"x");assert residual(r,rp,v,digest(goodwire+b"x"),n) is None
        v.write_bytes(goodwire[:-1]);assert residual(r,rp,v,digest(goodwire[:-1]),n) is None
    assert rows[0]["canonical_residual_1e3_pass"] and rows[0]["separate_forward_1e12_pass"] and not rows[0]["global_bound_certifies_1e12"]
    return dict(evidence_class="ACTUAL_HOST_STREAMED_FULL_RESIDUAL",rows=rows,reference_pin_prior_observation=True,vector_pin_fixture_observation=True,physical_memory_peak=None,canonical_heldout_touched=False,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
