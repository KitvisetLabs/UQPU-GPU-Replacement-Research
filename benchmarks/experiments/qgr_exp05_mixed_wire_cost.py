#!/usr/bin/env python3
"""Mixed sparsity controls and measured host wire preparation; not quantum oracle."""
import json,time,hashlib,statistics
from fractions import Fraction as F
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
from qgr_exp05_sparse_group_wire import codec,decode
def timed(fn):
    times=[]
    for _ in range(3):
        start=time.perf_counter_ns();result=fn();times.append(time.perf_counter_ns()-start)
    return result,statistics.median(times)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F(0)]*n
            for i in range(n):
                if shape=="dense-alternating" or n//4<=i<n//2:
                    b[i]=F((-1)**i*(1+i%7),997)
            x=green(b);assert apply(x)==b
            for group in (16,64,n):
                for bits in (8,32,56):
                    w,enc=timed(lambda:codec(b,group,bits,64))
                    digest,sha=timed(lambda:hashlib.sha256(w).digest())
                    q,dec=timed(lambda:decode(w,n,group,bits,64))
                    y,solve=timed(lambda:green(q));assert apply(y)==q
                    r=inf(sub(q,b));e=inf(sub(y,x));assert e<=max(F((i+1)*(n-i),2) for i in range(n))*r
                    rows.append(dict(n=n,shape=shape,group=group,code_bits=bits,strict_joint_1e12=max(r,e)<=F(1,10**12),forward_inf=float(e),residual_inf=float(r),wire_bytes=len(w),wire_plus_digest_bytes=len(w)+len(digest),encode_median_ns=enc,sha256_median_ns=sha,decode_median_ns=dec,exact_solve_median_ns=solve))
    assert any(not x["strict_joint_1e12"] for x in rows)
    # A digest of the original bytes is needed, not merely recomputing a digest of the input.
    _,b0=(None,[F(1,997)]*512);w=codec(b0,64,56,64);d=hashlib.sha256(w).digest()
    altered=w[:-1]+bytes([w[-1]^1]);assert hashlib.sha256(altered).digest()!=d
    return dict(evidence_class="ACTUAL_HOST_MIXED_WIRE_PREPARATION",rows=rows,trials=3,digest_tamper_rejected=True,quantum_oracle_cost=None,qpu_runs=0,strict_inverse_gate_relaxed=False,frozen_b_e1_changed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
