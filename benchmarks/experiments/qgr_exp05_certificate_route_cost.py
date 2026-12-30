#!/usr/bin/env python3
"""Matched certificate route including trusted fixture reference-byte acquisition."""
import hashlib,json,statistics,tempfile,time
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,sub
from qgr_exp05_signed_moment_certificate import selected_moments
STRICT=F(1,10**12)
def reference_read(path,pin,n):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=pin:return None
    b=list(map(F,json.loads(raw)))
    if len(b)!=n:return None
    return b
def route(path,pin,w,wire_pin,n,indices,bits,method):
    b=reference_read(path,pin,n)
    if b is None or hashlib.sha256(w).hexdigest()!=wire_pin:return None
    q=decode(w,n,64,bits,64)
    if method=="full":
        baseline=green(b);decoded=green(q);values=[decoded[i] for i in indices];err=[decoded[i]-baseline[i] for i in indices]
    else:
        values=selected_moments(q,indices);err=selected_moments(sub(q,b),indices)
    rounded=list(map(float,values))
    bounds=[abs(e)+abs(F.from_float(r)-v) for e,r,v in zip(err,rounded,values)]
    return rounded,tuple(v<=STRICT for v in bounds)
def packet():
    rows=[]
    for shape in PINS:
        b,_,indices,_=inputs(shape);n=len(b);raw=json.dumps(list(map(str,b)),separators=(",",":")).encode();pin=hashlib.sha256(raw).hexdigest()
        for bits in (32,56):
            w=codec(b,64,bits,64);wire_pin=hashlib.sha256(w).hexdigest()
            with tempfile.TemporaryDirectory() as tmp:
                path=Path(tmp)/"reference.json";path.write_bytes(raw);elapsed={"full":[],"selected":[]};outputs={}
                for trial in range(5):
                    for method in (("full","selected") if trial%2==0 else ("selected","full")):
                        t=time.perf_counter_ns();outputs[method]=route(path,pin,w,wire_pin,n,indices,bits,method);elapsed[method].append(time.perf_counter_ns()-t)
                    assert outputs["full"]==outputs["selected"] and outputs["full"] is not None
                path.write_bytes(raw+b" ");assert route(path,pin,w,wire_pin,n,indices,bits,"selected") is None
                path.write_bytes(raw);assert route(path,pin,w+b"x",wire_pin,n,indices,bits,"selected") is None
                rows.append(dict(shape=shape,bits=bits,reference_bytes=len(raw),wire_bytes=len(w),coordinates=len(indices),certified=sum(outputs["full"][1]),full_median_ns=statistics.median(elapsed["full"]),selected_median_ns=statistics.median(elapsed["selected"]),matched_output=True,reference_tamper_denied=True,wire_tamper_denied=True))
    return dict(evidence_class="ACTUAL_HOST_CERTIFICATE_ROUTE_COST",rows=rows,trials=5,reference_and_wire_pins_fixture_generated=True,cache_uncontrolled=True,full_inverse_certified=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
