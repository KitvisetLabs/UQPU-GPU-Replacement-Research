#!/usr/bin/env python3
"""Actual staged QGR2 wire consumed in bounded reads for exact scalar batch."""
import hashlib,json,struct,tempfile
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon
from qgr_exp05_sparse_group_wire import H,G
def consume(path,n,idx,pin,expected,cap):
    if type(cap)is not int or cap<expected:return None
    h=hashlib.sha256();total=0;maxread=0;out=[F(0) for _ in idx]
    with path.open("rb") as f:
        def read(size):
            nonlocal total,maxread
            raw=f.read(size);total+=len(raw);maxread=max(maxread,len(raw));h.update(raw)
            if len(raw)!=size:raise ValueError("short")
            return raw
        try:
            if H.unpack(read(H.size))!=(b"QGR2",n,64,56,64,(n+63)//64):return None
            for i in range(0,n,64):
                count=min(64,n-i)
                if G.unpack(read(G.size))!=(i,count):return None
                v=struct.unpack("<d",read(8))[0]
                if v==0:continue
                s=F.from_float(v)
                for j in range(i,i+count):
                    code=int.from_bytes(read(7),"little",signed=True);q=s*code
                    for k,x in enumerate(idx):out[k]+=F((min(j,x)+1)*(n-max(j,x)),n+1)*q
            if f.read(1) or total!=expected or h.hexdigest()!=pin:return None
        except (ValueError,OverflowError,struct.error):return None
    return struct.pack("<"+"d"*len(idx),*map(float,out)),total,maxread
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];data=frame(w,128)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"stage";assert sink(data,len(w),pin,len(w),p)
            result=consume(p,1024,idx,pin,len(w),len(w));assert result
            payload,total,maxread=result;reference=execute_stream(w,m,tag(m),1024,shape,idx)
            receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
            assert (payload,receipt,tag(receipt))==reference
            assert consume(p,1024,idx,pin,len(w),len(w)-1) is None
            with p.open("r+b") as f:f.seek(-1,2);v=f.read(1);f.seek(-1,2);f.write(bytes([v[0]^1]))
            assert consume(p,1024,idx,pin,len(w),len(w)) is None
            rows.append(dict(shape=shape,actual_wire_consumed=total,largest_read=maxread,selected_outputs=len(idx),same_output_receipt=True,tamper_rejected=True))
    return dict(evidence_class="ACTUAL_HOST_STAGED_WIRE_CONSUMPTION",rows=rows,full_wire_input_retained_by_fixture=True,consuming_parser_retains_vector=False,physical_peak_claimed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
