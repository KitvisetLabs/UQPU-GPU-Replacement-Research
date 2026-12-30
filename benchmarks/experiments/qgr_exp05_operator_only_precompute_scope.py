#!/usr/bin/env python3
"""Operator-only resistance total cache, independently pinned, task validation retained."""
import json,struct,math,hashlib,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_streamed_resistance_coordinate import entries,pack,pin,H
from qgr_exp05_streamed_full_residual import encode,V,D,STRICT
from qgr_exp05_weighted_maximum_principle_boundary import weighted,apply,solve
def values(path,n,expected,stats):
    h=hashlib.sha256()
    with path.open("rb") as f:
        def read(k):
            b=f.read(k);stats["bytes"]+=len(b);stats["max_read"]=max(stats["max_read"],k)
            if len(b)!=k:raise ValueError("short")
            h.update(b);return b
        if V.unpack(read(V.size))!=(b"QV64",n):raise ValueError("header")
        for _ in range(n):
            x=D.unpack(read(D.size))[0]
            if not math.isfinite(x):raise ValueError("nonfinite")
            yield F.from_float(x)
        e=f.read(1);stats["bytes"]+=len(e)
        if e or h.hexdigest()!=expected:raise ValueError("digest/trailing")
def certify_cached(c,cp,b,bp,z,zp,n,cache,expected):
    if pin(cache)!=expected:return None
    try:
        data=json.loads(cache);T=F(data['T'])
        if cache!=capsule(cp,n,T) or T<=0:return None
    except (ValueError,TypeError,KeyError,ZeroDivisionError):return None
    stats={"bytes":0,"max_read":0};res=F(0);err=F(0);nodes=0;right=F(0);left=F(0)
    def cs():return entries(c,b"WOP1",n+1,cp,stats,True)
    def residuals():
        cg=cs();bg=entries(b,b"R161",n,bp,stats);vg=values(z,n,zp,stats)
        le=F(0);cu=next(vg);ri=next(vg) if n>1 else F(0);a=next(cg);q=next(cg);t=F(0)
        for i in range(n):
            t+=1/a;r=a*(cu-le)+q*(cu-ri)-next(bg)
            yield t,r
            le,cu=cu,ri;ri=next(vg) if i+2<n else F(0)
            a=q;q=next(cg) if i+1<n else F(0)
        assert next(cg,None) is None and next(bg,None) is None and next(vg,None) is None
    try:
        for t,r in residuals():right+=(T-t)*r;res=max(res,abs(r))
        for t,r in residuals():
            if not r:continue
            left+=t*r;right-=(T-t)*r;nodes+=1
            err=max(err,abs(((T-t)*left+t*right)/T))
        assert right==0
    except (ValueError,struct.error,StopIteration,ZeroDivisionError,RuntimeError):return None
    return res,err,nodes,stats
from qgr_exp05_weighted_full_candidate_certificate import certify as baseline
def capsule(cp,n,T):return json.dumps(dict(operator_sha256=cp,n=n,T=str(T),scope="WOP1-positive-zero-reaction"),sort_keys=True,separators=(",",":")).encode()
def packet():
    cv=list(map(F,[1,2,5,3,7,2,1]));n=6;diag,off,_=weighted(cv,[F(0)]*n,[F(0)]*n)
    xs=[[F(1,256)]*n,[F((-1)**i,256) for i in range(n)]]
    cb=pack(b"WOP1",cv);cp=pin(cb);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        c=Path(tmp)/"c";b=Path(tmp)/"b";z=Path(tmp)/"z";c.write_bytes(cb)
        s={"bytes":0,"max_read":0};T=sum(1/x for x in entries(c,b"WOP1",n+1,cp,s,True))
        cap=capsule(cp,n,T);expected=pin(cap);fake=capsule(cp,n,T*2)
        for i,j in [(0,0),(1,1),(0,1)]:
            rhs=apply(diag,off,xs[i]);candidate=xs[j].copy()
            if i==j==1:candidate[2]+=F(1,2**42)
            bb=pack(b"R161",rhs);zb=encode(list(map(float,candidate)));b.write_bytes(bb);z.write_bytes(zb)
            args=(c,cp,b,pin(bb),z,pin(zb),n);plain=baseline(*args);cached=certify_cached(*args,cap,expected)
            assert plain and cached and plain[:3]==cached[:3]
            assert cached[3]["bytes"]+len(cb)==plain[3]["bytes"]
            assert certify_cached(*args,fake,expected) is None
            assert certify_cached(*args,capsule("0"*64,n,T),pin(capsule("0"*64,n,T))) is None
            bad=certify_cached(*args,fake,pin(fake));assert bad
            if i!=j:assert bad[1]!=plain[1]
            rows.append(dict(rhs_case=i,candidate_case=j,exact_residual_inf=str(plain[0]),exact_forward_inf=str(plain[1]),strict_forward_pass=plain[1]<=STRICT,plain_stream_bytes=plain[3]["bytes"],cached_stream_bytes=cached[3]["bytes"],wrong_expected_cache_pin_denied=True,self_rehashed_fake_forward=str(bad[1]),self_rehash_is_not_provenance=True))
    return dict(evidence_class="ACTUAL_HOST_OPERATOR_ONLY_PRECOMPUTE_SCOPE",rows=rows,operator_prep_read_bytes=s["bytes"],cached_capsule_bytes=len(cap),operator_sha256=cp,capsule_sha256=expected,full_operator_rhs_candidate_scans_still_validated=True,fixture_expected_pin_not_external_authority=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
