#!/usr/bin/env python3
"""Actual file sink expanded by bounded chunks, full digest before candidate receipt."""
import hashlib,hmac,json,tempfile,zlib
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import H,C,frame
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_authenticated_task_budget import tag
def sink(data,expected,pin,cap,target):
    if type(cap)is not int or cap<expected or len(data)<H.size+32:return None
    body,mac=data[:-32],data[-32:]
    if not hmac.compare_digest(tag(body),mac):return None
    magic,ver,n,size,count,digest=H.unpack_from(body)
    if (magic,ver,n,digest)!=(b"QGC1",1,expected,bytes.fromhex(pin)) or size not in (128,512,2048) or count!=(n+size-1)//size:return None
    pos=H.size;total=0;h=hashlib.sha256();peak=0;owned=False;ok=False
    try:
        with target.open("xb") as f:
            owned=True
            for _ in range(count):
                if pos+C.size>len(body):return None
                offset,rawlen,csize=C.unpack_from(body,pos);pos+=C.size
                if offset!=total or rawlen!=min(size,n-total) or csize<=0 or pos+csize>len(body):return None
                d=zlib.decompressobj();raw=d.decompress(body[pos:pos+csize],rawlen+1);pos+=csize
                if len(raw)!=rawlen or not d.eof or d.unused_data or d.unconsumed_tail:return None
                f.write(raw);h.update(raw);total+=len(raw);peak=max(peak,len(raw))
            if pos!=len(body) or total!=n or h.hexdigest()!=pin:return None
        ok=True;return total,peak
    except (OSError,zlib.error):return None
    finally:
        if owned and not ok:target.unlink()
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        for size in (128,512,2048):
            data=frame(w,size)
            with tempfile.TemporaryDirectory() as d:
                target=Path(d)/"staged";result=sink(data,len(w),pin,len(w),target);assert result and target.read_bytes()==w
                target.unlink()
                bad=data[:-32]+b"x";assert sink(bad+tag(bad),len(w),pin,len(w),target) is None and not target.exists()
                assert sink(data,len(w),pin,len(w)-1,target) is None and not target.exists()
                target.write_bytes(b"unowned");assert sink(data,len(w),pin,len(w),target) is None and target.read_bytes()==b"unowned"
                rows.append(dict(shape=shape,chunk_size=size,actual_staged_bytes=result[0],largest_expanded_chunk=result[1],frame_bytes=len(data),exact_sink_digest=True,unowned_preserved=True))
    return dict(evidence_class="ACTUAL_HOST_CHUNK_SINK_STREAM",rows=rows,negative_control_count=18,input_frame_retained=True,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
