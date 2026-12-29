#!/usr/bin/env python3
"""Exact graph scoped checkpoint prefix resume; isolated synthetic host files."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin,sha
import hashlib,hmac,json,os,tempfile,copy
from pathlib import Path
CK=b"synthetic checkpoint fixture key, not a secret"
def tagged(body):return hmac.new(CK,json.dumps(body,sort_keys=True,separators=(",",":")).encode(),hashlib.sha256).hexdigest()
def checkpoint(m,records,k):
    prefix=b"".join(b for _,b in records[:k])
    body={"scope":m["scope"],"manifest_pin":pin(m),"version":2,"next_index":k,"prefix_length":len(prefix),"prefix_sha256":sha(prefix)}
    return body,tagged(body),prefix
def resume(root,m,trust,body,tag,quota,records,permit,inject_post_link=False):
    if trust is None:return "blocked-unknown-trust",0
    if not hmac.compare_digest(tag,tagged(body)):return "blocked-checkpoint-mac",0
    if body["scope"]!=trust["scope"] or body["manifest_pin"]!=trust["manifest_pin"] or pin(m)!=trust["manifest_pin"]:return "blocked-scope",0
    if type(body["version"]) is not int or body["version"]!=trust["version"] or type(body["next_index"]) is not int or body["next_index"]!=trust["next_index"]:return "blocked-checkpoint-version-or-index",0
    prefix=root/"prefix";stage=root/"new-pending";target=root/"accepted";count=0;total=0;whole=hashlib.sha256();linked=False
    k=body["next_index"]
    if not 0<=k<=len(m["chunks"]):return "blocked-checkpoint-version-or-index",0
    expected_prefix=sum(x["length"] for x in m["chunks"][:k])
    if body["prefix_length"]!=expected_prefix or prefix.stat().st_size!=expected_prefix:return "blocked-prefix-length",0
    if type(quota) is not int or quota<expected_prefix+m["whole_length"]:return "blocked-quota",0
    ph=hashlib.sha256()
    with prefix.open("rb") as src:
        for row in m["chunks"][:k]:
            b=src.read(row["length"])
            if len(b)!=row["length"] or sha(b)!=row["sha256"]:return "blocked-prefix-chunk",0
            ph.update(b)
        if src.read(1) or ph.hexdigest()!=body["prefix_sha256"]:return "blocked-prefix-digest",0
    try:
        with stage.open("xb") as out,prefix.open("rb") as src:
            for row in m["chunks"][:k]:
                b=src.read(row["length"])
                if len(b)!=row["length"] or sha(b)!=row["sha256"]:return "blocked-prefix-chunk",total
                out.write(b);whole.update(b);total+=len(b);count+=1
            for i,b in records:
                if type(i) is not int or i!=count or count>=len(m["chunks"]):return "blocked-remainder-index",total
                row=m["chunks"][count]
                if len(b)!=row["length"] or sha(b)!=row["sha256"]:return "blocked-remainder-chunk",total
                out.write(b);whole.update(b);total+=len(b);count+=1
            if count!=len(m["chunks"]) or total!=m["whole_length"] or whole.hexdigest()!=m["whole_sha256"]:return "incomplete-whole",total
            out.flush();os.fsync(out.fileno())
        check=hashlib.sha256()
        with stage.open("rb") as src:
            for b in iter(lambda:src.read(128),b""):check.update(b)
        if check.hexdigest()!=m["whole_sha256"]:return "blocked-whole-readback",total
        if permit is not True:return "blocked-final-permit",total
        try:os.link(stage,target)
        except FileExistsError:return "existing-unresolved",total
        linked=True;stage.unlink();fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY)
        try:
            if inject_post_link:raise OSError("injected resumed directory sync failure")
            os.fsync(fd)
        finally:os.close(fd)
        return "resumed-whole-host-receipt",total
    except OSError:return ("visible-durability-unconfirmed" if linked else "pre-publication-failure"),total
    finally:
        if stage.exists():stage.unlink()
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    body,tag,prefix=checkpoint(m,records,3);trust={"scope":scope,"manifest_pin":manifest_pin,"version":2,"next_index":3};rows=[]
    for case,want in [("normal","resumed-whole-host-receipt"),("wrong-scope","blocked-scope"),("wrong-version","blocked-checkpoint-version-or-index"),
        ("replayed-older-index","blocked-checkpoint-version-or-index"),("wrong-mac","blocked-checkpoint-mac"),("unknown-trust","blocked-unknown-trust"),
        ("tampered-prefix","blocked-prefix-chunk"),("truncated-prefix","blocked-prefix-length"),("unknown-quota","blocked-quota"),
        ("one-short-quota","blocked-quota"),("wrong-remainder","blocked-remainder-chunk"),("missing-last","incomplete-whole"),
        ("late-revoke","blocked-final-permit")]:
        bb=copy.deepcopy(body);tt=tag;tr=trust;pre=prefix;rem=records[3:];quota=len(data)+len(prefix)
        if case=="wrong-scope":bb["scope"]="other";tt=tagged(bb)
        if case=="wrong-version":bb["version"]=1;tt=tagged(bb)
        if case=="replayed-older-index":bb,tt,pre=checkpoint(m,records,2);rem=records[2:]
        if case=="wrong-mac":tt="0"*64
        if case=="unknown-trust":tr=None
        if case=="tampered-prefix":pre=bytes([pre[0]^1])+pre[1:]
        if case=="truncated-prefix":pre=pre[:-1]
        if case=="unknown-quota":quota=None
        if case=="one-short-quota":quota-=1
        if case=="wrong-remainder":i,b=rem[0];rem=[(i,bytes([b[0]^1])+b[1:])]+rem[1:]
        if case=="missing-last":rem=rem[:-1]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"prefix").write_bytes(pre)
            status,written=resume(root,m,tr,bb,tt,quota,iter(rem),case!="late-revoke")
            assert status==want,(case,status);assert (root/"prefix").read_bytes()==pre and not (root/"new-pending").exists()
            target=root/"accepted"
            assert target.exists()==(case=="normal")
            if case=="normal":assert target.read_bytes()==data
            rows.append({"case":case,"status":status,"new_staging_bytes":written,"visible":target.exists()})
    return {"evidence_class":evidence,"rows":rows,"prefix_bytes":len(prefix),"whole_bytes":len(data),"peak_stored_payload_budget":len(prefix)+len(data),
            "trusted_checkpoint_fixture_only":True,"actual_crash_durability":False,"native_devices":0,"actual_peak_memory":None}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_SCOPED_CHECKPOINT_RESUME"),indent=2))
