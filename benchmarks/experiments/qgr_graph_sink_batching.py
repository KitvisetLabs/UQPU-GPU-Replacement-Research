#!/usr/bin/env python3
"""Matched exact full-output sink, application batch-size sensitivity."""
import hashlib,json,os,statistics,tempfile,time
from qgr_graph_output_sink import items,N,K,WIDTH
import math
def run(cap):
    digest=hashlib.sha256();buf=bytearray();writes=0;largest=0;count=0;start=time.perf_counter_ns()
    with tempfile.TemporaryFile() as sink:
        def flush():
            nonlocal writes,largest
            if buf:
                sink.write(buf);digest.update(buf);writes+=1;largest=max(largest,len(buf));buf.clear()
        for b in items():
            if len(buf)+len(b)>cap:flush()
            buf.extend(b);count+=1
        flush();sink.flush();os.fsync(sink.fileno());sink.seek(0)
        audit=hashlib.sha256();total=0
        for b in iter(lambda:sink.read(65536),b""):audit.update(b);total+=len(b)
    elapsed=time.perf_counter_ns()-start
    assert audit.hexdigest()==digest.hexdigest() and count==math.comb(N,K) and total==count*WIDTH
    assert largest<=cap and writes==math.ceil(count/(cap//WIDTH))
    return {"cap_bytes":cap,"bytes":total,"count":count,"sha256":digest.hexdigest(),"application_write_calls":writes,
            "largest_application_write_bytes":largest,"accepted_elapsed_ns":elapsed}
def packet():
    caps=(3,192,12288);rows=[]
    # Rotate run order across repeats, no tracing; actual host wall time, not syscall counts.
    for rep in range(3):
        for cap in caps[rep:]+caps[:rep]:rows.append({"rep":rep,**run(cap)})
    assert len({(x["sha256"],x["bytes"],x["count"]) for x in rows})==1
    med={str(cap):statistics.median(x["accepted_elapsed_ns"] for x in rows if x["cap_bytes"]==cap) for cap in caps}
    return {"evidence_class":"ACTUAL_HOST_MATCHED_SINK_BATCH_SIZE_CONTROL","rows":rows,"median_elapsed_ns":med,
            "actual_syscalls_measured":False,"actual_peak_memory":None,"qpu_runs":0,"gpu_runs":0,"test_split_touched":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
