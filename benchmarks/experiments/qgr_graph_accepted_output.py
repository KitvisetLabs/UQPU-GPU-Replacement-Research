#!/usr/bin/env python3
"""Bind exact accepted output to graph identity and requested multiplicity."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
def canonical(d):
    n,e,w,den,_=d
    return hashlib.sha256(json.dumps([n,e,[str(F(v,den)) for v in w]],separators=(",",":")).encode()).hexdigest()
def accept(d,mode,packet,optimum,full):
    if type(packet) is not dict or packet.get("graph_sha256")!=canonical(d):return "wrong-graph"
    if mode not in ("one-witness","all-optima") or packet.get("mode")!=mode:return "wrong-mode"
    labels=packet.get("assignments")
    if type(labels) is not list or not labels:return "invalid-output"
    n,e,w,den,_=d
    if any(type(x) is not str or len(x)!=n or set(x)-{"0","1"} for x in labels):return "invalid-output"
    if len(labels)!=len(set(labels)):return "duplicate-output"
    if mode=="one-witness" and len(labels)!=1:return "wrong-multiplicity"
    if any(F(sum(v*(int(x[a])^int(x[b])) for (a,b),v in zip(e,w)),den)!=optimum for x in labels):return "wrong-objective"
    if mode=="all-optima" and sorted(labels)!=full:return "incomplete-optima"
    return "accepted-exact-output"
def packet(mb,rb):
    m=json.loads(mb,parse_float=F);r=json.loads(rb,parse_float=F);assert r["manifest_sha256"]==hashlib.sha256(mb).hexdigest()
    certs={x["instance_id"]:x for x in r["certificates"]};rows=[]
    for g in m["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g);c=certs[g["id"]];v=F(c["optimum_score"]);a=c["optimal_assignments"];digest=canonical(d)
        p={"graph_sha256":digest,"mode":"one-witness","assignments":[a[0]]}
        q={"graph_sha256":digest,"mode":"all-optima","assignments":a}
        non=next(x for x in exact.strings(range(1<<d[0]),d[0]) if x not in a)
        cases=[(p,"one-witness","accepted-exact-output"),(q,"all-optima","accepted-exact-output"),
               ({**p,"graph_sha256":"0"*64},"one-witness","wrong-graph"),(q,"one-witness","wrong-mode"),
               ({**p,"assignments":a},"one-witness","wrong-multiplicity"),
               ({**p,"assignments":[non],"claimed_score":str(v)},"one-witness","wrong-objective"),
               ({**q,"assignments":a[:-1]},"all-optima","incomplete-optima"),
               ({**q,"assignments":a+[a[0]]},"all-optima","duplicate-output"),
               ({**p,"assignments":["X"*d[0]]},"one-witness","invalid-output")]
        out=[]
        for candidate,mode,want in cases:
            got=accept(d,mode,candidate,v,a);assert got==want,(g["id"],got,want);out.append(got)
        rows.append({"id":g["id"],"graph_sha256":digest,"exact_objective":str(v),"outcomes":out})
    return {"evidence_class":"ACTUAL_HOST_EXACT_OUTPUT_GRAPH_BINDING_CONTROL","rows":rows,"test_split_touched":False,"qpu_runs":0,"gpu_runs":0}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),(root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
