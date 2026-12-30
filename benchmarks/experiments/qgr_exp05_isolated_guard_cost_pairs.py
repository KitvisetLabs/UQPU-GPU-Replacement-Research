#!/usr/bin/env python3
"""Isolated paired host costs for exact signed certificate and guarded strict route."""
import hashlib,json,os,resource,statistics,subprocess,sys,tempfile,time
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_guarded_strict_gate_trace import route
from qgr_exp05_streamed_signed_full_certificate import certify
from qgr_exp05_streamed_full_residual import encode,encode_ref,green,codec,decode,STRICT,ARCHIVE,load,digest
def worker(kind,r,v,rp,vp,n):
    pre=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;t=time.perf_counter_ns()
    if kind=="guard":
        got=route(r,rp,v,vp,n,128,1000000);assert got[0]
        a=F(*got[0][0]);b=F(*got[0][1]);rp_pass,fp=got[0][2:];div=got[3]
    else:
        got=certify(r,rp,v,vp,n);assert got
        a,b,_=got;rp_pass=a<=F(1,1000);fp=b<=STRICT;div=None
    elapsed=time.perf_counter_ns()-t;post=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return dict(kind=kind,residual=str(a),forward=str(b),residual_pass=rp_pass,forward_pass=fp,explicit_guarded_divisions=div,elapsed_ns=elapsed,process_highwater_before_kib=pre,process_highwater_after_kib=post)
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    z=list(map(float,green(decode(codec(b,64,56,64),n,64,56,64))))
    rb=encode_ref(b);vb=encode(z);rp=digest(rb);vp=digest(vb);assert rp==load(ARCHIVE.read_bytes())[128]["reference_sha256"]
    samples=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";v=Path(tmp)/"v";r.write_bytes(rb);v.write_bytes(vb)
        for order in [("plain","guard"),("guard","plain"),("plain","guard")]:
            for kind in order:
                result=subprocess.run([sys.executable,__file__,"--worker",kind,str(r),str(v),rp,vp,str(n)],capture_output=True,text=True,check=True)
                samples.append(json.loads(result.stdout))
    key=lambda x:(x["residual"],x["forward"],x["residual_pass"],x["forward_pass"])
    assert all(key(s)==key(samples[0]) for s in samples) and samples[0]["forward_pass"]
    assert all(s["process_highwater_after_kib"]>=s["process_highwater_before_kib"] for s in samples)
    med={k:statistics.median(s["elapsed_ns"] for s in samples if s["kind"]==k) for k in ("plain","guard")}
    return dict(evidence_class="ACTUAL_HOST_ISOLATED_GUARD_COST_PAIRS",samples=samples,median_elapsed_ns=med,reference_sha256=rp,vector_sha256=vp,reference_bytes=len(rb),vector_bytes=len(vb),linux_ru_maxrss_kib_process_highwater_only=True,route_allocation_delta_not_identified=True,physical_cap_enforced=False,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":
    if len(sys.argv)>1:
        _,_,k,r,v,rp,vp,n=sys.argv;print(json.dumps(worker(k,Path(r),Path(v),rp,vp,int(n))))
    else:print(json.dumps(packet(),indent=2))
