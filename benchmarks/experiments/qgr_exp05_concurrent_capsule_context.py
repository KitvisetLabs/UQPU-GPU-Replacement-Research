#!/usr/bin/env python3
"""Actual concurrent connections serialize synthetic capsule context consumption."""
import hashlib,json,sqlite3,tempfile,threading
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,load,admit,digest
from qgr_exp05_scoped_receipt_capsule import header
from qgr_exp05_capsule_context_replay import CAP_ARCHIVE,CAP_BLOB,context,canonical
def consume_atomic(db,c,e,blob,cap,epoch):
    if e is None or canonical(c)!=canonical(e):return "context-denied"
    if c["epoch"]!=epoch or c["selected"]!=cap["selected"] or c["capsule_sha256"]!=cap["capsule_sha256"]:return "scope-denied"
    if len(blob)!=cap["capsule_bytes"] or digest(blob)!=cap["capsule_sha256"]:return "capsule-denied"
    key=digest(canonical(e))
    db.execute("begin immediate")
    try:
        row=db.execute("select context_sha from consumed where nonce=?",(c["nonce"],)).fetchone()
        if row:result="historical-existing" if row[0]==key else "nonce-conflict"
        else:db.execute("insert into consumed values(?,?)",(c["nonce"],key));result="synthetic-new"
        db.commit();return result
    except Exception:db.rollback();raise
def packet():
    a=CAP_ARCHIVE.read_bytes();assert hashlib.sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==CAP_BLOB
    caps={r["selected"]:r for r in json.loads(a)["rows"]};pins=load(ARCHIVE.read_bytes());n=2048
    b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,56,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";dbpath=Path(tmp)/"ledger.db";r.write_bytes(raw);p.write_bytes(w)
        with sqlite3.connect(dbpath) as db:db.execute("create table consumed(nonce text primary key,context_sha text not null)")
        for count,cap in caps.items():
            idx=[i*n//count for i in range(count)];assert admit(r,p,idx,n,56,pins[count],o)==pins[count]["output_bytes"]
            blob=header(pins[count])+o.read_bytes();o.unlink()
            for kind,want in (("same-context",["historical-existing","synthetic-new"]),("conflicting-consumers",["nonce-conflict","synthetic-new"]),("both-stale",["scope-denied","scope-denied"])):
                x=context(f"{count}-{kind}",cap);y={**x,"consumer":"other"} if kind=="conflicting-consumers" else x
                barrier=threading.Barrier(2)
                def worker(c):
                    with sqlite3.connect(dbpath,timeout=10) as db:
                        barrier.wait(timeout=10);return consume_atomic(db,c,c,blob,cap,3 if kind=="both-stale" else 2)
                with ThreadPoolExecutor(max_workers=2) as pool:results=sorted(pool.map(worker,(x,y)))
                assert results==want
                rows.append(dict(selected=count,case=kind,actual_results=results,real_permission=False))
        with sqlite3.connect(dbpath) as db:total=db.execute("select count(*) from consumed").fetchone()[0]
        assert total==4
    return dict(evidence_class="ACTUAL_HOST_CONCURRENT_CAPSULE_CONTEXT",rows=rows,actual_separate_connections=True,ledger_rows=total,protected_ledger_or_selector=False,external_authority=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
