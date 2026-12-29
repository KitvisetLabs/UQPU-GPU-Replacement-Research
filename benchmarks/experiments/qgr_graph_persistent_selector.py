#!/usr/bin/env python3
"""Actual persistent local selector ledger across process restart."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head
from qgr_graph_local_selector_ipc import mac,verify,ask,stop
import json,multiprocessing as mp,os,sqlite3,tempfile
from pathlib import Path
def init(path,head):
    db=sqlite3.connect(path)
    try:
        with db:
            db.execute("CREATE TABLE state(id INTEGER PRIMARY KEY CHECK(id=1),head TEXT,revoked INTEGER)")
            db.execute("INSERT INTO state VALUES(1,?,0)",(json.dumps(head,sort_keys=True),))
            db.execute("CREATE TABLE used(scope TEXT,nonce TEXT,PRIMARY KEY(scope,nonce))")
    finally:db.close()
def handle(path,req):
    body={"nonce":req.get("nonce"),"scope":req.get("scope"),"head":None}
    if not Path(path).is_file():return {**body,"status":"blocked-unavailable"}
    db=sqlite3.connect(path)
    try:
        with db:
            db.execute("BEGIN IMMEDIATE")
            head,revoked=db.execute("SELECT head,revoked FROM state WHERE id=1").fetchone();head=json.loads(head)
            if req["op"]=="revoke":
                db.execute("UPDATE state SET revoked=1 WHERE id=1");return {"status":"revoked"}
            if revoked:return {**body,"status":"blocked-revoked"}
            if req["scope"]!=head["scope"]:return {**body,"status":"blocked-scope"}
            try:db.execute("INSERT INTO used VALUES(?,?)",(req["scope"],req["nonce"]))
            except sqlite3.IntegrityError:return {**body,"status":"blocked-replay"}
            return {**body,"status":"selector-replied","head":head}
    finally:db.close()
def worker(conn,path):
    try:
        while True:
            req=conn.recv()
            if req["op"]=="stop":break
            body=handle(path,req)
            if req["op"]=="revoke":conn.send(body)
            else:conn.send({"body":body,"mac":mac(body),"worker_pid":os.getpid()})
    finally:conn.close()
def start_db(path):
    ctx=mp.get_context("spawn");parent,child=ctx.Pipe();proc=ctx.Process(target=worker,args=(child,str(path)));proc.start();child.close()
    return parent,proc
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    b,_,_=make(m,records,3,"current");head=expected_head(b);rows=[]
    def row(label,res,nonce,want):
        status=verify(res,scope,nonce,head);assert status==want,(label,status)
        rows.append({"case":label,"status":status,"task_authorized":False})
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"selector.db";init(path,head);old=path.read_bytes()
        conn,proc=start_db(path)
        try:row("first",ask(conn,scope,"nonce-1"),"nonce-1","selector-evidence-only")
        finally:stop(conn,proc)
        conn,proc=start_db(path)
        try:
            row("replay-after-restart",ask(conn,scope,"nonce-1"),"nonce-1","blocked-replay")
            row("new-nonce-after-restart",ask(conn,scope,"nonce-2"),"nonce-2","selector-evidence-only")
            conn.send({"op":"revoke"});assert conn.poll(5) and conn.recv()["status"]=="revoked"
        finally:stop(conn,proc)
        conn,proc=start_db(path)
        try:row("revoked-after-restart",ask(conn,scope,"nonce-3"),"nonce-3","blocked-revoked")
        finally:stop(conn,proc)
        path.write_bytes(old)
        conn,proc=start_db(path)
        try:row("rolled-back-ledger-reused-nonce",ask(conn,scope,"nonce-1"),"nonce-1","selector-evidence-only")
        finally:stop(conn,proc)
        conn,proc=start_db(Path(d)/"missing.db")
        try:row("missing-ledger",ask(conn,scope,"nonce-4"),"nonce-4","blocked-unavailable")
        finally:stop(conn,proc)
    return {"evidence_class":evidence,"rows":rows,"actual_sqlite_version":sqlite3.sqlite_version,
            "actual_process_restart":True,"ordinary_ledger_rollback_revives_selector_evidence":True,
            "production_peer_authenticated":False,"secure_monotonic_state":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_PERSISTENT_SELECTOR_LEDGER"),indent=2))
