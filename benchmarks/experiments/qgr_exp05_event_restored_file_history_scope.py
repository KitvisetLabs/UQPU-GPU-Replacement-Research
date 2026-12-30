#!/usr/bin/env python3
"""Toy restored in-place content: pre/post identity cannot prove read history."""
import tempfile,struct,json,os
from pathlib import Path
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";raw=bytes(range(50));p.write_bytes(raw)
        def observe():
            with p.open("rb") as f:
                m=os.fstat(f.fileno());data=f.read();return (m.st_dev,m.st_ino),pin(data)
        a,pre=observe();expected_read=pin(raw)
        with p.open("r+b") as f:
            f.write(raw[::-1]);f.flush();f.seek(0);seen=f.read()
            f.seek(0);f.write(raw);f.flush()
        b,post=observe()
        assert a==b and pre==post and pin(seen)!=expected_read
        def bound(read_digest,identity):return pin(struct.pack("<4sQQ32s32s",b"QFH1",*identity,pre,read_digest))
        assert bound(pin(seen),b)!=bound(expected_read,a)
        assert bound(expected_read,b)==bound(expected_read,a)
    return dict(evidence_class="ACTUAL_HOST_EVENT_RESTORED_FILE_HISTORY_SCOPE",pre_post_inode_and_digest_match=True,transient_consumed_bytes_differ=True,independent_expected_consumed_digest_denies=True,caller_replaced_consumed_digest_revives=True,protected_read_source=None,ephemeral_local_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
