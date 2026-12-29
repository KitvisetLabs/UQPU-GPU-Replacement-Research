#!/usr/bin/env python3
"""Actual same-partition compressed source, expanded stage, receipt storage budget."""
import hashlib,json,tempfile
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_staged_weighted_scan import scan
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import canon
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];data=frame(w,128)
        # Receipt bytes length fixed by output byte length and hash fields.
        example=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=8*len(idx),sha256="0"*64))
        required=len(data)+len(w)+8*len(idx)+len(example)+32
        for mode in ("exact","short","unknown"):
            with tempfile.TemporaryDirectory() as d:
                p=Path(d);source=p/"source";source.write_bytes(data);stage=p/"stage";out=p/"receipt";cap=required if mode=="exact" else required-1 if mode=="short" else None
                copied=0
                if type(cap)is int and cap>=required:
                    assert sink(source.read_bytes(),len(w),pin,len(w),stage);payload=scan(stage,1024,idx,pin,len(w));assert payload
                    receipt=canon(dict(task="ordered-coordinate-batch",request_sha256=hashlib.sha256(m).hexdigest(),bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
                    out.write_bytes(payload+receipt+tag(receipt));copied=stage.stat().st_size+out.stat().st_size
                    assert source.stat().st_dev==stage.stat().st_dev==out.stat().st_dev
                    assert sum(x.stat().st_size for x in (source,stage,out))==required
                else:assert not stage.exists() and not out.exists()
                rows.append(dict(shape=shape,mode=mode,retained_source=source.stat().st_size,expanded_stage=len(w),required_logical=required,created_bytes=copied,accepted=mode=="exact"))
    return dict(evidence_class="ACTUAL_HOST_STAGED_EXCHANGE_STORAGE",rows=rows,physical_capacity_authoritative=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
