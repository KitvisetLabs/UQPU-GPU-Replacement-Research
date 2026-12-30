#!/usr/bin/env python3
"""Toy chunk consumption index and digest coverage are distinct from value bags."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    chunks=[b"A"*10,b"B"*10,b"A"*10,b"C"*10,b"D"*10]
    records=list(enumerate(chunks))
    def bag(rows):return sorted(pin(b) for i,b in rows)
    def framed(rows):return b"".join(struct.pack(">IH",i,len(b))+b for i,b in rows)
    def strict(rows,expected):
        return [i for i,b in rows]==list(range(5)) and all(len(b)==10 for i,b in rows) and pin(framed(rows))==expected
    expected=pin(framed(records))
    swap=[records[2],records[1],records[0],*records[3:]]
    duplicate=[records[0],records[1],records[0],*records[3:]]
    changed=[records[0],(1,b"E"*10),*records[2:]]
    assert strict(records,expected)
    for rows in (swap,duplicate):
        assert bag(rows)==bag(records) and b"".join(b for i,b in rows)==b"".join(chunks)
        assert not strict(rows,pin(framed(rows))) and not strict(rows,expected)
    assert not strict(changed,expected) and strict(changed,pin(framed(changed)))
    return dict(evidence_class="ACTUAL_HOST_CHUNK_INDEX_ORDER_SCOPE",same_payload_repeated_chunk_swap_bag_matches=True,same_payload_duplicate_bag_matches=True,strict_index_order_denies_both_even_rehash=True,independent_expected_digest_denies_changed_value=True,caller_replaced_digest_accepts_changed_value=True,payload_bytes=50,framed_bytes=len(framed(records)),protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
