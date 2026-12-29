#!/usr/bin/env python3
"""Exact graph expected checkpoint identity and co-rollback counterexample."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin,sha
from qgr_graph_scoped_resume import checkpoint,tagged,resume
import hashlib,hmac,json,tempfile
from pathlib import Path
def make(m,records,k,attempt):
    body,_,prefix=checkpoint(m,records,k);body["attempt_id"]=attempt
    return body,tagged(body),prefix
def expected_head(body):
    return {"scope":body["scope"],"manifest_pin":body["manifest_pin"],"version":body["version"],
            "next_index":body["next_index"],"attempt_id":body["attempt_id"],"checkpoint_sha256":pin(body)}
def gate(body,tag,head):
    if head is None:return "blocked-unknown-head"
    if not hmac.compare_digest(tag,tagged(body)):return "blocked-mac"
    if body["scope"]!=head["scope"] or body["manifest_pin"]!=head["manifest_pin"]:return "blocked-scope"
    if type(body["version"]) is not int or type(body["next_index"]) is not int or body["version"]!=head["version"] or body["next_index"]!=head["next_index"]:return "blocked-freshness"
    if body["attempt_id"]!=head["attempt_id"] or pin(body)!=head["checkpoint_sha256"]:return "blocked-checkpoint-identity"
    return "head-matched-fixture"
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    current,ct,cp=make(m,records,3,"attempt-2");old,ot,op=make(m,records,2,"attempt-1")
    head=expected_head(current);oldhead=expected_head(old);rows=[]
    for case,want in [("current","head-matched-fixture"),("unknown-head","blocked-unknown-head"),
        ("old-current-head","blocked-freshness"),("same-index-other-attempt","blocked-checkpoint-identity"),
        ("same-index-different-digest","blocked-checkpoint-identity"),("bad-mac","blocked-mac"),
        ("co-rollback-old-head","head-matched-fixture"),("current-final-revoked","head-matched-fixture")]:
        body,tag,prefix,anchor=current,ct,cp,head
        if case=="unknown-head":anchor=None
        if case=="old-current-head":body,tag,prefix=old,ot,op
        if case=="same-index-other-attempt":body={**current,"attempt_id":"other"};tag=tagged(body)
        if case=="same-index-different-digest":body={**current,"prefix_sha256":"0"*64};tag=tagged(body)
        if case=="bad-mac":tag="0"*64
        if case=="co-rollback-old-head":body,tag,prefix,anchor=old,ot,op,oldhead
        verdict=gate(body,tag,anchor);assert verdict==want
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"prefix").write_bytes(prefix);outcome="not-started"
            if verdict=="head-matched-fixture":
                outcome,_=resume(root,m,anchor,body,tag,len(prefix)+len(data),iter(records[body["next_index"]:]),case!="current-final-revoked")
                assert outcome==("blocked-final-permit" if case=="current-final-revoked" else "resumed-whole-host-receipt")
            target=root/"accepted";visible=target.exists()
            if visible:assert target.read_bytes()==data
            rows.append({"case":case,"head_gate":verdict,"resume":outcome,"visible":visible})
    return {"evidence_class":evidence,"rows":rows,"co_rollback_old_head_and_checkpoint_resumed":True,
            "secure_monotonic_head":False,"actual_production_authority":False,"native_devices":0,"actual_crash_durability":False}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_CHECKPOINT_FRESHNESS"),indent=2))
