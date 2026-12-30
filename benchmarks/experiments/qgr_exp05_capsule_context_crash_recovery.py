#!/usr/bin/env python3
"""Actual child process exits before/after synthetic capsule context commit."""
import hashlib,json,os,sqlite3,subprocess,sys,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,load,admit,digest
from qgr_exp05_scoped_receipt_capsule import header
from qgr_exp05_capsule_context_replay import CAP_ARCHIVE,CAP_BLOB,context,canonical
from qgr_exp05_concurrent_capsule_context import consume_atomic
def caps():
    a=CAP_ARCHIVE.read_bytes();assert hashlib.sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==CAP_BLOB
    return {r["selected"]:r for r in json.loads(a)["rows"]}
def child(dbpath,capfile,count,nonce,phase):
    cap=caps()[count];blob=Path(capfile).read_bytes();assert len(blob)==cap["capsule_bytes"] and digest(blob)==cap["capsule_sha256"]
    x=context(nonce,cap);db=sqlite3.connect(dbpath);db.execute("begin immediate")
    db.execute("insert into consumed values(?,?)",(nonce,digest(canonical(x))))
    if phase=="after-commit":db.commit()
    os._exit(17)
def packet():
    pins=load(ARCHIVE.read_bytes());n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);wire=codec(b,64,56,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";w=Path(tmp)/"w";o=Path(tmp)/"out";capfile=Path(tmp)/"cap";dbpath=Path(tmp)/"ledger.db";r.write_bytes(raw);w.write_bytes(wire)
        db=sqlite3.connect(dbpath);db.execute("create table consumed(nonce text primary key,context_sha text not null)");db.commit();db.close()
        for count,cap in caps().items():
            idx=[i*n//count for i in range(count)];assert admit(r,w,idx,n,56,pins[count],o)==pins[count]["output_bytes"]
            blob=header(pins[count])+o.read_bytes();o.unlink();capfile.write_bytes(blob)
            for phase in ("before-commit","after-commit"):
                nonce=f"{count}-{phase}";proc=subprocess.run([sys.executable,__file__,"--child",str(dbpath),str(capfile),str(count),nonce,phase],check=False);assert proc.returncode==17
                x=context(nonce,cap);db=sqlite3.connect(dbpath)
                persisted=db.execute("select count(*) from consumed where nonce=?",(nonce,)).fetchone()[0]
                assert persisted==(phase=="after-commit")
                assert consume_atomic(db,x,x,blob,cap,3)=="scope-denied"
                retry=consume_atomic(db,x,x,blob,cap,2);assert retry==("historical-existing" if persisted else "synthetic-new")
                replay=consume_atomic(db,x,x,blob,cap,2);assert replay=="historical-existing";db.close()
                rows.append(dict(selected=count,phase=phase,child_exit=proc.returncode,persisted_after_exit=bool(persisted),retry=retry,replay=replay,stale_denied=True,real_permission=False))
        db=sqlite3.connect(dbpath);total=db.execute("select count(*) from consumed").fetchone()[0];db.close();assert total==4
    return dict(evidence_class="ACTUAL_HOST_CAPSULE_CONTEXT_CRASH_RECOVERY",rows=rows,ledger_rows=total,protected_ledger_or_selector=False,power_loss_tested=False,external_authority=False,qpu_runs=0)
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--child":child(sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6])
    else:print(json.dumps(packet(),indent=2))
