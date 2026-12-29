#!/usr/bin/env python3
"""Actual read-only graph receipt review; not independent current authority."""
import hashlib,json,sqlite3,tempfile
from pathlib import Path
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"))
def pin(x):return hashlib.sha256(canon(x).encode()).hexdigest()
def init(path,record):
    db=sqlite3.connect(path)
    try:
        with db:
            db.execute("CREATE TABLE receipt(id INTEGER PRIMARY KEY CHECK(id=1),body TEXT)")
            db.execute("INSERT INTO receipt VALUES(1,?)",(canon(record),))
    finally:db.close()
def update(path,record):
    db=sqlite3.connect(path)
    try:
        with db:db.execute("UPDATE receipt SET body=? WHERE id=1",(canon(record),))
    finally:db.close()
def readonly(path):
    if not path.exists():return None,False
    db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    denied=False
    try:
        body=db.execute("SELECT body FROM receipt WHERE id=1").fetchone()
        try:db.execute("UPDATE receipt SET body='{}' WHERE id=1")
        except sqlite3.OperationalError as e:
            assert "readonly" in str(e).lower();denied=True
        else:raise AssertionError("read-only write unexpectedly allowed")
        return json.loads(body[0]) if body else None,denied
    finally:db.close()
def audit(path,expected_pin,expected_scope):
    r,write_denied=readonly(path)
    if r is None:return "blocked-missing-receipt",write_denied,None
    if expected_pin is None:return "blocked-unknown-pin",write_denied,None
    if r["scope"]!=expected_scope:return "blocked-scope",write_denied,None
    if pin(r)!=expected_pin:return "blocked-receipt-pin",write_denied,None
    return "review-only-"+r["status"],write_denied,r["version"]
def packet(scope,whole_sha,evidence):
    old={"scope":scope,"version":1,"status":"permitted-fixture","whole_sha256":whole_sha}
    current={**old,"version":2,"status":"revoked-fixture"}
    rows=[]
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);path=root/"receipt.db";init(path,old);snapshot=path.read_bytes()
        update(path,current)
        def row(case,p,pin_,ss,want):
            status,denied,version=audit(p,pin_,ss);assert status==want and (denied or not p.exists())
            rows.append({"case":case,"status":status,"sqlite_readonly_write_denied":denied,"reviewed_version":version,
                         "action_authorized":False})
        row("current-revoked",path,pin(current),scope,"review-only-revoked-fixture")
        row("unknown-pin",path,None,scope,"blocked-unknown-pin")
        row("wrong-scope",path,pin(current),"other","blocked-scope")
        row("missing-receipt",root/"missing.db",pin(current),scope,"blocked-missing-receipt")
        # Valid external writer can alter receipt even though the reader is read-only.
        update(path,{**current,"whole_sha256":"0"*64})
        row("changed-by-external-writer",path,pin(current),scope,"blocked-receipt-pin")
        path.write_bytes(snapshot)
        row("stale-snapshot-current-pin",path,pin(current),scope,"blocked-receipt-pin")
        row("stale-snapshot-stale-pin",path,pin(old),scope,"review-only-permitted-fixture")
        assert json.loads(readonly(path)[0] and canon(readonly(path)[0]))==old
    return {"evidence_class":evidence,"rows":rows,"actual_sqlite_version":sqlite3.sqlite_version,
            "read_only_connection_is_protected_freshness":False,"actual_production_authority":False,
            "native_devices":0,"action_taken":False}

if __name__=="__main__":print(json.dumps(packet("n12-positive-clique-all-optima-packed-v1","dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","ACTUAL_HOST_GRAPH_READONLY_RECEIPT_EVIDENCE"),indent=2))
