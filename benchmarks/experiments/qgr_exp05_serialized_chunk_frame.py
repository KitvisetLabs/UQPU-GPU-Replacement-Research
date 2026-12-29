#!/usr/bin/env python3
"""Actual binary chunk frame with ordered expansion and independent digest."""
import hashlib,hmac,json,struct,zlib
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
H=struct.Struct("<4sBIII32s");C=struct.Struct("<III")
def frame(w,size):
    blocks=[]
    for i in range(0,len(w),size):
        raw=w[i:i+size];c=zlib.compress(raw,9);blocks.append(C.pack(i,len(raw),len(c))+c)
    body=H.pack(b"QGC1",1,len(w),size,len(blocks),hashlib.sha256(w).digest())+b"".join(blocks)
    return body+tag(body)
def decode(data,expected,pin,transfer,expanded):
    if type(transfer)is not int or type(expanded)is not int or len(data)>transfer or expected>expanded or len(data)<H.size+32:return None
    body,mac=data[:-32],data[-32:]
    if not hmac.compare_digest(tag(body),mac):return None
    magic,version,n,size,count,digest=H.unpack_from(body)
    if (magic,version,n,digest)!=(b"QGC1",1,expected,bytes.fromhex(pin)) or size not in (128,512,2048) or count!=(n+size-1)//size:return None
    out=bytearray();p=H.size
    for i in range(count):
        if p+C.size>len(body):return None
        offset,raw_size,csize=C.unpack_from(body,p);p+=C.size
        if offset!=len(out) or raw_size!=min(size,n-len(out)) or csize<=0 or p+csize>len(body):return None
        try:d=zlib.decompressobj();raw=d.decompress(body[p:p+csize],raw_size+1)
        except zlib.error:return None
        p+=csize
        if len(raw)!=raw_size or not d.eof or d.unused_data or d.unconsumed_tail:return None
        out.extend(raw)
    return bytes(out) if p==len(body) and len(out)==n and hashlib.sha256(out).hexdigest()==pin else None
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];reference=execute_stream(w,m,tag(m),1024,shape,idx)
        for size in (128,512,2048):
            data=frame(w,size);result=decode(data,len(w),pin,len(data),len(w));assert result==w and execute_stream(result,m,tag(m),1024,shape,idx)==reference
            for tc,ec in ((len(data)-1,len(w)),(len(data),len(w)-1),(None,len(w)),(len(data),None)):
                assert decode(data,len(w),pin,tc,ec) is None
            body=bytearray(data[:-32]);body[H.size]=1;body=bytes(body)
            assert decode(body+tag(body),len(w),pin,len(data),len(w)) is None
            body=data[:-32]+b"x";assert decode(body+tag(body),len(w),pin,len(data)+1,len(w)) is None
            rows.append(dict(shape=shape,chunk_size=size,actual_frame_bytes=len(data),global_header_bytes=H.size,chunk_header_bytes=C.size,fixture_tag_bytes=32,expanded_total=len(w),same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_SERIALIZED_CHUNK_FRAME",rows=rows,negative_control_count=36,public_fixture_key=True,whole_output_retained=True,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
