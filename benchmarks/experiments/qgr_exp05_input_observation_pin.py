#!/usr/bin/env python3
"""Publish observed exact wire and manifest digest with scoped diagnostic repeat."""
import hashlib,json,struct,tracemalloc
from fractions import Fraction as F
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_multiquery_budget import manifest
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
from qgr_exp05_scoped_cap_admission import FROZEN
def inputs(shape):
    n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)]
    w=codec(b,64,56,64);idx=[j*n//16 for j in range(16)];m=manifest(w,n,shape,idx)
    return b,w,idx,m
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        b,w,idx,m=inputs(shape);ref=green(b);t=tag(m)
        for pressure in (0,262144):
            peaks=[]
            for _ in range(3):
                tracemalloc.start()
                try:retained=bytearray(pressure);out=execute_stream(w,m,t,1024,shape,idx);_,peak=tracemalloc.get_traced_memory()
                finally:tracemalloc.stop();del retained
                peaks.append(peak)
            err=max(abs(F.from_float(x)-ref[j]) for x,j in zip(struct.unpack("<"+"d"*16,out[0]),idx));assert err<=F(1,10**12)
            rows.append(dict(shape=shape,n=1024,indices=idx,retained_synthetic_bytes=pressure,wire_sha256=hashlib.sha256(w).hexdigest(),manifest_sha256=hashlib.sha256(m).hexdigest(),wire_bytes=len(w),diagnostic_ceiling=FROZEN[(shape,pressure)]+8192,observed_traced_peaks=peaks,strict_error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_INPUT_OBSERVATION_PIN",rows=rows,physical_enforcement=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
