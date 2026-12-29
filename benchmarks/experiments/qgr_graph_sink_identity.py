#!/usr/bin/env python3
"""Graph artifact path identity and transient mutation counterexample."""
from qgr_graph_sink_receipt import payload
import hashlib,json,os,stat,tempfile
from pathlib import Path
def sha(x):return hashlib.sha256(x).hexdigest()
def ident(st):return (st.st_dev,st.st_ino)
def readfd(fd):
    os.lseek(fd,0,os.SEEK_SET);return b"".join(iter(lambda:os.read(fd,65536),b""))
def check(root,data,case):
    path=root/"accepted";path.write_bytes(data)
    changed=data[:-1]+bytes([data[-1]^1]);expected=sha(data)
    if case=="symlink":
        original=root/"original";path.rename(original);path.symlink_to(original)
    try:fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    except OSError:return {"status":"blocked-open","transient_read":None}
    transient=None
    try:
        before=os.fstat(fd)
        if not stat.S_ISREG(before.st_mode) or sha(readfd(fd))!=expected:return {"status":"blocked-digest","transient_read":None}
        if case in ("replace-other","replace-identical"):
            other=root/"other";other.write_bytes(changed if case=="replace-other" else data);os.replace(other,path)
        if case=="mutate-in-place":path.write_bytes(changed)
        if case=="mutate-restore":
            path.write_bytes(changed);transient=sha(readfd(fd));path.write_bytes(data)
            assert transient!=expected
        os.fsync(fd)
        dirfd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(dirfd)
        finally:os.close(dirfd)
        if ident(os.stat(path,follow_symlinks=False))!=ident(before):status="blocked-path-identity"
        elif sha(readfd(fd))!=expected:status="blocked-final-digest"
        else:status="host-check-passed"
        return {"status":status,"transient_read":transient}
    finally:os.close(fd)
def packet(data,evidence):
    rows=[]
    for case,want in [("normal","host-check-passed"),("replace-other","blocked-path-identity"),
        ("replace-identical","blocked-path-identity"),("symlink","blocked-open"),("mutate-in-place","blocked-final-digest"),
        ("mutate-restore","host-check-passed")]:
        with tempfile.TemporaryDirectory() as d:
            out=check(Path(d),data,case);assert out["status"]==want,(case,out)
            if case=="mutate-restore":assert out["transient_read"] is not None and out["transient_read"]!=sha(data)
            rows.append({"case":case,**out})
    return {"evidence_class":evidence,"bytes":len(data),"expected_sha256":sha(data),"rows":rows,
            "actual_concurrent_process_race":False,"deterministic_interposition":True,"continuous_immutability_proven":False,
            "native_devices":0,"actual_crash_durability":False,"real_user_data":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"ACTUAL_HOST_GRAPH_SINK_PATH_IDENTITY_CONTROL"),indent=2))
