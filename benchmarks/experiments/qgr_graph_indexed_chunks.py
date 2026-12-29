#!/usr/bin/env python3
"""Indexed chunk commitment for exact synthetic graph output."""
from qgr_graph_sink_receipt import payload
import hashlib,json,copy
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(x):return sha(json.dumps(x,sort_keys=True,separators=(",",":")).encode())
def fixture(data,expected,scope):
    assert sha(data)==expected
    chunks=[data[i:i+128] for i in range(0,len(data),128)]
    manifest={"scope":scope,"whole_length":len(data),"whole_sha256":expected,
              "chunks":[{"index":i,"length":len(b),"sha256":sha(b)} for i,b in enumerate(chunks)]}
    return manifest,list(enumerate(chunks))
def verify(manifest,expected_pin,scope,cap,records):
    if expected_pin is None or pin(manifest)!=expected_pin:return "blocked-manifest",0
    if manifest["scope"]!=scope:return "blocked-scope",0
    if type(cap) is not int or cap<1:return "blocked-cap",0
    rows=manifest["chunks"];whole=hashlib.sha256();count=0;total=0
    for i,b in records:
        if type(i) is not int or i!=count or count>=len(rows):return "blocked-index",count
        row=rows[count]
        if len(b)>cap:return "blocked-cap",count
        if row["index"]!=i or len(b)!=row["length"] or sha(b)!=row["sha256"]:return "blocked-chunk",count
        whole.update(b);total+=len(b);count+=1
    if count!=len(rows):return "incomplete-chunks",count
    if total!=manifest["whole_length"] or whole.hexdigest()!=manifest["whole_sha256"]:return "blocked-whole",count
    return "whole-task-verified",count
def packet(data,expected,scope,evidence):
    m,chunks=fixture(data,expected,scope);trusted=pin(m);rows=[]
    for case,want in [("normal","whole-task-verified"),("missing-last","incomplete-chunks"),("duplicate","blocked-index"),
                      ("reordered","blocked-index"),("wrong-bytes","blocked-chunk"),("wrong-length","blocked-chunk"),
                      ("wrong-index","blocked-index"),("unknown-cap","blocked-cap"),("cap-too-small","blocked-cap"),
                      ("wrong-scope","blocked-scope"),("wrong-manifest-pin","blocked-manifest"),("unknown-manifest-pin","blocked-manifest"),
                      ("all-chunks-valid-wrong-whole","blocked-whole")]:
        mm=copy.deepcopy(m);ss=scope;pp=trusted;cap=128;cc=list(chunks)
        if case=="missing-last":cc=cc[:-1]
        if case=="duplicate":cc=[cc[0],cc[0]]+cc[1:]
        if case=="reordered":cc[0],cc[1]=cc[1],cc[0]
        if case=="wrong-bytes":cc[0]=(0,bytes([cc[0][1][0]^1])+cc[0][1][1:])
        if case=="wrong-length":cc[0]=(0,cc[0][1][:-1])
        if case=="wrong-index":cc[0]=(True,cc[0][1])
        if case=="unknown-cap":cap=None
        if case=="cap-too-small":cap=127
        if case=="wrong-scope":ss="other-scope"
        if case=="wrong-manifest-pin":pp="0"*64
        if case=="unknown-manifest-pin":pp=None
        if case=="all-chunks-valid-wrong-whole":mm["whole_sha256"]="0"*64;pp=pin(mm)
        status,n=verify(mm,pp,ss,cap,iter(cc));assert status==want,(case,status)
        rows.append({"case":case,"status":status,"verified_chunks":n,"whole_task_accepted":status=="whole-task-verified"})
    return {"evidence_class":evidence,"manifest_sha256":trusted,"whole_sha256":expected,"whole_bytes":len(data),
            "chunk_count":len(chunks),"chunk_cap_bytes":128,"rows":rows,"trusted_manifest_fixture_only":True,
            "native_devices":0,"actual_peak_memory":None,"actual_model_runs":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","ACTUAL_HOST_GRAPH_INDEXED_CHUNK_COMMITMENT"),indent=2))
