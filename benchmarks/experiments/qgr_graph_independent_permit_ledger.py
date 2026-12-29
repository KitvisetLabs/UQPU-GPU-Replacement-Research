#!/usr/bin/env python3
"""Independent persisted selector and final-permit ledgers."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head
from qgr_graph_scoped_resume import resume
from qgr_graph_local_selector_ipc import ask,verify,stop
from qgr_graph_persistent_selector import init,start_db
import json,sqlite3,tempfile
from pathlib import Path
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"))
def init_permit(path,receipt):
    db=sqlite3.connect(path)
    try:
        with db:
            db.execute("CREATE TABLE permit(id INTEGER PRIMARY KEY CHECK(id=1),receipt TEXT,allowed INTEGER)")
            db.execute("INSERT INTO permit VALUES(1,?,1)",(canonical(receipt),))
    finally:db.close()
def revoke(path):
    db=sqlite3.connect(path)
    try:
        with db:db.execute("UPDATE permit SET allowed=0 WHERE id=1")
    finally:db.close()
def final_check(path,request):
    if not path.is_file():return "blocked-unknown-final-permit"
    db=sqlite3.connect(path)
    try:row=db.execute("SELECT receipt,allowed FROM permit WHERE id=1").fetchone()
    finally:db.close()
    if row is None:return "blocked-unknown-final-permit"
    if row[0]!=canonical(request):return "blocked-final-scope"
    return "fixture-permitted" if row[1]==1 else "blocked-final-revoked"
def use(root,m,records,body,tag,prefix,response,head,nonce,permit_path,request):
    selector=verify(response,m["scope"],nonce,head)
    if selector!="selector-evidence-only":return selector,False
    state=final_check(permit_path,request)
    if state!="fixture-permitted":return state,False
    (root/"prefix").write_bytes(prefix)
    result,_=resume(root,m,head,body,tag,len(prefix)+m["whole_length"],iter(records[body["next_index"]:]),True)
    return result,(root/"accepted").exists()
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    body,tag,prefix=make(m,records,3,"current");head=expected_head(body)
    receipt={"scope":scope,"attempt_id":body["attempt_id"],"checkpoint_sha256":head["checkpoint_sha256"],"whole_sha256":expected}
    rows=[]
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);s=root/"selector.db";p=root/"permit.db";init(s,head);init_permit(p,receipt);sold=s.read_bytes();pold=p.read_bytes()
        def run(label,response,nonce,path,request,want):
            dest=root/label;dest.mkdir();status,vis=use(dest,m,records,body,tag,prefix,response,head,nonce,path,request)
            assert status==want,(label,status);assert vis==(status=="resumed-whole-host-receipt")
            if vis:assert (dest/"accepted").read_bytes()==data
            rows.append({"case":label,"status":status,"visible":vis})
        conn,proc=start_db(s)
        try:
            captured=ask(conn,scope,"nonce-1")
            run("normal-before-revoke",captured,"nonce-1",p,receipt,"resumed-whole-host-receipt")
            conn.send({"op":"revoke"});assert conn.poll(5) and conn.recv()["status"]=="revoked"
        finally:stop(conn,proc)
        revoke(p)
        run("captured-after-final-revoke",captured,"nonce-1",p,receipt,"blocked-final-revoked")
        conn,proc=start_db(s)
        try:run("both-revoked",ask(conn,scope,"nonce-2"),"nonce-2",p,receipt,"blocked-revoked")
        finally:stop(conn,proc)
        s.write_bytes(sold)
        conn,proc=start_db(s)
        try:
            run("selector-only-rollback",ask(conn,scope,"nonce-3"),"nonce-3",p,receipt,"blocked-final-revoked")
            run("missing-permit",ask(conn,scope,"nonce-4"),"nonce-4",root/"none.db",receipt,"blocked-unknown-final-permit")
        finally:stop(conn,proc)
        p.write_bytes(pold);s.write_bytes(sold)
        conn,proc=start_db(s)
        try:
            run("wrong-final-scope",ask(conn,scope,"nonce-5"),"nonce-5",p,{**receipt,"scope":"other"},"blocked-final-scope")
            run("both-ledgers-rollback",ask(conn,scope,"nonce-6"),"nonce-6",p,receipt,"resumed-whole-host-receipt")
        finally:stop(conn,proc)
    return {"evidence_class":evidence,"rows":rows,"actual_sqlite_version":sqlite3.sqlite_version,
            "co_rollback_both_ordinary_ledgers_resumes":True,"actual_production_authority":False,"secure_monotonic_state":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_INDEPENDENT_FINAL_PERMIT_LEDGER"),indent=2))
