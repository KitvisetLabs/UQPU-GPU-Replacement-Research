#!/usr/bin/env python3
"""Separate-run replication from exact prior Git-blob-pinned observed receipt."""
import hashlib,json,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_reference_receipt import run
ROOT=Path(__file__).resolve().parents[2]
ARCHIVE=ROOT/"benchmarks/results/qgr-exp05-two-pass-paired-cost-2026-12-30.json"
BLOB="ca5f27e50076f92e22104654c957d4963c7b7509"
def digest(raw):return hashlib.sha256(raw).hexdigest()
def load(raw):
    if hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()!=BLOB:return None
    data=json.loads(raw)
    if data["evidence_class"]!="ACTUAL_HOST_TWO_PASS_PAIRED_COST":return None
    return {r["selected"]:r for r in data["rows"]}
def admit(ref,wire,idx,n,bits,pin,out):
    if n!=2048 or bits!=56 or len(idx)!=pin["selected"]:return None
    if digest(json.dumps(idx,separators=(",",":")).encode())!=pin["indices_sha256"]:return None
    return run(ref,pin["reference_sha256"],wire,pin["wire_sha256"],n,idx,bits,out,pin["output_sha256"])
def packet():
    archive=ARCHIVE.read_bytes();pins=load(archive);assert pins and load(archive+b" ") is None
    n=2048;bits=56;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,bits,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);p.write_bytes(w)
        for count,pin in pins.items():
            idx=[i*n//count for i in range(count)]
            assert digest(raw)==pin["reference_sha256"] and digest(w)==pin["wire_sha256"]
            size=admit(r,p,idx,n,bits,pin,o);assert size==pin["output_bytes"]
            actual=digest(o.read_bytes());assert actual==pin["output_sha256"];o.unlink()
            for bad in (idx[::-1],[idx[0]]+idx[:-1],idx[1:]+[idx[-1]]):
                assert admit(r,p,bad,n,bits,pin,o) is None and not o.exists()
            r.write_bytes(raw+b" ");assert admit(r,p,idx,n,bits,pin,o) is None and not o.exists();r.write_bytes(raw)
            p.write_bytes(w[:-1]);assert admit(r,p,idx,n,bits,pin,o) is None and not o.exists();p.write_bytes(w)
            other=pins[512 if count==128 else 128];assert admit(r,p,idx,n,bits,other,o) is None and not o.exists()
            rows.append(dict(selected=count,exact_archive_git_blob=BLOB,reference_sha256=pin["reference_sha256"],wire_sha256=pin["wire_sha256"],indices_sha256=pin["indices_sha256"],actual_output_sha256=actual,output_bytes=size,prior_observation_match=True,scope_and_input_negatives=6))
    return dict(evidence_class="ACTUAL_HOST_TWO_PASS_OBSERVED_PIN_REPLICATION",rows=rows,archive_tamper_denied=True,expected_pins_from_prior_git_blob=True,external_authority=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
