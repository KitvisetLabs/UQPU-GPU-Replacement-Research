#!/usr/bin/env python3
"""Actual matched accepted query route latency and traced memory under retained pressure."""
import json,tracemalloc
from fractions import Fraction as F
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_multiquery_budget import manifest,measure
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];w=codec(b,64,56,64)
        for count in (1,16):
            idx=[j*n//count for j in range(count)];m=manifest(w,n,shape,idx);t=tag(m)
            for pressure in (0,262144):
                candidates=[];expected=None
                for route in ("direct","sparse","prefix","full"):
                    retained=bytearray(pressure)
                    result,elapsed=measure(lambda:execute(w,m,t,n,shape,idx,route))
                    del retained
                    if expected is None:expected=result
                    assert result==expected
                    tracemalloc.start()
                    try:
                        retained=bytearray(pressure);again=execute(w,m,t,n,shape,idx,route);_,peak=tracemalloc.get_traced_memory()
                        assert again==expected
                    finally:tracemalloc.stop();del retained
                    candidates.append(dict(route=route,joint_median_ns=elapsed,traced_peak_bytes=peak))
                frontier=[x["route"] for x in candidates if not any(y["joint_median_ns"]<=x["joint_median_ns"] and y["traced_peak_bytes"]<=x["traced_peak_bytes"] and (y["joint_median_ns"]<x["joint_median_ns"] or y["traced_peak_bytes"]<x["traced_peak_bytes"]) for y in candidates)]
                # Fixed diagnostic caps, not measured device capacity.
                choices={}
                for cap in (131072,524288):
                    fit=[x for x in candidates if x["traced_peak_bytes"]<=cap]
                    choices[str(cap)]=min(fit,key=lambda x:x["joint_median_ns"])["route"] if fit else None
                rows.append(dict(shape=shape,count=count,retained_synthetic_bytes=pressure,candidates=candidates,pareto_routes=frontier,fastest_observed_fitting=choices,same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_QUERY_PARETO_BUDGET",rows=rows,trials=3,python_traced_allocations_only=True,external_device_capacity=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
