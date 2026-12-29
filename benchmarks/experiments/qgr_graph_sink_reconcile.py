#!/usr/bin/env python3
"""Scope-bound reconciliation of visible but sync-unconfirmed graph artifact."""
import hashlib,json,os,tempfile
from pathlib import Path
from qgr_graph_sink_receipt import payload,publish,sync_dir
def sha(data):return hashlib.sha256(data).hexdigest()
def reconcile(root,attempt,expected,fail=False):
    if expected is None:return "blocked-unknown-receipt"
    if attempt!=expected:return "blocked-scope-mismatch"
    target=root/"output"
    if not target.exists():return "missing-output"
    # Synthetic isolated directory, not a concurrent hostile path model.
    with target.open("rb") as f:
        if sha(f.read())!=expected["sha256"]:return "blocked-digest-mismatch"
        os.fsync(f.fileno())
        try:sync_dir(root,fail)
        except OSError:return "visible-durability-unconfirmed"
        f.seek(0)
        if sha(f.read())!=expected["sha256"]:return "blocked-digest-mismatch"
    return "reconciled-host-sync"
def packet():
    data=payload();expected={"task":"n12-positive-clique-all-optima","encoding":"packed-combination-order","sha256":sha(data)}
    rows=[]
    for case,want in [("normal","reconciled-host-sync"),("wrong-task","blocked-scope-mismatch"),("unknown-receipt","blocked-unknown-receipt"),
                      ("missing-output","missing-output"),("corrupt-bytes","blocked-digest-mismatch"),("repeat-sync-fault","visible-durability-unconfirmed")]:
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);assert publish(root,data,"post-link")=="visible-durability-unconfirmed"
            target=root/"output";attempt=expected;trusted=expected
            if case=="wrong-task":attempt={**expected,"task":"one-witness"}
            if case=="unknown-receipt":trusted=None
            if case=="missing-output":target.unlink()
            if case=="corrupt-bytes":target.write_bytes(data[:-1]+bytes([data[-1]^1]))
            before=target.read_bytes() if target.exists() else None
            status=reconcile(root,attempt,trusted,case=="repeat-sync-fault");assert status==want
            assert (target.read_bytes() if target.exists() else None)==before
            rows.append({"case":case,"status":status,"visible":target.exists(),"accepted":status=="reconciled-host-sync"})
    return {"evidence_class":"ACTUAL_HOST_GRAPH_SCOPED_SINK_RECONCILIATION","rows":rows,"output_bytes":len(data),
            "trusted_receipt_fixture":True,"concurrent_hostile_path_test":False,"actual_power_loss":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
