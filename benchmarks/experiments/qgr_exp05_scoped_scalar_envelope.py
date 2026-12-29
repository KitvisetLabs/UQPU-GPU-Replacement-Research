#!/usr/bin/env python3
"""Independent scalar task envelope and scoped output receipt, synthetic trust."""
import json,struct,hashlib,hmac
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_authenticated_task_budget import tag,manifest
from qgr_exp05_manufactured_exact_bound import green
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def req(w,n,g,bits,shape,index):
    return canon(dict(task="scalar-coordinate",n=n,group=g,bits=bits,scale=64,shape=shape,index=index,sha256=hashlib.sha256(w).hexdigest()))
def row(b,j):
    n=len(b);return sum(F((min(i,j)+1)*(n-max(i,j)),n+1)*v for i,v in enumerate(b))
def response(data,m):
    return canon(dict(task="scalar-coordinate",request_sha256=hashlib.sha256(m).hexdigest(),dtype="binary64-le",bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
def load(w,m,t,n,g,bits,shape,j,cap):
    if type(cap)is not int or cap<len(w)+len(m)+len(t):return None
    if not hmac.compare_digest(tag(m),t) or m!=req(w,n,g,bits,shape,j):return None
    return decode(w,n,g,bits,64)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)];x=green(b)
            for bits in (32,56):
                w=codec(b,64,bits,64)
                for j in (0,n//2):
                    m=req(w,n,64,bits,shape,j);t=tag(m);cap=len(w)+len(m)+len(t)
                    q=load(w,m,t,n,64,bits,shape,j,cap);assert q is not None and row(b,j)==x[j]
                    y=row(q,j);assert y==green(q)[j]
                    data=struct.pack("<d",float(y));rr=response(data,m);rt=tag(rr)
                    assert hmac.compare_digest(tag(rr),rt) and rr==response(data,m)
                    assert rr!=response(data,req(w,n,64,bits,shape,(j+1)%n))
                    other=manifest(w,n,64,bits,shape)
                    assert load(w,other,tag(other),n,64,bits,shape,j,len(w)+len(other)+32) is None
                    assert load(w,m,t,n,64,bits,shape,(j+1)%n,cap) is None
                    assert load(w,m,t,n,64,bits,shape,j,cap-1) is None
                    assert load(w,m,t,n,64,bits,shape,j,None) is None
                    err=abs(F.from_float(struct.unpack("<d",data)[0])-x[j])
                    rows.append(dict(n=n,shape=shape,bits=bits,index=j,input_bytes=cap,output_and_receipt_bytes=len(data)+len(rr)+len(rt),exchange_bytes=cap+len(data)+len(rr)+len(rt),scalar_error=float(err),scalar_pass_1e12=err<=F(1,10**12)))
    return dict(evidence_class="ACTUAL_HOST_SCOPED_SCALAR_ENVELOPE",rows=rows,public_fixture_key=True,production_auth=False,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
