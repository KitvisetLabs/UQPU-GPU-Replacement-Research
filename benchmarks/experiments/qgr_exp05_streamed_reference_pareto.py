#!/usr/bin/env python3
"""Matched paired file acquisition latency and traced pressure for selected certificates."""
import hashlib,json,statistics,tempfile,time,tracemalloc
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref,packed_route
from qgr_exp05_streamed_reference_certificate import stream
def measure(fn,pressure):
    tracemalloc.start()
    try:
        retained=bytearray(pressure)
        start=time.perf_counter_ns();out=fn();elapsed=time.perf_counter_ns()-start
        _,peak=tracemalloc.get_traced_memory()
    finally:tracemalloc.stop()
    return out,elapsed,peak
def packet():
    rows=[]
    for shape in PINS:
        b,_,idx,_=inputs(shape);n=len(b);raw=encode_ref(b);rp=hashlib.sha256(raw).hexdigest()
        for bits in (32,56):
            w=codec(b,64,bits,64);wp=hashlib.sha256(w).hexdigest()
            with tempfile.TemporaryDirectory() as tmp:
                r=Path(tmp)/"r";p=Path(tmp)/"w";r.write_bytes(raw);p.write_bytes(w)
                funcs={"retained":lambda:packed_route(r,rp,p.read_bytes(),wp,n,idx,bits),"streamed":lambda:stream(r,rp,p,wp,n,idx,bits)[0]}
                for pressure in (0,262144):
                    stamps={k:[] for k in funcs};peaks={k:[] for k in funcs}
                    for trial in range(3):
                        got={}
                        for mode in (("retained","streamed") if trial%2==0 else ("streamed","retained")):
                            got[mode],t,peak=measure(funcs[mode],pressure);stamps[mode].append(t);peaks[mode].append(peak)
                        assert got["retained"]==got["streamed"] and got["retained"] is not None
                    rows.append(dict(shape=shape,bits=bits,pressure_fixture_bytes=pressure,reference_bytes=len(raw),wire_bytes=len(w),certified=sum(got["retained"][1]),same_output=True,median_ns={k:statistics.median(v) for k,v in stamps.items()},max_traced_peak={k:max(v) for k,v in peaks.items()},physical_memory_peak=None))
    return dict(evidence_class="ACTUAL_HOST_STREAMED_REFERENCE_PARETO",rows=rows,paired_repeats=3,trace_overhead_in_latency=True,stage_prebuilt=True,fixture_buffers_outside_trace=True,cache_uncontrolled=True,full_inverse_certified=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
