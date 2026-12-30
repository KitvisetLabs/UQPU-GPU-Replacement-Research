#!/usr/bin/env python3
"""Toy identical bytes and read metadata versus opened-file identity."""
import json,tempfile,os,struct
from pathlib import Path
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    with tempfile.TemporaryDirectory() as tmp:
        pa=Path(tmp)/"a";pb=Path(tmp)/"b";raw=bytes(range(50));pa.write_bytes(raw);pb.write_bytes(raw)
        def read(p):
            with p.open("rb") as f:
                meta=os.fstat(f.fileno());events=[];buf=bytearray()
                while True:
                    b=f.read(4);events.append(len(b))
                    if not b:break
                    buf.extend(b)
                return (meta.st_dev,meta.st_ino),pin(bytes(events)),pin(buf)
        a,ea,ba=read(pa);b,eb,bb=read(pb)
        assert a!=b and ea==eb and ba==bb
        def tagged(identity,event,payload):return pin(struct.pack("<4sQQ32s32s",b"QFI1",*identity,event,payload))
        expected=tagged(a,ea,ba)
        assert tagged(b,eb,bb)!=expected
        assert tagged(a,eb,bb)==expected
    return dict(evidence_class="ACTUAL_HOST_EVENT_FILE_IDENTITY_SCOPE",distinct_opened_inode_same_payload_event_digest=True,independent_opened_identity_distinguishes=True,caller_substituted_identity_revives=True,identity_only_ephemeral_local_fixture=True,actual_external_source_authority=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
