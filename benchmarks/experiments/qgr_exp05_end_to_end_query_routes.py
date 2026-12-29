#!/usr/bin/env python3
"""Actual end-to-end matched ordered query routes: trusted load, compute, receipt."""
import json,struct,hashlib
from fractions import Fraction as F
from qgr_exp05_multiquery_budget import measure,manifest,checked
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import row,canon
from qgr_exp05_matched_scalar_sparse import sparse_row
from qgr_exp05_prefix_query_control import prepare,query
from qgr_exp05_manufactured_exact_bound import green
def execute(w,m,t,n,shape,idx,route):
    q=checked(w,m,t,n,shape,idx);assert q is not None
    if route=="direct":v=[row(q,j) for j in idx]
    elif route=="sparse":
        entries=[(i,x) for i,x in enumerate(q) if x];v=[sparse_row(entries,n,j) for j in idx]
    elif route=="prefix":
        ab=prepare(q);v=[query(ab,n,j) for j in idx]
    else:
        full=green(q);v=[full[j] for j in idx]
    data=struct.pack("<"+"d"*len(v),*map(float,v))
    receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
    return data,receipt,tag(receipt)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];ref=green(b);w=codec(b,64,56,64)
            for count in (1,4,16):
                idx=[j*n//count for j in range(count)];m=manifest(w,n,shape,idx);t=tag(m)
                expected=None;times={}
                for route in ("direct","sparse","prefix","full"):
                    result,elapsed=measure(lambda:execute(w,m,t,n,shape,idx,route))
                    if expected is None:expected=result
                    assert result==expected;times[route]=elapsed
                error=max(abs(F.from_float(v)-ref[j]) for v,j in zip(struct.unpack("<"+"d"*count,expected[0]),idx));assert error<=F(1,10**12)
                rows.append(dict(n=n,shape=shape,count=count,exchange_bytes=len(w)+len(m)+len(t)+sum(map(len,expected)),joint_median_ns=times,error=float(error),same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_END_TO_END_QUERY_ROUTES",rows=rows,trials=3,public_fixture_key=True,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
