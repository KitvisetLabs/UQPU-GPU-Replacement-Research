#!/usr/bin/env python3
"""Actual indexed random access versus complete authenticated wire scan; host only."""
import json,struct,hashlib,time,statistics
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec,decode,H,G
def index(w,n,g,bits):
    if H.unpack_from(w)!=(b"QGR2",n,g,bits,64,(n+g-1)//g):raise ValueError("header")
    p=H.size;offsets=[]
    for i in range(0,n,g):
        count=min(g,n-i)
        if G.unpack_from(w,p)!=(i,count):raise ValueError("index")
        p+=G.size;s=struct.unpack_from("<d",w,p)[0];p+=8
        offsets.append((p,s,count))
        if s:p+=count*bits//8
    if p!=len(w):raise ValueError("extent")
    return offsets
def lookup(w,offsets,g,bits,i):
    p,s,count=offsets[i//g];j=i%g
    if j>=count:raise ValueError("index")
    if not s:return F(0),0
    p+=j*bits//8
    return F.from_float(s)*int.from_bytes(w[p:p+bits//8],"little",signed=True),bits//8
def packet():
    rows=[]
    for n in (512,1024):
        for dense in (False,True):
            b=[F((-1)**i*(i%7+1),997) if dense or n//4<=i<n//2 else F(0) for i in range(n)]
            for g in (16,64,n):
                w=codec(b,g,56,64);pin=hashlib.sha256(w).digest();times=[]
                for _ in range(3):
                    start=time.perf_counter_ns();assert hashlib.sha256(w).digest()==pin;offsets=index(w,n,g,56);times.append(time.perf_counter_ns()-start)
                q=decode(w,n,g,56,64);read=0
                for i in (0,n//4,n//2,n-1):
                    v,size=lookup(w,offsets,g,56,i);assert v==q[i];read+=size
                # One unqueried bit changes full-stream proof, while an unaffected lookup still agrees.
                p,s,c=next(x for x in offsets if x[1]);bad=bytearray(w);bad[p+1]^=1
                assert hashlib.sha256(bad).digest()!=pin
                assert lookup(bad,offsets,g,56,n-1)[0]==q[-1]
                rows.append(dict(n=n,dense=dense,group=g,wire_bytes=len(w),index_descriptors=len(offsets),index_setup_and_digest_median_ns=statistics.median(times),queried_values=4,payload_bytes_selected=read,full_digest_bytes=len(w),trusted_full_digest_rejects_unqueried_tamper=True))
    return dict(evidence_class="ACTUAL_HOST_WIRE_INDEX_LOOKUP",rows=rows,quantum_oracle_cost=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
