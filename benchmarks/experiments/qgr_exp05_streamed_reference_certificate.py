#!/usr/bin/env python3
"""Bounded paired packed-reference and QGR2 wire file consumption."""
import hashlib,json,math,struct,tempfile,tracemalloc
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec,H as WH,G as WG
from qgr_exp05_packed_reference_codec import encode_ref,packed_route,H,R,STRICT
def stream(ref,refpin,wire,wirepin,n,idx,bits):
    hr=hashlib.sha256();hw=hashlib.sha256();maxread=0
    with ref.open("rb") as rf,wire.open("rb") as wf:
        def read(f,h,count):
            nonlocal maxread
            maxread=max(maxread,count);raw=f.read(count)
            if len(raw)!=count:raise ValueError("truncated")
            h.update(raw);return raw
        try:
            if H.unpack(read(rf,hr,H.size))!=(b"R161",n):return None
            if WH.unpack(read(wf,hw,WH.size))!=(b"QGR2",n,64,bits,64,(n+63)//64):return None
            left=right=el=er=F(0);saved={};wanted=set(idx);limit=2**(bits-1)-1
            for start in range(0,n,64):
                count=min(64,n-start)
                if WG.unpack(read(wf,hw,WG.size))!=(start,count):return None
                sf=struct.unpack("<d",read(wf,hw,8))[0]
                if not math.isfinite(sf) or sf<0 or (sf==0 and math.copysign(1,sf)<0):return None
                scale=F.from_float(sf)
                for j in range(start,start+count):
                    a,b=R.unpack(read(rf,hr,R.size))
                    if b==0 or math.gcd(a,b)!=1:return None
                    ref_value=F(a,b);q=F(0)
                    if sf:
                        code=int.from_bytes(read(wf,hw,bits//8),"little",signed=True)
                        if abs(code)>limit:return None
                        q=scale*code
                    e=q-ref_value
                    left+=(j+1)*q;right+=(n-j)*q;el+=(j+1)*e;er+=(n-j)*e
                    if j in wanted:saved[j]=(left,right,el,er)
            if rf.read(1) or wf.read(1) or hr.hexdigest()!=refpin or hw.hexdigest()!=wirepin:return None
        except (ValueError,OverflowError,struct.error):return None
    result=[];cert=[]
    for i in idx:
        a,b,c,d=saved[i]
        v=((n-i)*a+(i+1)*(right-b))/(n+1);e=((n-i)*c+(i+1)*(er-d))/(n+1)
        x=float(v);result.append(x);cert.append(abs(e)+abs(F.from_float(x)-v)<=STRICT)
    return (result,tuple(cert)),maxread,len(saved)
def measure(fn):
    tracemalloc.start()
    try:out=fn();_,peak=tracemalloc.get_traced_memory()
    finally:tracemalloc.stop()
    return out,peak
def packet():
    rows=[]
    for shape in PINS:
        b,_,idx,_=inputs(shape);n=len(b);raw=encode_ref(b);rp=hashlib.sha256(raw).hexdigest()
        for bits in (32,56):
            w=codec(b,64,bits,64);wp=hashlib.sha256(w).hexdigest()
            with tempfile.TemporaryDirectory() as tmp:
                ref=Path(tmp)/"r";wire=Path(tmp)/"w";ref.write_bytes(raw);wire.write_bytes(w)
                old,op=measure(lambda:packed_route(ref,rp,w,wp,n,idx,bits))
                cur,cp=measure(lambda:stream(ref,rp,wire,wp,n,idx,bits));assert cur and cur[0]==old
                ref.write_bytes(raw[:-1]);assert stream(ref,rp,wire,wp,n,idx,bits) is None
                ref.write_bytes(raw);wire.write_bytes(w+b"x");assert stream(ref,rp,wire,wp,n,idx,bits) is None
                wire.write_bytes(w);bad=raw[:H.size]+R.pack(2,2)+raw[H.size+R.size:];ref.write_bytes(bad)
                assert stream(ref,hashlib.sha256(bad).hexdigest(),wire,wp,n,idx,bits) is None
                rows.append(dict(shape=shape,bits=bits,reference_bytes=len(raw),wire_bytes=len(w),certified=sum(old[1]),same_selected_output=True,largest_parser_read=cur[1],saved_moment_sets=cur[2],packed_route_traced_peak=op,streamed_route_traced_peak=cp,adverse_rejected=3))
    return dict(evidence_class="ACTUAL_HOST_STREAMED_REFERENCE_CERTIFICATE",rows=rows,fixture_buffers_retained_outside_trace=True,physical_memory_peak=None,fixture_generated_pins=True,full_inverse_certified=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
