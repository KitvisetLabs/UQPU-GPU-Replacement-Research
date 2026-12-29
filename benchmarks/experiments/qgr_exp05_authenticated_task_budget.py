#!/usr/bin/env python3
"""Actual authenticated synthetic mixed-shape task envelope and exact acceptance."""
import json,time,hmac,hashlib
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
KEY=b"public-test-key-only"
def manifest(w,n,g,bits,shape):
    return json.dumps({"version":1,"n":n,"group":g,"bits":bits,"scale":64,"shape":shape,"task":"full-vector","sha256":hashlib.sha256(w).hexdigest()},sort_keys=True,separators=(",",":")).encode()
def tag(m):return hmac.digest(KEY,m,"sha256")
def checked(w,m,t,n,g,bits,shape,cap):
    if type(cap)is not int or cap<len(w)+len(m)+len(t):return "blocked-cap",None
    if not hmac.compare_digest(tag(m),t) or m!=manifest(w,n,g,bits,shape):return "blocked-envelope",None
    return "loaded",decode(w,n,g,bits,64)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];x=green(b)
            for g in (64,n):
                for bits in (32,56):
                    w=codec(b,g,bits,64);m=manifest(w,n,g,bits,shape);t=tag(m);cap=len(w)+len(m)+len(t)
                    start=time.perf_counter_ns();status,q=checked(w,m,t,n,g,bits,shape,cap);load_ns=time.perf_counter_ns()-start
                    assert status=="loaded"
                    y=green(q);assert apply(y)==q
                    r=inf(sub(q,b));e=inf(sub(y,x));passed=max(r,e)<=F(1,10**12)
                    rows.append(dict(n=n,shape=shape,group=g,bits=bits,wire_bytes=len(w),manifest_bytes=len(m),tag_bytes=len(t),required_bytes=cap,load_ns=load_ns,strict_joint_1e12=passed))
                    assert checked(w,m,t,n,g,bits,shape,cap-1)[0]=="blocked-cap"
                    assert checked(w,m,t,n,g,bits,shape,None)[0]=="blocked-cap"
                    assert checked(w,m,t,n,g,bits,"wrong",cap)[0]=="blocked-envelope"
                    bad=w[:-1]+bytes([w[-1]^1]);assert checked(bad,m,t,n,g,bits,shape,cap)[0]=="blocked-envelope"
    assert any(not x["strict_joint_1e12"] for x in rows)
    return dict(evidence_class="ACTUAL_HOST_AUTHENTICATED_TASK_BUDGET",rows=rows,adverse_cases_per_row=4,public_fixture_key=True,production_authentication=False,quantum_oracle_cost=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
