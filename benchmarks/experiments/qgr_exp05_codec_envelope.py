#!/usr/bin/env python3
"""Provider-neutral identity/zlib exact envelope, transfer and expanded cap gates."""
import hashlib,hmac,json,struct,zlib
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_wire_compression_control import unpack
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
H=struct.Struct("<4sBBII32s")
def frame(raw,mode):
    payload=raw if mode==0 else zlib.compress(raw,9)
    header=H.pack(b"QGE1",1,mode,len(raw),len(payload),hashlib.sha256(raw).digest())
    body=header+payload
    return body+tag(body)
def open_frame(data,pin,expected,transfer_cap,expanded_cap):
    if type(transfer_cap)is not int or type(expanded_cap)is not int or len(data)>transfer_cap or expected>expanded_cap:return None
    if len(data)<H.size+32:return None
    body,mac=data[:-32],data[-32:]
    if not hmac.compare_digest(tag(body),mac):return None
    magic,version,mode,raw_len,size,digest=H.unpack_from(body)
    if (magic,version,raw_len,digest)!=(b"QGE1",1,expected,bytes.fromhex(pin)) or mode not in (0,1) or size!=len(body)-H.size:return None
    payload=body[H.size:]
    if mode==0:return payload if len(payload)==expected and hashlib.sha256(payload).hexdigest()==pin else None
    return unpack(payload,expected,pin,expanded_cap)
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];ref=execute_stream(w,m,tag(m),1024,shape,idx)
        for mode in (0,1):
            data=frame(w,mode);raw=open_frame(data,pin,len(w),len(data),len(w));assert raw==w
            assert execute_stream(raw,m,tag(m),1024,shape,idx)==ref
            for bad in ((len(data)-1,len(w)),(len(data),len(w)-1),(None,len(w)),(len(data),None)):
                assert open_frame(data,pin,len(w),*bad) is None
            assert open_frame(data+b"x",pin,len(w),len(data)+1,len(w)) is None
            body=bytearray(data[:-32]);body[5]=99;body=bytes(body)
            assert open_frame(body+tag(body),pin,len(w),len(data),len(w)) is None
            assert open_frame(data,"0"*64,len(w),len(data),len(w)) is None
            rows.append(dict(shape=shape,mode="identity" if mode==0 else "zlib",wire_bytes=len(w),frame_bytes=len(data),header_bytes=H.size,frame_tag_bytes=32,frame_plus_task_manifest_tag=len(data)+len(m)+32,expanded_cap=len(w),same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_CODEC_ENVELOPE",rows=rows,negative_control_count=28,public_fixture_key=True,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
