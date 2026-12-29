#!/usr/bin/env python3
"""Actual indexed graph output private staging and final receipt."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin,sha
import hashlib,json,os,tempfile,copy
from pathlib import Path
def stage(root,m,expected_pin,scope,chunk_cap,quota,records,final_permitted,inject_sync_fault=False):
    if pin(m)!=expected_pin or m["scope"]!=scope:return "blocked-scope-or-pin",0
    if type(chunk_cap) is not int or chunk_cap<=0 or type(quota) is not int or quota<m["whole_length"]:return "blocked-cap-or-quota",0
    pending=root/"pending";target=root/"accepted";count=0;total=0;whole=hashlib.sha256();linked=False
    try:
        with pending.open("xb") as out:
            for i,b in records:
                if type(i) is not int or i!=count or count>=len(m["chunks"]):return "blocked-index",total
                row=m["chunks"][count]
                if len(b)>chunk_cap or total+len(b)>quota:return "blocked-cap-or-quota",total
                if row["index"]!=i or row["length"]!=len(b) or row["sha256"]!=sha(b):return "blocked-chunk",total
                out.write(b);whole.update(b);total+=len(b);count+=1
            if count!=len(m["chunks"]):return "incomplete",total
            if total!=m["whole_length"] or whole.hexdigest()!=m["whole_sha256"]:return "blocked-whole",total
            out.flush();os.fsync(out.fileno())
        audit=hashlib.sha256()
        with pending.open("rb") as inp:
            for b in iter(lambda:inp.read(chunk_cap),b""):audit.update(b)
        if audit.hexdigest()!=m["whole_sha256"]:return "blocked-readback",total
        if final_permitted is not True:return "blocked-final-receipt",total
        try:os.link(pending,target)
        except FileExistsError:return "existing-target-unresolved",total
        linked=True;pending.unlink()
        fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
        try:
            if inject_sync_fault:raise OSError("injected directory sync error")
            os.fsync(fd)
        finally:os.close(fd)
        return "whole-host-receipt",total
    except OSError:return ("visible-durability-unconfirmed" if linked else "pre-publication-failure"),total
    finally:
        if pending.exists():pending.unlink()
def packet(data,expected,scope,expected_manifest,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==expected_manifest
    rows=[]
    for case,want in [("normal","whole-host-receipt"),("missing-last","incomplete"),("wrong-last","blocked-chunk"),
        ("duplicate-last","blocked-index"),("wrong-whole","blocked-whole"),("unknown-quota","blocked-cap-or-quota"),
        ("one-byte-short-quota","blocked-cap-or-quota"),("final-revoked","blocked-final-receipt"),
        ("existing-target","existing-target-unresolved"),("post-link-sync-fault","visible-durability-unconfirmed")]:
        mm=copy.deepcopy(m);pp=expected_manifest;rr=list(records);quota=len(data)
        if case=="missing-last":rr=rr[:-1]
        if case=="wrong-last":i,b=rr[-1];rr[-1]=(i,bytes([b[0]^1])+b[1:])
        if case=="duplicate-last":rr.append(rr[-1])
        if case=="wrong-whole":mm["whole_sha256"]="0"*64;pp=pin(mm)
        if case=="unknown-quota":quota=None
        if case=="one-byte-short-quota":quota=len(data)-1
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);target=root/"accepted"
            if case=="existing-target":target.write_bytes(b"prior")
            status,staged=stage(root,mm,pp,scope,128,quota,iter(rr),case!="final-revoked",case=="post-link-sync-fault")
            assert status==want,(case,status);assert not (root/"pending").exists()
            if case in ("normal","post-link-sync-fault"):assert target.read_bytes()==data
            elif case=="existing-target":assert target.read_bytes()==b"prior"
            else:assert not target.exists()
            rows.append({"case":case,"status":status,"staged_bytes":staged,"visible":target.exists(),"whole_receipt_accepted":status=="whole-host-receipt"})
    return {"evidence_class":evidence,"manifest_sha256":expected_manifest,"whole_bytes":len(data),"rows":rows,
            "chunk_cap_bytes":128,"actual_peak_memory":None,"native_devices":0,"actual_crash_durability":False,"real_user_data":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_INDEXED_CHUNK_STAGING"),indent=2))
