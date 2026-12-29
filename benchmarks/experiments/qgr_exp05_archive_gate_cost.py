#!/usr/bin/env python3
"""Actual archive scope verification overhead vs literal digest gate, same output."""
import json,time,statistics,hashlib
from qgr_exp05_archive_pin_provenance import PATH,parse
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import gate
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
def timed(fn):
    ts=[]
    for _ in range(5):
        start=time.perf_counter_ns();r=fn();ts.append(time.perf_counter_ns()-start)
    return r,statistics.median(ts)
def packet():
    rows=[]
    for shape in ("mixed-quarter","dense-alternating"):
        b,w,idx,m=inputs(shape)
        for pressure in (0,262144):
            def file_route():
                raw=PATH.read_bytes();records=parse(raw);assert records is not None
                obs=[r for r in records if (r["shape"],r["retained_synthetic_bytes"])==(shape,pressure)]
                assert len(obs)==1 and obs[0]["indices"]==idx and obs[0]["n"]==1024
                assert hashlib.sha256(w).hexdigest()==obs[0]["wire_sha256"] and hashlib.sha256(m).hexdigest()==obs[0]["manifest_sha256"]
                return execute_stream(w,m,tag(m),1024,shape,idx)
            obs=next(r for r in parse(PATH.read_bytes()) if (r["shape"],r["retained_synthetic_bytes"])==(shape,pressure))
            def literal_route():
                assert gate(shape,w,m,pressure,obs["diagnostic_ceiling"])
                return execute_stream(w,m,tag(m),1024,shape,idx)
            retained=bytearray(pressure);a,an=timed(file_route);v,vn=timed(literal_route);del retained;assert a==v
            rows.append(dict(shape=shape,pressure=pressure,archive_read_bytes=PATH.stat().st_size,archive_route_median_ns=an,literal_route_median_ns=vn,same_output_and_receipt=True))
    return dict(evidence_class="ACTUAL_HOST_ARCHIVE_GATE_COST",rows=rows,trials=5,filesystem_cache_uncontrolled=True,external_authority=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
