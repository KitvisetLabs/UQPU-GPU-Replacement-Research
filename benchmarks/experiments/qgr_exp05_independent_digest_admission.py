#!/usr/bin/env python3
"""Use separately observed prior-run digest pins, not self-derived admission."""
import hashlib,json,struct,tracemalloc
from fractions import Fraction as F
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
from qgr_exp05_scoped_cap_admission import FROZEN
PINS={"mixed-quarter":["1eaf3b66f7c67f41ff7a8718d6dbbdc2cca6ab57a308952bde09e6af66ad2d22","c20656155ac01e52448ad3c1db0ecaf0ce47da585a4b2aa3658c8b4f862c0dbf"],"dense-alternating":["7c67811d95b8cb695090ffe02ff7ab4a8ced5b5ce70f0d23e3b34067574a8e0a","b1242ae14c12ed900b6582b36c54c0bd1783125da60181bc5b8fbb1868c2cc56"]}
def gate(shape,w,m,pressure,cap):
    if shape not in PINS or (shape,pressure) not in FROZEN or type(cap)is not int or cap<FROZEN[(shape,pressure)]+8192:return False
    return [hashlib.sha256(w).hexdigest(),hashlib.sha256(m).hexdigest()]==PINS[shape]
def packet():
    rows=[]
    for shape in PINS:
        b,w,idx,m=inputs(shape);ref=green(b);t=tag(m)
        for pressure in (0,262144):
            cap=FROZEN[(shape,pressure)]+8192
            assert gate(shape,w,m,pressure,cap)
            assert not gate(shape,w[:-1]+bytes([w[-1]^1]),m,pressure,cap)
            assert not gate(shape,w,m+b" ",pressure,cap)
            assert not gate(shape,w,m,pressure,cap-1)
            assert not gate(shape,w,m,pressure,None)
            assert not gate(shape,w,m,pressure+1,cap)
            peaks=[]
            for _ in range(3):
                tracemalloc.start()
                try:retained=bytearray(pressure);out=execute_stream(w,m,t,1024,shape,idx);_,peak=tracemalloc.get_traced_memory()
                finally:tracemalloc.stop();del retained
                peaks.append(peak)
            err=max(abs(F.from_float(x)-ref[j]) for x,j in zip(struct.unpack("<"+"d"*16,out[0]),idx));assert err<=F(1,10**12)
            rows.append(dict(shape=shape,retained_synthetic_bytes=pressure,actual_wire_sha256=hashlib.sha256(w).hexdigest(),actual_manifest_sha256=hashlib.sha256(m).hexdigest(),pinned_digest_match=True,diagnostic_ceiling=cap,observed_peaks=peaks,within_ceiling=max(peaks)<=cap,strict_error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_INDEPENDENT_DIGEST_ADMISSION",rows=rows,prior_observation_run=52571814348,negative_control_count=20,external_authority=False,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
