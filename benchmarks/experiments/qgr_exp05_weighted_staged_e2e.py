#!/usr/bin/env python3
"""Actual matched end-to-end weighted staged route versus retained and direct."""
import hashlib,json,tempfile,time,statistics,tracemalloc
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_staged_weighted_scan import scan
from qgr_exp05_staged_route_benchmark import staged,retained
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon
def weighted(data,w,idx,m,pin):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"stage";assert sink(data,len(w),pin,len(w),p)
        payload=scan(p,1024,idx,pin,len(w));assert payload
        receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
        return payload,receipt,tag(receipt)
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        for size in (128,2048):
            data=frame(w,size);expected=None;routes={}
            for name,fn in (("weighted",lambda:weighted(data,w,idx,m,pin)),("direct-staged",lambda:staged(data,w,idx,m,pin)),("retained",lambda:retained(data,w,idx,m,pin,shape))):
                ts=[]
                for _ in range(3):
                    t=time.perf_counter_ns();result=fn();ts.append(time.perf_counter_ns()-t)
                    if expected is None:expected=result
                    assert result==expected
                tracemalloc.start()
                try:result=fn();_,peak=tracemalloc.get_traced_memory();assert result==expected
                finally:tracemalloc.stop()
                routes[name]=dict(joint_median_ns=statistics.median(ts),traced_peak_bytes=peak)
            rows.append(dict(shape=shape,chunk_size=size,frame_bytes=len(data),routes=routes,same_output_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_WEIGHTED_STAGED_E2E",rows=rows,trials=3,input_frame_prebuilt=True,python_traced_only=True,filesystem_cache_uncontrolled=True,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
