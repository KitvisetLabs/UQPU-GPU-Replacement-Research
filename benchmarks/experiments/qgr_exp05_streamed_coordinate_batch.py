#!/usr/bin/env python3
"""Exact sorted coordinate batch via streaming weighted sums, no prefix arrays."""
import json,tracemalloc,struct,hashlib
from fractions import Fraction as F
from qgr_exp05_multiquery_budget import measure,manifest,checked
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon
def streamed(q,indices):
    if indices!=sorted(set(indices)):raise ValueError("index order")
    n=len(q);right=sum((n-i)*v for i,v in enumerate(q));left=F(0);i=0;out=[]
    for j in indices:
        while i<=j:
            left+=(i+1)*q[i];right-=(n-i)*q[i];i+=1
        out.append(((n-j)*left+(j+1)*right)/(n+1))
    return out
def execute_stream(w,m,t,n,shape,indices):
    q=checked(w,m,t,n,shape,indices);assert q is not None
    data=struct.pack("<"+"d"*len(indices),*map(float,streamed(q,indices)))
    receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
    return data,receipt,tag(receipt)
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];w=codec(b,64,56,64)
        for count in (1,16):
            idx=[j*n//count for j in range(count)];m=manifest(w,n,shape,idx);t=tag(m);comparison={}
            for name,fn in (("stream",lambda:execute_stream(w,m,t,n,shape,idx)),("prefix",lambda:execute(w,m,t,n,shape,idx,"prefix"))):
                result,elapsed=measure(fn)
                tracemalloc.start()
                try:other=fn();_,peak=tracemalloc.get_traced_memory()
                finally:tracemalloc.stop()
                assert result==other
                comparison[name]=dict(joint_median_ns=elapsed,traced_peak_bytes=peak)
                if name=="stream":expected=result
                else:assert expected==result
            try:streamed([F(1)]*2,[1,0])
            except ValueError:pass
            else:raise AssertionError("order")
            rows.append(dict(n=n,shape=shape,count=count,routes=comparison,same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_STREAMED_COORDINATE_BATCH",rows=rows,trials=3,python_traced_only=True,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
