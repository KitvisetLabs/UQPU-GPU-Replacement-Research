#!/usr/bin/env python3
"""Separate untraced route latency from traced cap diagnostic; both actual files."""
import hashlib,json,statistics,tempfile,time,tracemalloc
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref,packed_route
from qgr_exp05_streamed_reference_certificate import stream
PRESSURE=262144;CAP=300000
def packet():
    rows=[]
    for shape in PINS:
        b,_,idx,_=inputs(shape);n=len(b);raw=encode_ref(b);rp=hashlib.sha256(raw).hexdigest()
        for bits in (32,56):
            w=codec(b,64,bits,64);wp=hashlib.sha256(w).hexdigest()
            with tempfile.TemporaryDirectory() as tmp:
                r=Path(tmp)/"r";p=Path(tmp)/"w";r.write_bytes(raw);p.write_bytes(w)
                funcs={"retained":lambda:packed_route(r,rp,p.read_bytes(),wp,n,idx,bits),"streamed":lambda:stream(r,rp,p,wp,n,idx,bits)[0]}
                elapsed={k:[] for k in funcs};peaks={k:[] for k in funcs};got={}
                for i in range(5):
                    for mode in (("retained","streamed") if i%2==0 else ("streamed","retained")):
                        assert not tracemalloc.is_tracing();pressure=bytearray(PRESSURE);t=time.perf_counter_ns();got[mode]=funcs[mode]();elapsed[mode].append(time.perf_counter_ns()-t);del pressure
                    assert got["retained"]==got["streamed"] and got["retained"] is not None
                baseline=got["retained"]
                for _ in range(3):
                    for mode in funcs:
                        tracemalloc.start()
                        try:
                            pressure=bytearray(PRESSURE);out=funcs[mode]();_,peak=tracemalloc.get_traced_memory();peaks[mode].append(peak);assert out==baseline
                        finally:tracemalloc.stop();del pressure
                choices={m:max(vals)<=CAP for m,vals in peaks.items()}
                rows.append(dict(shape=shape,bits=bits,certified=sum(baseline[1]),untraced_median_ns={k:statistics.median(v) for k,v in elapsed.items()},untraced_pairs=5,traced_max_bytes={k:max(v) for k,v in peaks.items()},diagnostic_cap_fits=choices,trace_pairs=3,same_output=True))
    return dict(evidence_class="ACTUAL_HOST_UNTRACED_REFERENCE_TRADEOFF",rows=rows,pressure_fixture_bytes=PRESSURE,synthetic_traced_cap_bytes=CAP,cap_enforced=False,physical_memory_peak=None,stage_prebuilt=True,fixture_buffers_outside_trace=True,cache_uncontrolled=True,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
