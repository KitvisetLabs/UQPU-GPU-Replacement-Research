#!/usr/bin/env python3
"""Actual repeated matched scalar query batch with separate request scope."""
import json,hashlib,hmac,time,statistics,struct
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon,row
from qgr_exp05_matched_scalar_sparse import sparse_row
from qgr_exp05_manufactured_exact_bound import green
def measure(fn):
    times=[]
    for _ in range(3):
        s=time.perf_counter_ns();r=fn();times.append(time.perf_counter_ns()-s)
    return r,statistics.median(times)
def manifest(w,n,shape,indices):
    return canon(dict(task="ordered-coordinate-batch",n=n,shape=shape,group=64,bits=56,scale=64,indices=indices,sha256=hashlib.sha256(w).hexdigest()))
def checked(w,m,t,n,shape,indices):
    if not hmac.compare_digest(tag(m),t) or m!=manifest(w,n,shape,indices):return None
    return decode(w,n,64,56,64)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)]
            w=codec(b,64,56,64);reference=green(b)
            for count in (1,4,16):
                idx=[i*n//count for i in range(count)];m=manifest(w,n,shape,idx);t=tag(m)
                q,loading=measure(lambda:checked(w,m,t,n,shape,idx));assert q is not None
                entries,prep=measure(lambda:[(i,v) for i,v in enumerate(q) if v])
                dense,dn=measure(lambda:[row(q,j) for j in idx]);sparse,sn=measure(lambda:[sparse_row(entries,n,j) for j in idx])
                full,fn=measure(lambda:green(q));assert dense==sparse==[full[j] for j in idx]
                data=struct.pack("<"+"d"*count,*map(float,dense));decoded=struct.unpack("<"+"d"*count,data)
                err=max(abs(F.from_float(v)-reference[j]) for v,j in zip(decoded,idx));assert err<=F(1,10**12)
                receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
                assert checked(w,m,t,n,shape,list(reversed(idx)) if count>1 else [1]) is None
                rows.append(dict(n=n,shape=shape,count=count,nonzero_entries=len(entries),input_and_output_exchange_bytes=len(w)+len(m)+len(t)+len(data)+len(receipt)+len(tag(receipt)),verified_load_median_ns=loading,dense_query_median_ns=dn,sparse_prep_median_ns=prep,sparse_batch_median_ns=sn,full_compute_median_ns=fn,dense_total_components_ns=loading+dn,sparse_total_components_ns=loading+prep+sn,full_total_components_ns=loading+fn,error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_MULTIQUERY_BUDGET",rows=rows,trials=3,public_fixture_key=True,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
