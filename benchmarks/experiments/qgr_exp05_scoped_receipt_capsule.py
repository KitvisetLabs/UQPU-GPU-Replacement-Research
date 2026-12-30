#!/usr/bin/env python3
"""Serialize selected-only receipt, exact scope and prior evidence pins."""
import hashlib,json,struct,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,BLOB,load,admit,digest
H=struct.Struct("<4sIIIQQI")
def header(pin):
    # Magic QSR1, N, codec bits, selected count, strict error numerator/denominator, selected-only flag.
    return H.pack(b"QSR1",2048,56,pin["selected"],1,10**12,1)+bytes.fromhex(BLOB)+b"".join(bytes.fromhex(pin[k]) for k in ("reference_sha256","wire_sha256","indices_sha256","output_sha256"))
def inspect(path,pin):
    h=hashlib.sha256();size=0;expected=header(pin)
    with path.open("rb") as f:
        if f.read(len(expected))!=expected:return False
        while chunk:=f.read(64):h.update(chunk);size+=len(chunk)
    return size==pin["output_bytes"] and h.hexdigest()==pin["output_sha256"]
def packet():
    pins=load(ARCHIVE.read_bytes());assert pins
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,56,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";cap=Path(tmp)/"cap";r.write_bytes(raw);p.write_bytes(w)
        for count,pin in pins.items():
            idx=[i*n//count for i in range(count)];assert admit(r,p,idx,n,56,pin,o)==pin["output_bytes"]
            payload=o.read_bytes();o.unlink();head=header(pin);good=head+payload;cap.write_bytes(good);assert inspect(cap,pin)
            other=pins[512 if count==128 else 128]
            assert not inspect(cap,other)
            negatives=(("scope-header",good[:4]+bytes([good[4]^1])+good[5:]),("gate-flag",good[:H.size-4]+b"\0"*4+good[H.size:]),("archive-pin",good[:H.size]+bytes([good[H.size]^1])+good[H.size+1:]),("output-tamper",good[:-1]+bytes([good[-1]^1])),("trailing",good+b"x"),("short",good[:-1]))
            for label,bad in negatives:
                cap.write_bytes(bad);assert not inspect(cap,pin),label
            rows.append(dict(selected=count,header_bytes=len(head),payload_bytes=len(payload),capsule_bytes=len(good),capsule_sha256=digest(good),prior_output_sha256=pin["output_sha256"],selected_only=True,adverse_rejected=7))
    return dict(evidence_class="ACTUAL_HOST_SCOPED_RECEIPT_CAPSULE",rows=rows,prior_archive_git_blob=BLOB,external_authority=False,full_inverse_certified=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
