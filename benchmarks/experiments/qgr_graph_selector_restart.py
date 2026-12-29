#!/usr/bin/env python3
"""Actual local graph selector restart boundary, not protected authority."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head
from qgr_graph_scoped_resume import resume
from qgr_graph_local_selector_ipc import start,ask,verify,stop
import json,tempfile
from pathlib import Path
def use(root,m,records,body,tag,prefix,response,expected_head_value,nonce,permit):
    if expected_head_value is None:return "blocked-unknown-independent-head",False
    status=verify(response,m["scope"],nonce,expected_head_value)
    if status!="selector-evidence-only":return status,False
    if permit is not True:return "blocked-final-permit",False
    (root/"prefix").write_bytes(prefix)
    result,_=resume(root,m,expected_head_value,body,tag,len(prefix)+m["whole_length"],iter(records[body["next_index"]:]),permit)
    return result,(root/"accepted").exists()
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    old,ot,op=make(m,records,2,"older-selector-state");new,nt,np=make(m,records,3,"current-selector-state")
    oh,nh=expected_head(old),expected_head(new);rows=[]
    conn,proc=start(nh)
    try:
        captured=ask(conn,scope,"nonce-before-revoke")
        with tempfile.TemporaryDirectory() as d:
            status,visible=use(Path(d),m,records,new,nt,np,captured,nh,"nonce-before-revoke",True)
            assert status=="resumed-whole-host-receipt" and visible
            rows.append({"case":"current-fresh-approved-before-revoke","status":status,"visible":visible})
        conn.send({"op":"revoke"});assert conn.poll(5) and conn.recv()["status"]=="revoked"
        revoked=ask(conn,scope,"nonce-after-revoke");assert verify(revoked,scope,"nonce-after-revoke",nh)=="blocked-revoked"
    finally:stop(conn,proc)
    # Restart loses volatile in-memory denied state and used nonce set.
    conn,proc=start(nh)
    try:
        restarted=ask(conn,scope,"nonce-before-revoke")
        assert verify(restarted,scope,"nonce-before-revoke",nh)=="selector-evidence-only"
    finally:stop(conn,proc)
    conn,proc=start(oh)
    try:old_reply=ask(conn,scope,"fresh-nonce-old-state")
    finally:stop(conn,proc)
    for case,body,tag,prefix,response,anchor,nonce,permit,want in [
        ("captured-before-revoke",new,nt,np,captured,nh,"nonce-before-revoke",False,"blocked-final-permit"),
        ("restart-lost-revocation-reused-nonce",new,nt,np,restarted,nh,"nonce-before-revoke",False,"blocked-final-permit"),
        ("fresh-nonce-old-state",old,ot,op,old_reply,nh,"fresh-nonce-old-state",True,"blocked-head"),
        ("unknown-independent-expected-head",old,ot,op,old_reply,None,"fresh-nonce-old-state",True,"blocked-unknown-independent-head"),
        ("co-rollback-old-service-and-expected-head",old,ot,op,old_reply,oh,"fresh-nonce-old-state",True,"resumed-whole-host-receipt")]:
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);status,visible=use(root,m,records,body,tag,prefix,response,anchor,nonce,permit);assert status==want
            if visible:assert (root/"accepted").read_bytes()==data
            rows.append({"case":case,"status":status,"visible":visible})
    return {"evidence_class":evidence,"rows":rows,"restarted_volatile_selector_accepted_reused_nonce":True,
            "fresh_nonce_not_current_state_proof":True,"co_rollback_service_and_expected_head_resumed":True,
            "actual_host_process_restart":True,"secure_monotonic_selector":False,"actual_production_authority":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_SELECTOR_RESTART"),indent=2))
