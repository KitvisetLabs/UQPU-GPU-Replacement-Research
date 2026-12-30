#!/usr/bin/env python3
"""Matched untraced two-pass vs batch16 staged receipt and observed fixture pins."""
import hashlib,json,statistics,tempfile,time,tracemalloc
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref,packed_route
from qgr_exp05_batched_reference_receipt import batch,bytes_output
from qgr_exp05_two_pass_reference_receipt import run
from qgr_exp05_untraced_reference_tradeoff import PRESSURE,CAP
def packet():
    rows=[];n=2048;bits=56;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,bits,64);rp=hashlib.sha256(raw).hexdigest();wp=hashlib.sha256(w).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);p.write_bytes(w)
        for count in (128,512):
            idx=[i*n//count for i in range(count)];expected=bytes_output(packed_route(r,rp,w,wp,n,idx,bits));pin=hashlib.sha256(expected).hexdigest()
            funcs={"batch16":lambda:batch(r,rp,p,wp,n,idx,bits,16,o,pin),"two-pass":lambda:run(r,rp,p,wp,n,idx,bits,o,pin)}
            times={k:[] for k in funcs};peaks={}
            for i in range(3):
                for mode in (("batch16","two-pass") if i%2==0 else ("two-pass","batch16")):
                    pressure=bytearray(PRESSURE);assert not tracemalloc.is_tracing();t=time.perf_counter_ns();got=funcs[mode]();times[mode].append(time.perf_counter_ns()-t);del pressure
                    assert got and o.read_bytes()==expected;o.unlink()
            for mode in funcs:
                tracemalloc.start()
                try:
                    pressure=bytearray(PRESSURE);got=funcs[mode]();_,peak=tracemalloc.get_traced_memory();peaks[mode]=peak
                finally:tracemalloc.stop();del pressure
                assert got and o.read_bytes()==expected;o.unlink()
            rows.append(dict(selected=count,indices_sha256=hashlib.sha256(json.dumps(idx,separators=(",",":")).encode()).hexdigest(),reference_sha256=rp,wire_sha256=wp,output_sha256=pin,output_bytes=len(expected),input_bytes_read={"batch16":(len(raw)+len(w))*((count+15)//16),"two-pass":2*(len(raw)+len(w))},untraced_median_ns={k:statistics.median(v) for k,v in times.items()},traced_peak_bytes=peaks,cap_fits={k:v<=CAP for k,v in peaks.items()},same_exact_output=True))
    return dict(evidence_class="ACTUAL_HOST_TWO_PASS_PAIRED_COST",rows=rows,paired_untraced_trials=3,traced_runs_per_route=1,pressure_fixture_bytes=PRESSURE,synthetic_traced_cap_bytes=CAP,cap_enforced=False,stage_prebuilt=True,fixture_expected_output_outside_trace=True,observed_pins_for_future_independent_replication=True,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
