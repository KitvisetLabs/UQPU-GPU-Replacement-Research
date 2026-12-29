#!/usr/bin/env python3
"""Separate SQLite checkpoint head: persistence is not protected freshness."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head,gate
from qgr_graph_scoped_resume import resume
import json,sqlite3,tempfile
from pathlib import Path
def encode(x):return json.dumps(x,sort_keys=True,separators=(",",":"))
def init(path,head):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE state(id INTEGER PRIMARY KEY CHECK(id=1),generation INTEGER,head TEXT)")
        db.execute("INSERT INTO state VALUES(1,1,?)",(encode(head),))
def read(path):
    if not path.is_file():return None
    with sqlite3.connect(path) as db:
        row=db.execute("SELECT generation,head FROM state WHERE id=1").fetchone()
        return (row[0],json.loads(row[1])) if row else None
def advance(path,old_generation,old_head,new_head):
    if old_head["scope"]!=new_head["scope"] or old_head["manifest_pin"]!=new_head["manifest_pin"]:return False
    if new_head["next_index"]<=old_head["next_index"]:return False
    with sqlite3.connect(path) as db:
        result=db.execute("UPDATE state SET generation=generation+1,head=? WHERE id=1 AND generation=? AND head=?",
                          (encode(new_head),old_generation,encode(old_head)))
        return result.rowcount==1
def execute(root,anchor,m,records,body,tag,prefix,permit):
    retained=read(anchor);verdict=gate(body,tag,retained[1] if retained else None)
    if verdict!="head-matched-fixture":return verdict,False
    (root/"prefix").write_bytes(prefix);result,_=resume(root,m,retained[1],body,tag,len(prefix)+m["whole_length"],iter(records[body["next_index"]:]),permit)
    return result,(root/"accepted").exists()
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    old,ot,op=make(m,records,2,"attempt-1");new,nt,np=make(m,records,3,"attempt-2")
    oh,nh=expected_head(old),expected_head(new);rows=[]
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);anchor=root/"independent.db";init(anchor,oh);old_db=anchor.read_bytes()
        assert advance(anchor,1,oh,nh);assert read(anchor)==(2,nh)
        assert not advance(anchor,1,oh,nh) # stale CAS
        assert not advance(anchor,2,nh,oh) # decreasing index
        assert not advance(anchor,2,nh,{**nh,"scope":"other","next_index":4})
        for case,body,tag,prefix,permit,want in [
            ("current",new,nt,np,True,"resumed-whole-host-receipt"),
            ("local-correlated-rollback",old,ot,op,True,"blocked-freshness"),
            ("current-final-revoke",new,nt,np,False,"blocked-final-permit")]:
            local=root/case;local.mkdir();status,vis=execute(local,anchor,m,records,body,tag,prefix,permit)
            assert status==want and vis==(case=="current");rows.append({"case":case,"status":status,"visible":vis})
        local=root/"missing-anchor";local.mkdir();status,vis=execute(local,root/"missing.db",m,records,new,nt,np,True)
        assert status=="blocked-unknown-head" and not vis;rows.append({"case":"missing-anchor","status":status,"visible":vis})
        # Ordinary file-backed database is not a protected monotonic primitive.
        anchor.write_bytes(old_db);assert read(anchor)==(1,oh)
        local=root/"all-rollback";local.mkdir();status,vis=execute(local,anchor,m,records,old,ot,op,True)
        assert status=="resumed-whole-host-receipt" and vis and (local/"accepted").read_bytes()==data
        rows.append({"case":"all-correlated-rollback-including-anchor","status":status,"visible":vis})
    return {"evidence_class":evidence,"rows":rows,"stale_cas_blocked":True,"regression_blocked":True,"wrong_scope_update_blocked":True,
            "actual_sqlite_version":sqlite3.sqlite_version,"secure_monotonic_storage":False,"native_devices":0,"actual_production_authority":False}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_INDEPENDENT_CHECKPOINT_ANCHOR"),indent=2))
