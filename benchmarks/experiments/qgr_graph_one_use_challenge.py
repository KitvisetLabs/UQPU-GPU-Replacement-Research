#!/usr/bin/env python3
"""SQLite one-use challenge for graph fresh attempt; ordinary ledger can roll back."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make
from qgr_graph_fresh_attempt import begin
import json,sqlite3,tempfile
from pathlib import Path
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"))
def init(path,challenge):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE permit(id TEXT PRIMARY KEY,body TEXT,used INTEGER CHECK(used IN (0,1)))")
        db.execute("INSERT INTO permit VALUES(?,?,0)",(challenge["new_attempt"],canon(challenge)))
def redeem(path,request,approved):
    if approved is not True:return "blocked-approval"
    if not path.is_file():return "blocked-unknown-ledger"
    with sqlite3.connect(path) as db:
        row=db.execute("UPDATE permit SET used=1 WHERE id=? AND body=? AND used=0",
                       (request["new_attempt"],canon(request)))
        return "redeemed" if row.rowcount==1 else "blocked-replay-or-scope"
def attempt(root,ledger,m,records,old,op,challenge,request,approved,permit):
    status=redeem(ledger,request,approved)
    if status!="redeemed":return status,False
    (root/"quarantined-prefix").write_bytes(op)
    status=begin(root,m,records,old,challenge,request,None,approved,m["whole_length"],permit)
    assert (root/"quarantined-prefix").read_bytes()==op
    return status,(root/"fresh"/"accepted").exists()
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    old,_,op=make(m,records,3,"prior-attempt")
    challenge={"scope":scope,"prior_attempt":"prior-attempt","new_attempt":"one-use-fixture","intent":"rerun-from-zero"}
    rows=[]
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);ledger=root/"permit.db";init(ledger,challenge);unspent=ledger.read_bytes()
        cases=[("wrong-scope",{**challenge,"scope":"other"},True,True,"blocked-replay-or-scope"),
               ("no-approval",challenge,False,True,"blocked-approval"),
               ("first",challenge,True,True,"resumed-whole-host-receipt"),
               ("replay",challenge,True,True,"blocked-replay-or-scope")]
        for lab,request,approved,permit,want in cases:
            r=root/lab;r.mkdir();status,visible=attempt(r,ledger,m,records,old,op,challenge,request,approved,permit)
            assert status==want and visible==(lab=="first");rows.append({"case":lab,"status":status,"visible":visible})
        ledger.write_bytes(unspent)
        r=root/"ledger-rollback";r.mkdir();status,visible=attempt(r,ledger,m,records,old,op,challenge,challenge,True,True)
        assert status=="resumed-whole-host-receipt" and visible;rows.append({"case":"ledger-rollback","status":status,"visible":visible})
        ledger2=root/"revoke.db";init(ledger2,challenge)
        for lab,permit,want in [("late-revoked",False,"blocked-final-permit"),("retry-after-revoke",True,"blocked-replay-or-scope")]:
            r=root/lab;r.mkdir();status,visible=attempt(r,ledger2,m,records,old,op,challenge,challenge,True,permit)
            assert status==want and not visible;rows.append({"case":lab,"status":status,"visible":visible})
        assert redeem(root/"absent.db",challenge,True)=="blocked-unknown-ledger"
        rows.append({"case":"missing-ledger","status":"blocked-unknown-ledger","visible":False})
    return {"evidence_class":evidence,"rows":rows,"actual_sqlite_version":sqlite3.sqlite_version,
            "ordinary_ledger_rollback_replay_succeeded":True,"secure_monotonic_storage":False,"production_owner_authority":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_ONE_USE_CHALLENGE"),indent=2))
