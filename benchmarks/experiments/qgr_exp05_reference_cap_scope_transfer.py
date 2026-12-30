#!/usr/bin/env python3
"""Fresh synthetic shape and selected-count transfer of old diagnostic cap."""
import hashlib,json,tempfile,tracemalloc
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref,packed_route
from qgr_exp05_streamed_reference_certificate import stream
from qgr_exp05_untraced_reference_tradeoff import PRESSURE,CAP
def measure(fn):
    tracemalloc.start()
    try:
        pressure=bytearray(PRESSURE);out=fn();_,peak=tracemalloc.get_traced_memory()
    finally:tracemalloc.stop()
    return out,peak
def packet():
    rows=[];n=2048;bits=56
    # New synthetic half-active shape; not canonical heldout or prior N=1024 fixtures.
    b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,bits,64);rp=hashlib.sha256(raw).hexdigest();wp=hashlib.sha256(w).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";r.write_bytes(raw);p.write_bytes(w)
        for count in (16,128,512):
            idx=[i*n//count for i in range(count)];peaks={"retained":[],"streamed":[]}
            for _ in range(3):
                a,ap=measure(lambda:packed_route(r,rp,p.read_bytes(),wp,n,idx,bits))
                c,cp=measure(lambda:stream(r,rp,p,wp,n,idx,bits));assert c and c[0]==a
                peaks["retained"].append(ap);peaks["streamed"].append(cp)
            rows.append(dict(scope="new-half-active",n=n,selected=count,bits=bits,reference_bytes=len(raw),wire_bytes=len(w),certified=sum(a[1]),max_traced_peak={k:max(v) for k,v in peaks.items()},diagnostic_cap_fits={k:max(v)<=CAP for k,v in peaks.items()},same_output=True,largest_parser_read=c[1],saved_moment_sets=c[2]))
    return dict(evidence_class="ACTUAL_HOST_REFERENCE_CAP_SCOPE_TRANSFER",rows=rows,pressure_fixture_bytes=PRESSURE,synthetic_traced_cap_bytes=CAP,cap_enforced=False,fixture_buffers_outside_trace=True,canonical_heldout_touched=False,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
