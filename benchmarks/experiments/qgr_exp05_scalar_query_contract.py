#!/usr/bin/env python3
"""Actual exact scalar query versus full output reference with explicit scope."""
import json,struct,time,statistics
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import manifest,tag,checked
from qgr_exp05_manufactured_exact_bound import green
from qgr_exp05_full_output_receipt import receipt,verify
def first(b):
    n=len(b);return sum(F(n-i,n+1)*v for i,v in enumerate(b))
def measure(fn):
    ts=[]
    for _ in range(3):
        start=time.perf_counter_ns();res=fn();ts.append(time.perf_counter_ns()-start)
    return res,statistics.median(ts)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];x=green(b);assert first(b)==x[0]
            for bits in (32,56):
                w=codec(b,64,bits,64);m=manifest(w,n,64,bits,shape);t=tag(m);cap=len(w)+len(m)+len(t)
                status,q=checked(w,m,t,n,64,bits,shape,cap);assert status=="loaded"
                scalar,ns=measure(lambda:first(q));full,fullns=measure(lambda:green(q));assert scalar==full[0]
                payload=struct.pack("<d",float(scalar));rec=receipt(payload,n,"scalar-first")
                assert verify(payload,rec,n,"scalar-first") and not verify(payload,rec,n,"full-vector")
                err=abs(F.from_float(struct.unpack("<d",payload)[0])-x[0])
                rows.append(dict(n=n,shape=shape,bits=bits,scalar_error=float(err),scalar_pass_1e12=err<=F(1,10**12),scalar_exact_median_ns=ns,full_exact_median_ns=fullns,scalar_exchange_bytes=cap+len(payload)+len(rec),input_scope_full_vector=True,scalar_output_scope_only=True))
    return dict(evidence_class="ACTUAL_HOST_SCALAR_QUERY_CONTRACT",rows=rows,quantum_oracle_cost=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
