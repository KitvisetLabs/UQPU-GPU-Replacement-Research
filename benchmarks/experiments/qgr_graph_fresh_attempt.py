#!/usr/bin/env python3
"""Fail-closed graph fresh attempt under unknown checkpoint head."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head,gate
from qgr_graph_scoped_resume import resume,tagged
import json,tempfile
from pathlib import Path
def begin(root,m,records,old,challenge,request,known_head,approved,quota,permit):
    if known_head is not None:return "blocked-known-head"
    if approved is not True:return "blocked-explicit-approval"
    if challenge is None:return "blocked-unknown-challenge"
    if request!=challenge or challenge["scope"]!=m["scope"] or challenge["prior_attempt"]!=old["attempt_id"]:return "blocked-scope-or-challenge"
    if challenge["new_attempt"]==old["attempt_id"]:return "blocked-reused-attempt"
    if type(quota) is not int or quota<m["whole_length"]:return "blocked-quota"
    # Quarantine old prefix, start at zero under a different attempt. Do not delete prior evidence.
    fresh=root/"fresh";fresh.mkdir();body,tag,prefix=make(m,records,0,challenge["new_attempt"])
    assert prefix==b""
    current=expected_head(body)
    assert gate(old,tagged(old),current)!="head-matched-fixture"
    (fresh/"prefix").write_bytes(prefix)
    status,_=resume(fresh,m,current,body,tag,quota,iter(records),permit)
    return status
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    old,ot,op=make(m,records,3,"prior-attempt")
    challenge={"scope":scope,"prior_attempt":"prior-attempt","new_attempt":"fresh-challenge-fixture","intent":"rerun-from-zero"}
    rows=[]
    for case,want in [("fresh-approved","resumed-whole-host-receipt"),("known-head","blocked-known-head"),
        ("no-approval","blocked-explicit-approval"),("unknown-challenge","blocked-unknown-challenge"),
        ("wrong-scope","blocked-scope-or-challenge"),("wrong-challenge","blocked-scope-or-challenge"),
        ("reused-attempt","blocked-reused-attempt"),("unknown-quota","blocked-quota"),
        ("short-quota","blocked-quota"),("late-revoke","blocked-final-permit")]:
        c=challenge;r=challenge;head=None;quota=len(data)
        if case=="known-head":head=expected_head(old)
        if case=="unknown-challenge":c=None
        if case=="wrong-scope":r={**challenge,"scope":"other"}
        if case=="wrong-challenge":r={**challenge,"new_attempt":"wrong"}
        if case=="reused-attempt":c=r={**challenge,"new_attempt":old["attempt_id"]}
        if case=="unknown-quota":quota=None
        if case=="short-quota":quota-=1
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"quarantined-prefix").write_bytes(op)
            status=begin(root,m,records,old,c,r,head,case!="no-approval",quota,case!="late-revoke")
            assert status==want and (root/"quarantined-prefix").read_bytes()==op
            target=root/"fresh"/"accepted";assert target.exists()==(case=="fresh-approved")
            if target.exists():assert target.read_bytes()==data
            rows.append({"case":case,"status":status,"visible":target.exists(),"old_prefix_preserved":True})
    return {"evidence_class":evidence,"rows":rows,"old_prefix_bytes":len(op),"fresh_start_prefix_bytes":0,
            "synthetic_explicit_authority":True,"secure_fresh_challenge":False,"actual_native_owner_auth":False,"native_devices":0,
            "actual_user_data_deleted":False,"actual_crash_durability":False}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_FAIL_CLOSED_FRESH_ATTEMPT"),indent=2))
