#!/usr/bin/env python3
"""Actual matched file-staged versus retained-frame route, joint latency+trace."""
import hashlib,json,tempfile,time,statistics,tracemalloc
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import frame,decode
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_staged_wire_consumption import consume
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon
def staged(data,w,idx,m,pin):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"stage";assert sink(data,len(w),pin,len(w),p)
        result=consume(p,1024,idx,pin,len(w),len(w));assert result
        payload=result[0];receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
        return payload,receipt,tag(receipt)
def retained(data,w,idx,m,pin,shape):
    raw=decode(data,len(w),pin,len(data),len(w));assert raw==w
    return execute_stream(raw,m,tag(m),1024,shape,idx)
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        for size in (128,2048):
            data=frame(w,size);expected=None;routes={}
            for name,fn in (("staged",lambda:staged(data,w,idx,m,pin)),("retained",lambda:retained(data,w,idx,m,pin,shape))):
                times=[]
                for _ in range(3):
                    start=time.perf_counter_ns();result=fn();times.append(time.perf_counter_ns()-start)
                    if expected is None:expected=result
                    assert expected==result
                tracemalloc.start()
                try:result=fn();_,peak=tracemalloc.get_traced_memory();assert result==expected
                finally:tracemalloc.stop()
                routes[name]=dict(joint_median_ns=statistics.median(times),traced_peak_bytes=peak)
            rows.append(dict(shape=shape,chunk_size=size,frame_bytes=len(data),expanded_bytes=len(w),routes=routes,same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_STAGED_ROUTE_BENCHMARK",rows=rows,trials=3,input_frame_prebuilt=True,python_traced_only=True,filesystem_cache_uncontrolled=True,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
