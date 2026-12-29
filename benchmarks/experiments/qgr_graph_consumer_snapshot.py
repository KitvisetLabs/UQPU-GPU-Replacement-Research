#!/usr/bin/env python3
"""Exact consumed graph output bytes, not mutable source endpoint digest."""
from qgr_graph_sink_receipt import payload
import hashlib,json,os,tempfile
from pathlib import Path
def sha(data):return hashlib.sha256(data).hexdigest()
def consume(path,record,request,cap,case,data,require_owner=False,owner=True):
    if require_owner and owner is not True:return "blocked-owner",None
    if record is None:return "blocked-no-record",None
    if record!=request:return "blocked-scope",None
    if type(cap) is not int or cap<0:return "blocked-unknown-cap",None
    if record["length"]>cap:return "blocked-cap",None
    changed=data[:-1]+bytes([data[-1]^1])
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        if case=="mutate-during-copy":path.write_bytes(changed)
        # Exact bounded private snapshot. No consumer delivery yet.
        with os.fdopen(fd,"rb",closefd=False) as f:snapshot=f.read(cap+1)
        if case=="mutate-during-copy":path.write_bytes(data)
        if len(snapshot)>cap:return "blocked-cap",None
        if len(snapshot)!=record["length"] or sha(snapshot)!=record["sha256"]:return "blocked-consumed-bytes",None
        if case=="mutate-after-copy":path.write_bytes(changed)
        # Consumer gets only immutable private bytes, never reopens mutable source.
        return "verified-private-bytes",snapshot
    finally:os.close(fd)
def packet(data,evidence,require_owner=False):
    record={"task":"synthetic-all-output","epoch":4,"scope":"alpha","length":len(data),"sha256":sha(data)}
    cases=[("normal","verified-private-bytes"),("wrong-scope","blocked-scope"),("unknown-record","blocked-no-record"),
           ("unknown-cap","blocked-unknown-cap"),("short-cap","blocked-cap"),("oversize-source","blocked-cap"),
           ("mutate-during-copy","blocked-consumed-bytes"),("mutate-after-copy","verified-private-bytes")]
    if require_owner:cases.append(("no-owner","blocked-owner"))
    rows=[]
    for case,want in cases:
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"output";path.write_bytes(data);request=record;trusted=record;cap=len(data)
            if case=="wrong-scope":request={**record,"scope":"beta"}
            if case=="unknown-record":trusted=None
            if case=="unknown-cap":cap=None
            if case=="short-cap":cap=len(data)-1
            if case=="oversize-source":path.write_bytes(data+b"!")
            status,result=consume(path,trusted,request,cap,case,data,require_owner,case!="no-owner")
            assert status==want
            if result is not None:assert result==data
            else:assert status!="verified-private-bytes"
            if case=="mutate-during-copy":assert path.read_bytes()==data and result is None
            if case=="mutate-after-copy":assert path.read_bytes()!=data and result==data
            rows.append({"case":case,"status":status,"delivered_bytes":len(result) if result is not None else 0,
                         "delivered_sha256":sha(result) if result is not None else None})
    return {"evidence_class":evidence,"rows":rows,"fixture_bytes":len(data),"cap_bytes":len(data),
            "actual_peak_memory":None,"continuous_source_immutability":False,"native_devices":0,"real_user_data":0,
            "actual_concurrent_process_race":False,"trusted_scope_fixture_only":True}

if __name__=="__main__":print(json.dumps(packet(payload(),"ACTUAL_HOST_GRAPH_CONSUMED_BYTES_GATE"),indent=2))
