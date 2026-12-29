#!/usr/bin/env python3
"""Exact graph artifact visibility and independently accepted sink receipt."""
import hashlib,itertools,json,math,os,tempfile
from pathlib import Path
N=12;WIDTH=2
def payload():
    # Synthetic balanced positive clique (12 choose 6), exact all-optima encoding.
    return b"".join(sum(1<<i for i in combo).to_bytes(WIDTH,"little") for combo in itertools.combinations(range(N),N//2))
def sync_dir(root,fail=False):
    fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
    try:
        if fail:raise OSError("injected post-link sync failure")
        os.fsync(fd)
    finally:os.close(fd)
def publish(root,data,case):
    stage=root/"pending";target=root/"output";linked=False
    try:
        with stage.open("xb") as f:
            f.write(data);f.flush();os.fsync(f.fileno())
        if case=="pre-link":raise OSError("injected pre-link failure")
        os.link(stage,target);linked=True;stage.unlink()
        sync_dir(root,case=="post-link")
        return "accepted-host-sync"
    except FileExistsError:return "existing-target-unresolved"
    except OSError:return "visible-durability-unconfirmed" if linked else "pre-publication-failure"
    finally:
        if stage.exists():stage.unlink()
def packet():
    data=payload();assert len(data)==WIDTH*math.comb(N,N//2)
    expected=hashlib.sha256(data).hexdigest();rows=[]
    for case,want,visible in [("normal","accepted-host-sync",True),("pre-link","pre-publication-failure",False),
                               ("post-link","visible-durability-unconfirmed",True)]:
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);status=publish(root,data,case);target=root/"output"
            assert status==want and target.exists()==visible and not (root/"pending").exists()
            if visible:assert hashlib.sha256(target.read_bytes()).hexdigest()==expected
            retried=None
            if case=="post-link":
                retried=publish(root,data,"normal");assert retried=="existing-target-unresolved"
            rows.append({"case":case,"status":status,"visible":visible,"retry":retried,"accepted":status=="accepted-host-sync"})
    return {"evidence_class":"ACTUAL_HOST_GRAPH_OUTPUT_VISIBILITY_RECEIPT_CONTROL","count":math.comb(N,N//2),
            "bytes":len(data),"sha256":expected,"rows":rows,"actual_crash_durability":False,"injected_fault":True,"qpu_runs":0,"gpu_runs":0,"test_split_touched":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
