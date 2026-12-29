#!/usr/bin/env python3
"""Resumed exact graph publication and sync-uncertain receipt."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin,sha
from qgr_graph_scoped_resume import checkpoint,resume
import hashlib,json,os,tempfile
from pathlib import Path
def reconcile(root,request,expected,permit,inject=False):
    if permit is not True:return "blocked-final-permit"
    if expected is None or request!=expected:return "blocked-scope"
    target=root/"accepted"
    if not target.exists():return "missing-output"
    with target.open("rb") as f:
        if sha(f.read())!=expected["whole_sha256"]:return "blocked-digest"
        os.fsync(f.fileno());fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
        try:
            if inject:raise OSError("injected reconcile sync failure")
            os.fsync(fd)
        except OSError:return "visible-durability-unconfirmed"
        finally:os.close(fd)
        f.seek(0)
        if sha(f.read())!=expected["whole_sha256"]:return "blocked-digest"
    return "reconciled-host-sync"
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    body,tag,prefix=checkpoint(m,records,3);trust={"scope":scope,"manifest_pin":manifest_pin,"version":2,"next_index":3}
    receipt={"scope":scope,"manifest_pin":manifest_pin,"whole_sha256":expected,"version":2};rows=[]
    for case,want in [("normal","resumed-whole-host-receipt"),("wrong-scope","blocked-scope"),("revoke","blocked-final-permit"),
                      ("post-link-fault","visible-durability-unconfirmed")]:
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"prefix").write_bytes(prefix);t=trust if case!="wrong-scope" else {**trust,"scope":"other"}
            status,n=resume(root,m,t,body,tag,len(prefix)+len(data),iter(records[3:]),case!="revoke",case=="post-link-fault")
            assert status==want;target=root/"accepted";visible=target.exists()
            assert visible==(case in ("normal","post-link-fault"))
            assert (root/"prefix").read_bytes()==prefix and not (root/"new-pending").exists()
            row={"case":case,"status":status,"visible":visible,"host_receipt":status=="resumed-whole-host-receipt"}
            if case=="post-link-fault":
                assert target.read_bytes()==data
                retry,_=resume(root,m,trust,body,tag,len(prefix)+len(data),iter(records[3:]),True)
                assert retry=="existing-unresolved"
                tests=[("wrong-scope",{**receipt,"scope":"other"},True,False,"blocked-scope"),
                       ("revoked",receipt,False,False,"blocked-final-permit"),
                       ("sync-failure",receipt,True,True,"visible-durability-unconfirmed"),
                       ("proper",receipt,True,False,"reconciled-host-sync")]
                row["retry"]=retry;row["reconcile"]=[]
                for lab,request,allowed,inj,w in tests:
                    got=reconcile(root,request,receipt,allowed,inj);assert got==w and target.read_bytes()==data
                    row["reconcile"].append({"case":lab,"status":got})
            rows.append(row)
    return {"evidence_class":evidence,"rows":rows,"prefix_bytes":len(prefix),"whole_bytes":len(data),
            "actual_power_loss":False,"injected_sync_failure":True,"real_owner_authorization":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_RESUMED_PUBLICATION_SYNC"),indent=2))
