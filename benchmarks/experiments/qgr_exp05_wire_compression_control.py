#!/usr/bin/env python3
"""Actual generic zlib baseline on exact pinned wire, bounded decode and receipt."""
import hashlib,json,zlib,time,statistics
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
def unpack(data,expected_len,expected_hash,cap):
    if type(cap)is not int or cap<expected_len:return None
    try:
        d=zlib.decompressobj();raw=d.decompress(data,expected_len+1)
        if len(raw)!=expected_len or not d.eof or d.unused_data or d.unconsumed_tail:return None
    except zlib.error:return None
    return raw if hashlib.sha256(raw).hexdigest()==expected_hash else None
def measure(fn):
    ts=[]
    for _ in range(3):
        start=time.perf_counter_ns();r=fn();ts.append(time.perf_counter_ns()-start)
    return r,statistics.median(ts)
def packet():
    rows=[]
    for shape in PINS:
        b,w,idx,m=inputs(shape);pin=PINS[shape][0];assert hashlib.sha256(w).hexdigest()==pin
        baseline=execute_stream(w,m,tag(m),1024,shape,idx)
        for level in (1,6,9):
            compressed,cn=measure(lambda:zlib.compress(w,level))
            decoded,dn=measure(lambda:unpack(compressed,len(w),pin,len(w)))
            assert decoded==w and execute_stream(decoded,m,tag(m),1024,shape,idx)==baseline
            assert unpack(compressed,len(w),pin,len(w)-1) is None
            assert unpack(compressed,len(w),pin,None) is None
            assert unpack(compressed+b"x",len(w),pin,len(w)) is None
            assert unpack(compressed[:-1],len(w),pin,len(w)) is None
            assert unpack(compressed,len(w),"0"*64,len(w)) is None
            rows.append(dict(shape=shape,zlib_level=level,wire_bytes=len(w),compressed_bytes=len(compressed),compressed_with_existing_envelope_bytes=len(compressed)+len(m)+32,decoded_limit=len(w),encode_median_ns=cn,decode_and_digest_median_ns=dn,same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_WIRE_COMPRESSION_CONTROL",rows=rows,zlib_runtime=zlib.ZLIB_RUNTIME_VERSION,negative_control_count=30,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
