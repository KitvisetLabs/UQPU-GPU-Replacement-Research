#!/usr/bin/env python3
"""Toy sparse sampled bytes miss modified unsampled read history."""
import tempfile,os,json
from pathlib import Path
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";raw=bytes(range(50));p.write_bytes(raw)
        expected=pin(raw)
        def sample(b):return pin(b[:5]+b[-5:])
        sample_expected=sample(raw)
        with p.open("r+b") as f:
            pre=os.fstat(f.fileno());f.seek(20);f.write(b"changed");f.flush();f.seek(0);read=f.read()
            f.seek(0);f.write(raw);f.flush();f.seek(0);post=f.read();meta=os.fstat(f.fileno())
        assert pre.st_ino==meta.st_ino and pin(post)==expected and sample(read)==sample_expected and pin(read)!=expected
        changed=[i for i,(a,b) in enumerate(zip(raw,read)) if a!=b]
    return dict(evidence_class="ACTUAL_HOST_SAMPLED_READ_HISTORY_SCOPE",payload_bytes=50,sampled_bytes=10,changed_positions=changed,pre_post_identity_digest_match=True,sampled_digest_false_accept=True,independent_full_consumed_digest_denies=True,protected_read_source=None,ephemeral_local_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
