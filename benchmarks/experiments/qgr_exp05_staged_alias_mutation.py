#!/usr/bin/env python3
"""Actual staged hardlink alias mutation versus independent candidate copy."""
import hashlib,json,os,tempfile
from pathlib import Path
from qgr_exp05_serialized_chunk_frame import frame
from qgr_exp05_chunk_sink_stream import sink
from qgr_exp05_staged_weighted_scan import scan
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        for mode in ("link","copy"):
            with tempfile.TemporaryDirectory() as d:
                p=Path(d);stage=p/"stage";candidate=p/"candidate";assert sink(frame(w,128),len(w),pin,len(w),stage)
                if mode=="link":os.link(stage,candidate)
                else:candidate.write_bytes(stage.read_bytes())
                expected=scan(candidate,1024,idx,pin,len(w));assert expected
                with stage.open("r+b") as f:f.seek(-1,2);v=f.read(1);f.seek(-1,2);f.write(bytes([v[0]^1]))
                same_inode=stage.stat().st_ino==candidate.stat().st_ino
                after=scan(candidate,1024,idx,pin,len(w));assert (after is None)==(mode=="link")
                if after is not None:assert after==expected
                rows.append(dict(shape=shape,mode=mode,same_inode=same_inode,stage_digest_matches=hashlib.sha256(stage.read_bytes()).hexdigest()==pin,candidate_digest_matches=hashlib.sha256(candidate.read_bytes()).hexdigest()==pin,consumed_candidate_accepted=after is not None,published=False))
    return dict(evidence_class="ACTUAL_HOST_STAGED_ALIAS_MUTATION",rows=rows,protected_immutability=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
