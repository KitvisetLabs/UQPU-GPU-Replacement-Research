#!/usr/bin/env python3
"""Exact streamed positive-conductance and residual pin scope."""
import json,struct,math,hashlib,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_weighted_maximum_principle_boundary import weighted,apply,solve
H=struct.Struct("<4sI");R=struct.Struct("<hH")
def pack(magic,x):return H.pack(magic,len(x))+b"".join(R.pack(v.numerator,v.denominator) for v in x)
def pin(x):return hashlib.sha256(x).hexdigest()
def entries(path,magic,n,expected,stats,positive=False):
    h=hashlib.sha256()
    with path.open("rb") as f:
        def read(k):
            data=f.read(k);stats["bytes"]+=len(data);stats["max_read"]=max(stats["max_read"],k)
            if len(data)!=k:raise ValueError("short")
            h.update(data);return data
        if H.unpack(read(H.size))!=(magic,n):raise ValueError("header")
        for _ in range(n):
            p,q=R.unpack(read(R.size))
            if q==0 or math.gcd(p,q)!=1 or positive and p<=0:raise ValueError("rational")
            yield F(p,q)
        extra=f.read(1);stats["bytes"]+=len(extra)
        if extra or h.hexdigest()!=expected:raise ValueError("digest/trailing")
def certify(c,cp,r,rp,n,between=lambda:None):
    stats={"bytes":0,"max_read":0};T=F(0);res=F(0);right=F(0);left=F(0);err=F(0);nodes=0
    def cs():return entries(c,b"WOP1",n+1,cp,stats,True)
    def rs():return entries(r,b"WRR1",n,rp,stats)
    try:
        T=sum(1/x for x in cs());t=F(0)
        with_c=cs()
        for v in rs():
            t+=1/next(with_c);right+=(T-t)*v;res=max(res,abs(v))
        next(with_c);assert next(with_c,None) is None
        between();t=F(0);with_c=cs()
        for v in rs():
            t+=1/next(with_c)
            if not v:continue
            left+=t*v;right-=(T-t)*v;nodes+=1
            err=max(err,abs(((T-t)*left+t*right)/T))
        next(with_c);assert next(with_c,None) is None
        assert right==0
    except (ValueError,struct.error,StopIteration):return None
    return res,err,nodes,stats
def packet():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        c=Path(tmp)/"c";r=Path(tmp)/"r"
        for label,cc,rr in [("weighted",[1,2,5,3,7,2,1],[0,1,0,0,-1,0]),("contrast",[1,1000,1,1000,1,1000,1],[0,0,1,0,0,0]),("fractional",[F(1,3),F(2,5),F(3,7),F(1,2)],[1,0,-1])]:
            cv=list(map(F,cc));rv=list(map(F,rr));n=len(rv);cb=pack(b"WOP1",cv);rb=pack(b"WRR1",rv);c.write_bytes(cb);r.write_bytes(rb);cp=pin(cb);rp=pin(rb)
            got=certify(c,cp,r,rp,n);assert got
            diag,off,b=weighted(cv,[F(0)]*n,rv);x,_=solve(diag,off,b);assert apply(diag,off,x)==rv
            assert got[:2]==(max(map(abs,rv)),max(map(abs,x))) and got[3]["bytes"]==3*len(cb)+2*len(rb)
            altered=pack(b"WOP1",cv[:-1]+[cv[-1]+1]);assert certify(c,cp,r,rp,n,lambda:c.write_bytes(altered)) is None
            c.write_bytes(cb);r.write_bytes(rb);assert certify(c,cp,r,rp,n,lambda:r.write_bytes(rb+b"x")) is None
            c.write_bytes(cb);r.write_bytes(rb[:-1]);assert certify(c,cp,r,pin(rb[:-1]),n) is None
            r.write_bytes(rb);bad=pack(b"WOP1",[-cv[0]]+cv[1:]);c.write_bytes(bad);assert certify(c,pin(bad),r,rp,n) is None
            rows.append(dict(case=label,operator_sha256=cp,residual_sha256=rp,operator_bytes=len(cb),residual_bytes=len(rb),all_read_bytes=got[3]["bytes"],max_parser_read=got[3]["max_read"],exact_forward_inf=str(got[1]),nodes=got[2],mutation_short_negative_denied=True))
    return dict(evidence_class="ACTUAL_HOST_STREAMED_RESISTANCE_COORDINATE",rows=rows,positive_conductance_zero_reaction_format_only=True,exact_rational_width_not_bounded=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
