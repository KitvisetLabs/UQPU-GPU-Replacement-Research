#!/usr/bin/env python3
"""Independent repetition of prior fixed diagnostic choices, not canonical heldout."""
import json,tracemalloc,time,statistics,struct
from fractions import Fraction as F
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_multiquery_budget import manifest
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
# Frozen choices from exact R28 calibration; no new run is used to choose them.
CAL={("mixed-quarter",0):{"131072":"stream","524288":"prefix"},("mixed-quarter",262144):{"131072":None,"524288":"stream"},("dense-alternating",0):{"131072":None,"524288":"prefix"},("dense-alternating",262144):{"131072":None,"524288":"stream"}}
PEAK={("mixed-quarter",0):{"stream":46158,"prefix":273382},("mixed-quarter",262144):{"stream":308303,"prefix":535527},("dense-alternating",0):{"stream":147562,"prefix":436518},("dense-alternating",262144):{"stream":409307,"prefix":698551}}
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];reference=green(b);w=codec(b,64,56,64);idx=[j*n//16 for j in range(16)];m=manifest(w,n,shape,idx);t=tag(m)
        fns={"stream":lambda:execute_stream(w,m,t,n,shape,idx),"prefix":lambda:execute(w,m,t,n,shape,idx,"prefix")}
        for pressure in (0,262144):
            times={k:[] for k in fns};peaks={k:[] for k in fns};expected=None
            for rep in range(5):
                for name in (("prefix","stream") if rep%2==0 else ("stream","prefix")):
                    retained=bytearray(pressure);start=time.perf_counter_ns();result=fns[name]();times[name].append(time.perf_counter_ns()-start);del retained
                    if expected is None:expected=result
                    assert result==expected
            for rep in range(3):
                for name in fns:
                    tracemalloc.start()
                    try:retained=bytearray(pressure);result=fns[name]();_,peak=tracemalloc.get_traced_memory();assert result==expected
                    finally:tracemalloc.stop();del retained
                    peaks[name].append(peak)
            err=max(abs(F.from_float(x)-reference[j]) for x,j in zip(struct.unpack("<"+"d"*16,expected[0]),idx));assert err<=F(1,10**12)
            check={}
            for cap,chosen in CAL[(shape,pressure)].items():
                fitting=[k for k in fns if max(peaks[k])<=int(cap)]
                observed=min(fitting,key=lambda k:max(times[k])) if fitting else None
                check[cap]=dict(frozen_choice=chosen,observed_choice=observed,chosen_fits=chosen is None or chosen in fitting,agreement=chosen==observed)
            rows.append(dict(shape=shape,retained_synthetic_bytes=pressure,calibration_max_peak=PEAK[(shape,pressure)],repetition_peaks=peaks,max_times_ns={k:max(v) for k,v in times.items()},choices=check,strict_scalar_error=float(err),same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_CAP_CHOICE_REPLICATION",rows=rows,calibration_source="501e341613a5cc347f49c7b771cdd9e2ccb12d3a",canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
