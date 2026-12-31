#!/usr/bin/env python3
"""Toy manifest continuity with relation and content expectations separated."""
import hashlib, json

def pin(raw):
    return hashlib.sha256(raw).hexdigest()

def raw(epoch, chunks, predecessor):
    return json.dumps(dict(epoch=epoch,source="toy-A",chunks=chunks,predecessor=predecessor),sort_keys=True,separators=(",",":")).encode()

def adjacent(a,b,ap,bp):
    x,y=json.loads(a),json.loads(b)
    return pin(a)==ap and pin(b)==bp and y["epoch"]==x["epoch"]+1 and x["source"]==y["source"] and y["predecessor"]==ap

def packet():
    p=raw(1,["ABC","DEFG"],None)
    good=raw(2,["ABC","EFGH"],pin(p))
    wrong_parent=raw(2,["ABC","EFGH"],"0"*64)
    drift=raw(2,["ABX","EFGH"],pin(p))
    assert adjacent(p,good,pin(p),pin(good))
    assert not adjacent(p,wrong_parent,pin(p),pin(wrong_parent))
    assert adjacent(p,drift,pin(p),pin(drift))
    assert not adjacent(p,drift,pin(p),pin(good))
    return dict(evidence_class="ACTUAL_HOST_FRAME_PREDECESSOR_CONTENT_SCOPE",valid_link=True,wrong_parent_self_rehashed_denied=True,drift_with_self_rehashed_successor_accepts=True,independently_expected_successor_denies=True,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
