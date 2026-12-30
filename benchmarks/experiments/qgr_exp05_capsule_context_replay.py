#!/usr/bin/env python3
"""Prior scoped capsule bytes versus one-use synthetic request context."""
import hashlib,json,sqlite3,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_observed_pin_replication import ROOT,ARCHIVE,load,admit,digest
from qgr_exp05_scoped_receipt_capsule import header
CAP_ARCHIVE=ROOT/"benchmarks/results/qgr-exp05-scoped-receipt-capsule-2026-12-30.json"
CAP_BLOB="4622c22a1dc731ee375fc1099f8ea8975a7a04d9"
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def context(nonce,cap,epoch=2,consumer="fixture-consumer"):
    return dict(nonce=nonce,epoch=epoch,consumer=consumer,selected=cap["selected"],capsule_sha256=cap["capsule_sha256"])
def consume(db,candidate,expected,blob,cap,epoch):
    if expected is None or epoch is None or canonical(candidate)!=canonical(expected):return "context-denied"
    if candidate["epoch"]!=epoch or candidate["selected"]!=cap["selected"] or candidate["capsule_sha256"]!=cap["capsule_sha256"]:return "scope-denied"
    if len(blob)!=cap["capsule_bytes"] or digest(blob)!=cap["capsule_sha256"]:return "capsule-denied"
    key=digest(canonical(expected))
    with db:
        existing=db.execute("select context_sha from consumed where nonce=?",(candidate["nonce"],)).fetchone()
        if existing:return "historical-existing" if existing[0]==key else "nonce-conflict"
        db.execute("insert into consumed values(?,?)",(candidate["nonce"],key))
    return "synthetic-new"
def packet():
    archive=CAP_ARCHIVE.read_bytes();assert hashlib.sha1(f"blob {len(archive)}\0".encode()+archive).hexdigest()==CAP_BLOB
    caps={r["selected"]:r for r in json.loads(archive)["rows"]};pins=load(ARCHIVE.read_bytes());assert pins
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,56,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);p.write_bytes(w)
        db=sqlite3.connect(Path(tmp)/"ledger.db");db.execute("create table consumed(nonce text primary key,context_sha text not null)")
        for count,cap in caps.items():
            pin=pins[count];idx=[i*n//count for i in range(count)];assert admit(r,p,idx,n,56,pin,o)==pin["output_bytes"]
            blob=header(pin)+o.read_bytes();o.unlink();assert digest(blob)==cap["capsule_sha256"]
            x=context(f"fixture-{count}",cap);y=context(f"fixture-{count}-new",cap)
            cases=[
              ("exact",x,x,blob,2,"synthetic-new"),
              ("replay",x,x,blob,2,"historical-existing"),
              ("missing-context",x,None,blob,2,"context-denied"),
              ("wrong-consumer",{**x,"consumer":"other"},x,blob,2,"context-denied"),
              ("stale",x,x,blob,3,"scope-denied"),
              ("tampered",y,y,blob+b"x",2,"capsule-denied"),
              ("nonce-conflict",{**x,"consumer":"other"},{**x,"consumer":"other"},blob,2,"nonce-conflict"),
              ("independent-fixture-request",y,y,blob,2,"synthetic-new"),
            ]
            for name,c,e,v,epoch,want in cases:
                result=consume(db,c,e,v,cap,epoch);assert result==want
                rows.append(dict(selected=count,case=name,result=result,capsule_sha256=cap["capsule_sha256"],real_permission=False))
        count=db.execute("select count(*) from consumed").fetchone()[0];assert count==4;db.close()
    return dict(evidence_class="ACTUAL_HOST_CAPSULE_CONTEXT_REPLAY",rows=rows,synthetic_new_count=count,prior_capsule_git_blob=CAP_BLOB,protected_context_or_ledger=False,external_authority=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
