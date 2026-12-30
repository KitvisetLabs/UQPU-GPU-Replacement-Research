#!/usr/bin/env python3
"""Toy in-place mutation: inode identity not immutable payload."""
import json,tempfile,os,struct
from pathlib import Path
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";raw=bytes(range(50));p.write_bytes(raw)
        def observe():
            with p.open("rb") as f:
                m=os.fstat(f.fileno());buf=bytearray();events=[]
                while True:
                    x=f.read(4);events.append(len(x))
                    if not x:break
                    buf.extend(x)
                return (m.st_dev,m.st_ino),pin(bytes(events)),pin(buf)
        a,e,content=observe()
        with p.open("r+b") as f:f.seek(0);f.write(raw[::-1]);f.flush()
        b,fmeta,changed=observe()
        assert a==b and e==fmeta and content!=changed
        def bind(identity,events,payload):return pin(struct.pack("<4sQQ32s32s",b"QFI2",*identity,events,payload))
        expected=bind(a,e,content);assert bind(b,fmeta,changed)!=expected
        assert bind(b,fmeta,content)==expected
    return dict(evidence_class="ACTUAL_HOST_EVENT_INPLACE_IDENTITY_SCOPE",same_inode_and_event_digest_after_mutation=True,changed_payload_digest=True,independent_expected_payload_pin_denies_mutation=True,caller_substitution_expected_payload_digest_not_proof=True,ephemeral_local_file_only=True,protected_source=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
