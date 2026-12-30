#!/usr/bin/env python3
"""Fixed fixture-scope packed rational reference vs original JSON route."""
import hashlib,json,math,statistics,struct,tempfile,time
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import sub
from qgr_exp05_signed_moment_certificate import selected_moments
from qgr_exp05_certificate_route_cost import route,STRICT
H=struct.Struct("<4sI");R=struct.Struct("<hH")
def encode_ref(b):
    return H.pack(b"R161",len(b))+b"".join(R.pack(v.numerator,v.denominator) for v in b)
def decode_ref(path,pin,n):
    if path.stat().st_size!=H.size+n*R.size:return None
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=pin or H.unpack_from(raw)!=(b"R161",n):return None
    out=[]
    for p,q in R.iter_unpack(raw[H.size:]):
        if q==0 or math.gcd(p,q)!=1:return None
        out.append(F(p,q))
    return out
def packed_route(path,pin,w,wire_pin,n,idx,bits):
    b=decode_ref(path,pin,n)
    if b is None or hashlib.sha256(w).hexdigest()!=wire_pin:return None
    q=decode(w,n,64,bits,64);v=selected_moments(q,idx);e=selected_moments(sub(q,b),idx)
    rounded=list(map(float,v));bounds=[abs(a)+abs(F.from_float(f)-x) for a,f,x in zip(e,rounded,v)]
    return rounded,tuple(x<=STRICT for x in bounds)
def packet():
    rows=[]
    for shape in PINS:
        b,_,idx,_=inputs(shape);n=len(b);raw=json.dumps(list(map(str,b)),separators=(",",":")).encode();pack=encode_ref(b)
        pin=hashlib.sha256(raw).hexdigest();ppin=hashlib.sha256(pack).hexdigest()
        for bits in (32,56):
            w=codec(b,64,bits,64);wpin=hashlib.sha256(w).hexdigest()
            with tempfile.TemporaryDirectory() as tmp:
                txt=Path(tmp)/"ref.json";p=Path(tmp)/"ref.bin";txt.write_bytes(raw);p.write_bytes(pack)
                jtimes=[];ptimes=[]
                for _ in range(5):
                    t=time.perf_counter_ns();a=route(txt,pin,w,wpin,n,idx,bits,"selected");jtimes.append(time.perf_counter_ns()-t)
                    t=time.perf_counter_ns();c=packed_route(p,ppin,w,wpin,n,idx,bits);ptimes.append(time.perf_counter_ns()-t)
                    assert a==c and a is not None
                for name,altered in (("truncated",pack[:-1]),("zero-denominator",pack[:H.size]+R.pack(1,0)+pack[H.size+R.size:]),("noncanonical",pack[:H.size]+R.pack(2,2)+pack[H.size+R.size:])):
                    p.write_bytes(altered);assert decode_ref(p,hashlib.sha256(altered).hexdigest(),n) is None,name
                p.write_bytes(pack+b"x");assert packed_route(p,ppin,w,wpin,n,idx,bits) is None
                rows.append(dict(shape=shape,bits=bits,json_reference_bytes=len(raw),packed_reference_bytes=len(pack),wire_bytes=len(w),certified=sum(a[1]),same_selected_output=True,json_median_ns=statistics.median(jtimes),packed_median_ns=statistics.median(ptimes),malformed_even_with_matching_digest_denied=True))
    try:encode_ref([F(32768)])
    except struct.error:overflow=True
    else:raise AssertionError("unbounded numerator")
    return dict(evidence_class="ACTUAL_HOST_PACKED_REFERENCE_CODEC",rows=rows,overflow_denied=overflow,fixture_generated_pins=True,parser_retains_full_reference=True,cache_uncontrolled=True,full_inverse_certified=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
