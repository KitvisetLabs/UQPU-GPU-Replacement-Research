#!/usr/bin/env python3
"""Predeclared scoped diagnostic admission with controlled actual repeats."""
import json,hashlib,struct,tracemalloc
from fractions import Fraction as F
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_multiquery_budget import manifest
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
# Diagnostic ceiling = frozen R28 peak + 8192 margin; never physical enforcement.
FROZEN={("mixed-quarter",0):46158,("mixed-quarter",262144):308303,("dense-alternating",0):147562,("dense-alternating",262144):409307}
def admitted(spec,n,shape,pressure,idx,w,cap):
    if type(cap)is not int or cap<spec["diagnostic_ceiling"]:return False
    return (n,shape,pressure,tuple(idx),hashlib.sha256(w).hexdigest())==spec["scope"]
def packet():
    rows=[];neg=[]
    for shape in ("mixed-quarter","dense-alternating"):
        n=1024;b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];ref=green(b);w=codec(b,64,56,64);idx=[j*n//16 for j in range(16)];m=manifest(w,n,shape,idx);t=tag(m)
        for pressure in (0,262144):
            limit=FROZEN[(shape,pressure)]+8192
            spec={"scope":(n,shape,pressure,tuple(idx),hashlib.sha256(w).hexdigest()),"diagnostic_ceiling":limit}
            assert admitted(spec,n,shape,pressure,idx,w,limit)
            for name,args in (("unknown-cap",(n,shape,pressure,idx,w,None)),("short-cap",(n,shape,pressure,idx,w,limit-1)),("changed-shape",(n,"lookalike",pressure,idx,w,limit)),("changed-pressure",(n,shape,pressure+1,idx,w,limit)),("changed-index",(n,shape,pressure,list(reversed(idx)),w,limit)),("changed-bytes",(n,shape,pressure,idx,w[:-1]+bytes([w[-1]^1]),limit))):
                assert not admitted(spec,*args);neg.append(name)
            peaks=[]
            for _ in range(3):
                tracemalloc.start()
                try:retained=bytearray(pressure);result=execute_stream(w,m,t,n,shape,idx);_,peak=tracemalloc.get_traced_memory()
                finally:tracemalloc.stop();del retained
                peaks.append(peak)
            err=max(abs(F.from_float(x)-ref[j]) for x,j in zip(struct.unpack("<"+"d"*16,result[0]),idx));assert err<=F(1,10**12)
            rows.append(dict(shape=shape,retained_synthetic_bytes=pressure,calibration_peak=FROZEN[(shape,pressure)],predeclared_diagnostic_ceiling=limit,observed_traced_peaks=peaks,observed_within_ceiling=max(peaks)<=limit,reference_error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_SCOPED_CAP_ADMISSION",rows=rows,negative_control_count=len(neg),calibration_source="501e341613a5cc347f49c7b771cdd9e2ccb12d3a",physical_enforcement=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
