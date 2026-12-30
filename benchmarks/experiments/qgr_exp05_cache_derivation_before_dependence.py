#!/usr/bin/env python3
"""Derivation admission before cached T-dependent moment arithmetic."""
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
    if len(cache)>256 or pin(cache)!=expected:return None
    try:
        data=json.loads(cache);T=F(data['T'])
        if cache!=capsule(cp,n,T) or T<=0:return None
    except (ValueError,TypeError,KeyError,ZeroDivisionError):return None
    stats={"bytes":0,"max_read":0};res=F(0);err=F(0);nodes=0;right=F(0);left=F(0);actual_T=None
    def cs():return entries(c,b"WOP1",n+1,cp,stats,True)
    def residuals():
        nonlocal actual_T
        cg=cs();bg=entries(b,b"R161",n,bp,stats);vg=values(z,n,zp,stats)
        le=F(0);cu=next(vg);ri=next(vg) if n>1 else F(0);a=next(cg);q=next(cg);t=F(0)
        for i in range(n):
            t+=1/a;r=a*(cu-le)+q*(cu-ri)-next(bg)
            yield t,r
            le,cu=cu,ri;ri=next(vg) if i+2<n else F(0)
            a=q;q=next(cg) if i+1<n else F(0)
        actual_T=t+1/a
        assert next(cg,None) is None and next(bg,None) is None and next(vg,None) is None
    try:
        S=F(0);M=F(0)
        for t,r in residuals():S+=r;M+=t*r;res=max(res,abs(r))
        if actual_T!=T:return None,stats,'derived mismatch before dependent arithmetic'
        right=T*S-M
        for t,r in residuals():
            if not r:continue
            left+=t*r;right-=(T-t)*r;nodes+=1
            err=max(err,abs(((T-t)*left+t*right)/T))
        if actual_T!=T:return None,stats,'derived mismatch second pass'
        assert right==0
    except (ValueError,struct.error,StopIteration,ZeroDivisionError,RuntimeError):return None
    return res,err,nodes,stats
from qgr_exp05_weighted_full_candidate_certificate import certify as baseline
def capsule(cp,n,T):return json.dumps(dict(operator_sha256=cp,n=n,T=str(T),scope="WOP1-positive-zero-reaction"),sort_keys=True,separators=(",",":")).encode()
def packet():
    cv=list(map(F,[1,2,5,3,7,2,1]));n=6;diag,off,_=weighted(cv,[F(0)]*n,[F(0)]*n)
    xs=[[F(1,256)]*n,[F((-1)**i,256) for i in range(n)]]
    cb=pack(b"WOP1",cv);cp=pin(cb);T=sum(1/x for x in cv);cap=capsule(cp,n,T);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        c=Path(tmp)/"c";b=Path(tmp)/"b";z=Path(tmp)/"z";c.write_bytes(cb)
        for i,j in [(0,0),(1,1),(0,1)]:
            rhs=apply(diag,off,xs[i]);candidate=xs[j].copy()
            if i==j==1:candidate[2]+=F(1,2**42)
            bb=pack(b"R161",rhs);zb=encode(list(map(float,candidate)));b.write_bytes(bb);z.write_bytes(zb);args=(c,cp,b,pin(bb),z,pin(zb),n)
            plain=baseline(*args);got=certify_cached(*args,cap,pin(cap));assert plain and got and plain[:3]==got[:3]
            denies=[]
            for v in (T*2,T/2):
                fake=capsule(cp,n,v);bad=certify_cached(*args,fake,pin(fake));assert bad[0] is None and bad[2]=="derived mismatch before dependent arithmetic";denies.append(bad[1]["bytes"])
            huge=capsule(cp,n,F(1,10**300));assert len(huge)>256 and certify_cached(*args,huge,pin(huge)) is None
            rows.append(dict(rhs_case=i,candidate_case=j,exact_residual_inf=str(got[0]),exact_forward_inf=str(got[1]),valid_stream_bytes=got[3]["bytes"],fake_double_half_bytes_to_deny=denies,oversize_capsule_denied_before_parse=True,derived_total_admitted_before_dependent_arithmetic=True))
    return dict(evidence_class="ACTUAL_HOST_CACHE_DERIVATION_BEFORE_DEPENDENCE",rows=rows,capsule_cap_bytes=256,remaining_fraction_arithmetic_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
