#!/usr/bin/env python3
"""Actual staged weighted scan computes selected coordinates without vector."""
import hashlib,json,struct,tempfile,time,statistics
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_staged_wire_consumption import consume
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import H,G
def scan(path,n,indices,pin,expected):
    assert indices==sorted(set(indices))
    h=hashlib.sha256();total=0;left=F(0);rightprefix=F(0);saved={};wanted=set(indices)
    with path.open("rb") as f:
        def read(size):
            nonlocal total
            raw=f.read(size);total+=len(raw);h.update(raw)
            if len(raw)!=size:raise ValueError("short")
            return raw
        try:
            if H.unpack(read(H.size))!=(b"QGR2",n,64,56,64,(n+63)//64):return None
            for i in range(0,n,64):
                count=min(64,n-i)
                if G.unpack(read(G.size))!=(i,count):return None
                v=struct.unpack("<d",read(8))[0];s=F.from_float(v)
                for j in range(i,i+count):
                    q=s*int.from_bytes(read(7),"little",signed=True) if v else F(0)
                    left+=(j+1)*q;rightprefix+=(n-j)*q
                    if j in wanted:saved[j]=(left,rightprefix)
            if f.read(1) or total!=expected or h.hexdigest()!=pin:return None
        except (ValueError,OverflowError,struct.error):return None
    vals=[((n-j)*saved[j][0]+(j+1)*(rightprefix-saved[j][1]))/(n+1) for j in indices]
    return struct.pack("<"+"d"*len(vals),*map(float,vals))
def measure(fn):
    times=[]
    for _ in range(3):
        start=time.perf_counter_ns();r=fn();times.append(time.perf_counter_ns()-start)
    return r,statistics.median(times)
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"stage";assert sink(frame(w,128),len(w),pin,len(w),p)
            direct,dn=measure(lambda:consume(p,1024,idx,pin,len(w),len(w)));scanout,sn=measure(lambda:scan(p,1024,idx,pin,len(w)))
            assert direct and scanout==direct[0]
            with p.open("r+b") as f:f.seek(-1,2);v=f.read(1);f.seek(-1,2);f.write(bytes([v[0]^1]))
            assert scan(p,1024,idx,pin,len(w)) is None
            rows.append(dict(shape=shape,consumed_bytes=len(w),selected=len(idx),saved_prefix_pairs=len(idx),direct_read_route_median_ns=dn,weighted_scan_median_ns=sn,same_output=True,tamper_denied=True))
    return dict(evidence_class="ACTUAL_HOST_STAGED_WEIGHTED_SCAN",rows=rows,trials=3,stage_prebuilt=True,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
