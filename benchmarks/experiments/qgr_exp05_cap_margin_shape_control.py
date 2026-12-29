#!/usr/bin/env python3
"""Separate synthetic shape transfer counterexample for fixed cap calibration."""
import json,tracemalloc,struct
from fractions import Fraction as F
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_end_to_end_query_routes import execute
from qgr_exp05_multiquery_budget import manifest,measure
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
def packet():
    rows=[]
    for shape in ("mixed-half","dense-nonperiodic"):
        n=1024;b=[F((-1)**i*(1+(i*13)%17),1009) if shape=="dense-nonperiodic" or n//8<=i<5*n//8 else F(0) for i in range(n)]
        ref=green(b);w=codec(b,64,56,64);idx=[j*n//16 for j in range(16)];m=manifest(w,n,shape,idx);t=tag(m)
        for pressure in (0,262144):
            expected=None;routes={}
            for name in ("stream","prefix"):
                fn=(lambda:execute_stream(w,m,t,n,shape,idx)) if name=="stream" else (lambda:execute(w,m,t,n,shape,idx,"prefix"))
                retained=bytearray(pressure);result,elapsed=measure(fn);del retained
                if expected is None:expected=result
                assert result==expected
                tracemalloc.start()
                try:retained=bytearray(pressure);again=fn();_,peak=tracemalloc.get_traced_memory();assert again==expected
                finally:tracemalloc.stop();del retained
                routes[name]=dict(joint_median_ns=elapsed,traced_peak_bytes=peak)
            err=max(abs(F.from_float(x)-ref[j]) for x,j in zip(struct.unpack("<"+"d"*16,expected[0]),idx));assert err<=F(1,10**12)
            # Existing calibration scopes do not include these shapes; no pre-admission.
            rows.append(dict(shape=shape,retained_synthetic_bytes=pressure,routes=routes,calibration_scope_match=False,advance_admission=False,post_run_fitting_131072=[k for k,v in routes.items() if v["traced_peak_bytes"]<=131072],strict_scalar_error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_CAP_MARGIN_SHAPE_CONTROL",rows=rows,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
