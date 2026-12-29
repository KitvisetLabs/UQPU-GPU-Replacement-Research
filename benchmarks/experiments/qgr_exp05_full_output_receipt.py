#!/usr/bin/env python3
"""Actual serialized output and accepted task receipt; scalar is not full-vector."""
import json,struct,hashlib,time
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import manifest,tag,checked
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
def receipt(data,n,scope):
    return json.dumps({"scope":scope,"n":n,"dtype":"binary64-le","sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)},sort_keys=True,separators=(",",":")).encode()
def verify(data,record,n,scope):
    return record==receipt(data,n,scope) and len(data)==8*(n if scope=="full-vector" else 1)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];x=green(b)
            for g in (64,n):
                for bits in (32,56):
                    w=codec(b,g,bits,64);m=manifest(w,n,g,bits,shape);t=tag(m);cap=len(w)+len(m)+len(t)
                    status,q=checked(w,m,t,n,g,bits,shape,cap);assert status=="loaded"
                    y=green(q);start=time.perf_counter_ns();data=struct.pack("<"+"d"*n,*map(float,y));rec=receipt(data,n,"full-vector")
                    assert verify(data,rec,n,"full-vector")
                    z=[F.from_float(v) for v in struct.unpack("<"+"d"*n,data)]
                    elapsed=time.perf_counter_ns()-start
                    r=inf(sub(apply(z),b));e=inf(sub(z,x));passed=max(r,e)<=F(1,10**12)
                    scalar=data[:8];srec=receipt(scalar,n,"scalar-first")
                    assert verify(scalar,srec,n,"scalar-first") and not verify(scalar,srec,n,"full-vector")
                    bad=data[:-1]+bytes([data[-1]^1]);assert not verify(bad,rec,n,"full-vector")
                    rows.append(dict(n=n,shape=shape,group=g,bits=bits,input_envelope_bytes=cap,output_bytes=len(data),output_receipt_bytes=len(rec),complete_exchange_bytes=cap+len(data)+len(rec),scalar_output_with_receipt=len(scalar)+len(srec),serialized_joint_1e12=passed,scalar_first_1e12=abs(z[0]-x[0])<=F(1,10**12),forward_inf=float(e),residual_inf=float(r),output_pack_verify_median_not_claimed_ns=elapsed))
    assert any(not r["serialized_joint_1e12"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_FULL_OUTPUT_RECEIPT",rows=rows,receipt_external_trust_not_claimed=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
