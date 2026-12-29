#!/usr/bin/env python3
"""Actual Python traced allocation peak for matched full query routes."""
import json,tracemalloc
from fractions import Fraction as F
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_multiquery_budget import manifest
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];w=codec(b,64,56,64)
            for count in (1,16):
                idx=[j*n//count for j in range(count)];m=manifest(w,n,shape,idx);t=tag(m);expected=None;peaks={}
                for route in ("direct","sparse","prefix","full"):
                    tracemalloc.start()
                    try:result=execute(w,m,t,n,shape,idx,route);current,peak=tracemalloc.get_traced_memory()
                    finally:tracemalloc.stop()
                    if expected is None:expected=result
                    assert expected==result and peak>=current
                    peaks[route]=peak
                rows.append(dict(n=n,shape=shape,count=count,traced_peak_bytes=peaks,same_output_and_receipt=True,input_wire_bytes=len(w),receipt_output_bytes=sum(map(len,expected))))
    return dict(evidence_class="ACTUAL_HOST_QUERY_MEMORY_BUDGET",rows=rows,python_traced_allocations_only=True,process_rss=None,native_memory=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
