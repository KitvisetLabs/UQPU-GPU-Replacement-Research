#!/usr/bin/env python3
"""Actual alternating paired stream/prefix repetitions with observed robust cap."""
import json,time,statistics,tracemalloc,struct
from fractions import Fraction as F
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_multiquery_budget import manifest
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];reference=green(b);w=codec(b,64,56,64);idx=[j*n//16 for j in range(16)];m=manifest(w,n,shape,idx);t=tag(m)
        fns={"stream":lambda:execute_stream(w,m,t,n,shape,idx),"prefix":lambda:execute(w,m,t,n,shape,idx,"prefix")}
        for pressure in (0,262144):
            times={k:[] for k in fns};peaks={k:[] for k in fns};deltas=[];expected=None
            for rep in range(7):
                order=("stream","prefix") if rep%2==0 else ("prefix","stream")
                for name in order:
                    retained=bytearray(pressure);start=time.perf_counter_ns();result=fns[name]();times[name].append(time.perf_counter_ns()-start);del retained
                    if expected is None:expected=result
                    assert result==expected
                deltas.append(times["stream"][-1]-times["prefix"][-1])
            for rep in range(3):
                for name in (("stream","prefix") if rep%2==0 else ("prefix","stream")):
                    tracemalloc.start()
                    try:
                        retained=bytearray(pressure);result=fns[name]();_,peak=tracemalloc.get_traced_memory();assert result==expected
                    finally:tracemalloc.stop();del retained
                    peaks[name].append(peak)
            err=max(abs(F.from_float(x)-reference[j]) for x,j in zip(struct.unpack("<"+"d"*16,expected[0]),idx));assert err<=F(1,10**12)
            choices={}
            for cap in (131072,524288):
                fit=[k for k in fns if max(peaks[k])<=cap]
                choices[str(cap)]=min(fit,key=lambda k:max(times[k])) if fit else None
            rows.append(dict(shape=shape,retained_synthetic_bytes=pressure,times_ns=times,traced_peaks_bytes=peaks,paired_stream_minus_prefix_ns=deltas,median_delta_ns=statistics.median(deltas),stream_faster_count=sum(x<0 for x in deltas),worst_observed_fitting=choices,strict_scalar_error=float(err),same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_PAIRED_ROUTE_UNCERTAINTY",rows=rows,paired_trials=7,trace_trials=3,confidence_interval_claimed=False,python_traced_only=True,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
