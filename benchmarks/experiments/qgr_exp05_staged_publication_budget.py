#!/usr/bin/env python3
"""Actual same-partition staged wire publication copy versus hardlink accounting."""
import hashlib,json,os,tempfile
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0];data=frame(w,128)
        for mode in ("link","copy","copy-short"):
            with tempfile.TemporaryDirectory() as d:
                p=Path(d);source=p/"source";stage=p/"stage";candidate=p/"candidate";source.write_bytes(data)
                assert sink(data,len(w),pin,len(w),stage)
                retained=len(data)+len(w);required=retained+(0 if mode=="link" else len(w));cap=required-(mode=="copy-short")
                if cap>=required:
                    if mode=="link":os.link(stage,candidate)
                    else:
                        with stage.open("rb") as a,candidate.open("xb") as b:
                            for block in iter(lambda:a.read(128),b""):b.write(block)
                    assert hashlib.sha256(candidate.read_bytes()).hexdigest()==pin
                files=[x for x in (source,stage,candidate) if x.exists()]
                unique={(x.stat().st_dev,x.stat().st_ino):x.stat().st_size for x in files}
                assert sum(unique.values())==(required if candidate.exists() else retained)
                rows.append(dict(shape=shape,mode=mode,cap=cap,required_unique_logical=required,actual_unique_logical=sum(unique.values()),path_sum=sum(x.stat().st_size for x in files),candidate_exists=candidate.exists(),publication_authorized=False))
    return dict(evidence_class="ACTUAL_HOST_STAGED_PUBLICATION_BUDGET",rows=rows,physical_capacity_authoritative=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
