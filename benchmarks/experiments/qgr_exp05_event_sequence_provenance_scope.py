#!/usr/bin/env python3
"""Toy event record sequence/count versus independent event transcript digest."""
import json,struct
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    toy=bytes(range(50));f=Pauses(toy,{1,3});events=[];buf=bytearray()
    while True:
        k=1 if len(buf)==50 else min(4,50-len(buf));b=f.read(k);events.append((len(events),k,255 if b is None else len(b)))
        if b is None:continue
        if not b:break
        buf.extend(b)
    assert bytes(buf)==toy
    def encode(rows):return b"QEV2"+b"".join(struct.pack("<HBB",*r) for r in rows)
    expected=pin(encode(events))
    def semantics(rows,n):
        if len(rows)!=n or [r[0] for r in rows]!=list(range(n)) or rows[-1][1:]!=(1,0):return False
        return sum(r[2] for r in rows if r[2]!=255)==50
    def renumber(rows):return [(i,k,n) for i,(_,k,n) in enumerate(rows)]
    missing=[r for r in events if r[2]!=255];reordered=events.copy();reordered[0],reordered[1]=reordered[1],reordered[0]
    variants={"exact":events,"omitted":missing,"omitted_renumbered":renumber(missing),"reordered":reordered,"reordered_renumbered":renumber(reordered)}
    rows={}
    for label,v in variants.items():
        rows[label]=dict(independent_count_and_sequence=semantics(v,len(events)),caller_count_and_sequence=semantics(v,len(v)),independent_digest=pin(encode(v))==expected)
    assert rows["exact"]==dict(independent_count_and_sequence=True,caller_count_and_sequence=True,independent_digest=True)
    assert not rows["omitted_renumbered"]["independent_count_and_sequence"] and rows["omitted_renumbered"]["caller_count_and_sequence"]
    assert rows["reordered_renumbered"]["independent_count_and_sequence"] and not rows["reordered_renumbered"]["independent_digest"]
    return dict(evidence_class="ACTUAL_HOST_EVENT_SEQUENCE_PROVENANCE_SCOPE",events=len(events),transcript_bytes=len(encode(events)),rows=rows,ordered_event_pin_fixture_only=True,protected_event_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
