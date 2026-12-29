#!/usr/bin/env python3
"""Actual bounded chunk decompression and whole pinned wire receipt."""
import hashlib,json,zlib
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
def encode(w,size):
    return [(i,len(w[i:i+size]),zlib.compress(w[i:i+size],9)) for i in range(0,len(w),size)]
def decode(chunks,n,pin,transfer,expanded):
    if type(transfer)is not int or type(expanded)is not int or expanded<n:return None
    # Concrete per-chunk index/length/payload framing 12 bytes each.
    if sum(12+len(c) for _,_,c in chunks)>transfer:return None
    out=bytearray()
    for offset,size,c in chunks:
        if offset!=len(out) or type(size)is not int or size<=0 or size>n-len(out):return None
        try:d=zlib.decompressobj();raw=d.decompress(c,size+1)
        except zlib.error:return None
        if len(raw)!=size or not d.eof or d.unconsumed_tail or d.unused_data:return None
        out.extend(raw)
    return bytes(out) if len(out)==n and hashlib.sha256(out).hexdigest()==pin else None
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];reference=execute_stream(w,m,tag(m),1024,shape,idx)
        for size in (128,512,2048):
            chunks=encode(w,size);cost=sum(12+len(c) for _,_,c in chunks)
            result=decode(chunks,len(w),pin,cost,len(w));assert result==w and execute_stream(result,m,tag(m),1024,shape,idx)==reference
            assert decode(chunks,len(w),pin,cost-1,len(w)) is None
            assert decode(chunks,len(w),pin,cost,len(w)-1) is None
            assert decode(chunks[:-1],len(w),pin,cost,len(w)) is None
            assert decode(list(reversed(chunks)),len(w),pin,cost,len(w)) is None
            rows.append(dict(shape=shape,chunk_size=size,count=len(chunks),framed_bytes=cost,expanded_bytes=len(w),max_chunk_expanded=max(x[1] for x in chunks),same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_CHUNKED_CODEC_BUDGET",rows=rows,negative_control_count=24,whole_output_retained=True,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
