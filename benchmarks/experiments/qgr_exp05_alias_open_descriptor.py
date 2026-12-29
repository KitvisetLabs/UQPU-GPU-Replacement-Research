#!/usr/bin/env python3
"""Actual writable open descriptor survives staged pathname unlink."""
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
                fd=os.open(stage,os.O_RDWR)
                try:
                    if mode=="link":os.link(stage,candidate)
                    else:candidate.write_bytes(stage.read_bytes())
                    stage.unlink();assert not stage.exists() and scan(candidate,1024,idx,pin,len(w))
                    os.lseek(fd,-1,os.SEEK_END);v=os.read(fd,1);os.lseek(fd,-1,os.SEEK_END);os.write(fd,bytes([v[0]^1]));os.fsync(fd)
                    after=scan(candidate,1024,idx,pin,len(w));assert (after is None)==(mode=="link")
                    rows.append(dict(shape=shape,mode=mode,stage_path_absent=True,writable_descriptor_still_live=True,candidate_digest_matches=hashlib.sha256(candidate.read_bytes()).hexdigest()==pin,consumed_candidate_accepted=after is not None,published=False))
                finally:os.close(fd)
    return dict(evidence_class="ACTUAL_HOST_ALIAS_OPEN_DESCRIPTOR",rows=rows,protected_immutability=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
