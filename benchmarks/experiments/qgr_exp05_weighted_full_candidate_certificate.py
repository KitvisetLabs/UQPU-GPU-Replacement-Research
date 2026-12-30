#!/usr/bin/env python3
"""Scoped weighted full candidate residual and exact resistance moment certificate."""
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
def certify(c,cp,b,bp,z,zp,n,between=lambda:None):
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
        T=sum(1/x for x in cs())
        for t,r in residuals():right+=(T-t)*r;res=max(res,abs(r))
        between()
        for t,r in residuals():
            if not r:continue
            left+=t*r;right-=(T-t)*r;nodes+=1
            err=max(err,abs(((T-t)*left+t*right)/T))
        assert right==0
    except (ValueError,struct.error,StopIteration,ZeroDivisionError,RuntimeError):return None
    return res,err,nodes,stats
def packet():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        c=Path(tmp)/"c";b=Path(tmp)/"b";z=Path(tmp)/"z"
        for label,cc,xx,delta in [("weighted",[1,2,5,3,7,2,1],[F(i,256) for i in (1,2,0,-1,3,2)],F(1,2**42)),("contrast",[1,1000,1,1000,1,1000,1],[F(1,256)]*6,F(0)),("fractional",[F(1,3),F(2,5),F(3,7),F(1,2)],[F(1,32),F(0),F(-1,32)],F(1,2**39))]:
            cv=list(map(F,cc));n=len(xx);diag,off,_=weighted(cv,[F(0)]*n,[F(0)]*n);rhs=apply(diag,off,xx);x,_=solve(diag,off,rhs);assert x==xx
            vv=xx.copy();vv[n//2]+=delta
            cb=pack(b"WOP1",cv);bb=pack(b"R161",rhs);zb=encode(list(map(float,vv)));c.write_bytes(cb);b.write_bytes(bb);z.write_bytes(zb);args=(c,pin(cb),b,pin(bb),z,pin(zb),n)
            got=certify(*args);assert got
            residual=[a-b for a,b in zip(apply(diag,off,vv),rhs)]
            assert got[:2]==(max(map(abs,residual)),delta) and got[3]["bytes"]==3*len(cb)+2*len(bb)+2*len(zb)
            assert certify(*args,between=lambda:z.write_bytes(zb+b"x")) is None
            z.write_bytes(zb);assert certify(*args,between=lambda:b.write_bytes(bb[:-1])) is None
            b.write_bytes(bb);z.write_bytes(zb);assert certify(*args,between=lambda:c.write_bytes(cb+b"x")) is None
            rows.append(dict(case=label,operator_sha256=pin(cb),rhs_sha256=pin(bb),candidate_sha256=pin(zb),all_read_bytes=got[3]["bytes"],max_parser_read=got[3]["max_read"],exact_residual_inf=str(got[0]),exact_forward_inf=str(got[1]),strict_forward_pass=got[1]<=STRICT,canonical_residual_pass=got[0]<=F(1,1000),all_three_mutations_denied=True))
    assert [r["strict_forward_pass"] for r in rows]==[True,True,False]
    return dict(evidence_class="ACTUAL_HOST_WEIGHTED_FULL_CANDIDATE_CERTIFICATE",rows=rows,positive_conductance_zero_reaction_only=True,exact_rational_width_not_bounded=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
