#!/usr/bin/env python3
"""Actual matched scalar output arithmetic, sparse index preparation and verified load."""
import json,time,statistics
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import req,load,row
def measure(fn):
    times=[]
    for _ in range(3):
        s=time.perf_counter_ns();r=fn();times.append(time.perf_counter_ns()-s)
    return r,statistics.median(times)
def sparse_row(entries,n,j):
    return sum(F((min(i,j)+1)*(n-max(i,j)),n+1)*v for i,v in entries)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)]
            w=codec(b,64,56,64);j=n//2;m=req(w,n,64,56,shape,j);t=tag(m);cap=len(w)+len(m)+len(t)
            q,loading=measure(lambda:load(w,m,t,n,64,56,shape,j,cap));assert q is not None
            entries,prep=measure(lambda:[(i,v) for i,v in enumerate(q) if v])
            a,dense=measure(lambda:row(q,j));s,sparse=measure(lambda:sparse_row(entries,n,j))
            assert a==s
            err=abs(a-row(b,j));assert err<=F(1,10**12)
            # Reusing sparse list for different query does not establish a valid request for that index.
            assert load(w,m,t,n,64,56,shape,0,cap) is None
            rows.append(dict(n=n,shape=shape,index=j,nonzero_entries=len(entries),full_terms=n,verified_load_median_ns=loading,sparse_prep_median_ns=prep,dense_query_median_ns=dense,sparse_query_median_ns=sparse,sparse_setup_plus_query_ns=prep+sparse,scalar_error=float(err),same_exact_output=True))
    return dict(evidence_class="ACTUAL_HOST_MATCHED_SCALAR_SPARSE",rows=rows,trials=3,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
