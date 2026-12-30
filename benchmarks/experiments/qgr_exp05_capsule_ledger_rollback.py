#!/usr/bin/env python3
"""Actual SQLite backup/restore falsifies ordinary ledger nonrollback."""
import hashlib,json,sqlite3,tempfile
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,load,admit,digest
from qgr_exp05_scoped_receipt_capsule import header
from qgr_exp05_capsule_context_replay import context,canonical
from qgr_exp05_capsule_context_crash_recovery import caps
from qgr_exp05_concurrent_capsule_context import consume_atomic
def backup(source,target):
    a=sqlite3.connect(source);b=sqlite3.connect(target);a.backup(b);b.close();a.close()
def guarded(db,c,blob,cap,witness):
    if witness is None:return "independent-state-unknown"
    live=db.execute("select context_sha from consumed where nonce=?",(c["nonce"],)).fetchone()
    if (live[0] if live else None)!=witness.get(c["nonce"]):return "independent-state-mismatch"
    return consume_atomic(db,c,c,blob,cap,2)
def packet():
    pins=load(ARCHIVE.read_bytes());n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);wire=codec(b,64,56,64);rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";w=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);w.write_bytes(wire)
        for count,cap in caps().items():
            idx=[i*n//count for i in range(count)];assert admit(r,w,idx,n,56,pins[count],o)==pins[count]["output_bytes"];blob=header(pins[count])+o.read_bytes();o.unlink()
            live=Path(tmp)/f"live-{count}";snapshot=Path(tmp)/f"old-{count}";restored=Path(tmp)/f"restored-{count}"
            db=sqlite3.connect(live);db.execute("create table consumed(nonce text primary key,context_sha text not null)");db.commit();db.close()
            backup(live,snapshot);x=context(f"fixture-{count}",cap);ordinary_witness={}
            db=sqlite3.connect(live);assert guarded(db,x,blob,cap,ordinary_witness)=="synthetic-new";db.close()
            ordinary_witness[x["nonce"]]=digest(canonical(x))
            db=sqlite3.connect(live);assert guarded(db,x,blob,cap,ordinary_witness)=="historical-existing";db.close()
            backup(snapshot,restored);db=sqlite3.connect(restored)
            assert guarded(db,x,blob,cap,None)=="independent-state-unknown"
            assert guarded(db,x,blob,cap,ordinary_witness)=="independent-state-mismatch"
            assert consume_atomic(db,x,x,blob,cap,2)=="synthetic-new";db.close()
            backup(snapshot,restored);db=sqlite3.connect(restored)
            assert guarded(db,x,blob,cap,{})=="synthetic-new";db.close()
            rows.append(dict(selected=count,actual_snapshot_restore=True,normal_replay_historical=True,unknown_witness_denied=True,retained_witness_detects_rollback=True,naive_rollback_allows_new=True,co_rollback_allows_new=True,real_permission=False))
    return dict(evidence_class="ACTUAL_HOST_CAPSULE_LEDGER_ROLLBACK",rows=rows,protected_witness=False,protected_ledger=False,external_authority=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
