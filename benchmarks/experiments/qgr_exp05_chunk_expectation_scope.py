#!/usr/bin/env python3
"""Independent fixed toy chunk manifest versus sampled history."""
import tempfile,json
from pathlib import Path
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    raw=bytes(range(50));cuts=[(i,i+10) for i in range(0,len(raw),10)]
    def manifest(b):return [(a,z,pin(b[a:z])) for a,z in cuts]
    expected=manifest(raw)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";p.write_bytes(raw)
        with p.open("r+b") as f:
            f.seek(20);f.write(b"changed");f.flush();f.seek(0);read=f.read()
            f.seek(0);f.write(raw);f.flush()
        assert p.read_bytes()==raw
    observed=manifest(read)
    assert expected[0]==observed[0] and expected[-1]==observed[-1]
    mismatches=[a for (a,z,d),(a2,z2,d2) in zip(expected,observed) if d!=d2]
    assert mismatches==[20] and observed!=expected and pin(read)!=pin(raw)
    assert manifest(read)==observed
    return dict(evidence_class="ACTUAL_HOST_CHUNK_EXPECTATION_SCOPE",payload_bytes=50,chunks=5,chunk_bytes=10,edge_sample_matches=True,changed_chunks=mismatches,independent_full_chunk_manifest_denies=True,caller_replaced_manifest_accepts=True,manifest_digest_bytes=160,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
