#!/usr/bin/env python3
"""Toy variable frame lengths need independent declared metadata."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    raw=b"ABCDEFGHIJ";records=[raw[:3],raw[3:7],raw[7:]]
    alternate=[raw[:4],raw[4:7],raw[7:]]
    def frame(rows):return b"".join(struct.pack(">IH",i,len(b))+b for i,b in enumerate(rows))
    def weak(rows,expected_count,expected_total):return len(rows)==expected_count and sum(map(len,rows))==expected_total and pin(b"".join(rows))==pin(raw)
    def scoped(rows,lengths,expected):return weak(rows,len(lengths),sum(lengths)) and list(map(len,rows))==lengths and pin(frame(rows))==expected
    assert weak(records,3,10) and weak(alternate,3,10)
    assert scoped(records,[3,4,3],pin(frame(records)))
    assert not scoped(alternate,[3,4,3],pin(frame(alternate)))
    assert scoped(alternate,[4,3,3],pin(frame(alternate)))
    assert not scoped(alternate,[4,3,3],pin(frame(records)))
    return dict(evidence_class="ACTUAL_HOST_FRAME_LENGTH_METADATA_SCOPE",payload_bytes=10,framed_bytes=len(frame(records)),declared_count=3,declared_total=10,expected_lengths=[3,4,3],alternate_lengths=[4,3,3],whole_payload_count_total_match=True,independent_length_vector_denies=True,independent_frame_digest_denies=True,co_replaced_length_digest_accepts=True,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
