#!/usr/bin/env python3
"""Actual exact Git blob pin of prior observed digest archive, scope and repeat."""
import hashlib,json,struct,tracemalloc
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_streamed_coordinate_batch import execute_stream
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_manufactured_exact_bound import green
PIN="1f70c7b6511e1f8f24c052f52cc00b789ee35816"
PATH=Path(__file__).resolve().parent.parent/"results/qgr-exp05-input-observation-pin-2026-12-30.json"
def blob(raw):return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
def parse(raw):
    if blob(raw)!=PIN:return None
    obj=json.loads(raw)
    assert obj["evidence_class"]=="ACTUAL_HOST_INPUT_OBSERVATION_PIN"
    return obj["rows"]
def packet():
    raw=PATH.read_bytes();records=parse(raw);assert records is not None and len(records)==4
    assert parse(raw+b"\n") is None
    modified=json.loads(raw);modified["rows"][0]["wire_sha256"]="0"*64
    assert parse(json.dumps(modified).encode()) is None
    rows=[]
    for observed in records:
        shape=observed["shape"];pressure=observed["retained_synthetic_bytes"];b,w,idx,m=inputs(shape)
        assert (observed["n"],observed["indices"])==(1024,idx)
        assert hashlib.sha256(w).hexdigest()==observed["wire_sha256"] and hashlib.sha256(m).hexdigest()==observed["manifest_sha256"]
        ref=green(b);peaks=[]
        for _ in range(3):
            tracemalloc.start()
            try:retained=bytearray(pressure);data=execute_stream(w,m,tag(m),1024,shape,idx)[0];_,peak=tracemalloc.get_traced_memory()
            finally:tracemalloc.stop();del retained
            peaks.append(peak)
        err=max(abs(F.from_float(x)-ref[j]) for x,j in zip(struct.unpack("<"+"d"*16,data),idx));assert err<=F(1,10**12)
        rows.append(dict(shape=shape,pressure=pressure,exact_blob_pin=True,wire_manifest_match=True,diagnostic_ceiling=observed["diagnostic_ceiling"],observed_peaks=peaks,within_ceiling=max(peaks)<=observed["diagnostic_ceiling"],strict_error=float(err)))
    return dict(evidence_class="ACTUAL_HOST_ARCHIVE_PIN_PROVENANCE",rows=rows,git_blob_sha1=PIN,raw_bytes=len(raw),altered_archive_denied=True,owner_signature_claimed=False,physical_enforcement=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
