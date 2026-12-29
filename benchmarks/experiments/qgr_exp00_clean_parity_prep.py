#!/usr/bin/env python3
"""Explicit feasible parity-state prep using clean vertex scratch CNOTs."""
import json
import hashlib
from pathlib import Path
from uqpu.parity_encoding import build_parity_encoding
def require(ok,msg):
    if not ok:raise ValueError(msg)
def forest(n,edges):
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        adj[u].append((v,i));adj[v].append((u,i))
    paths={}
    for root in range(n):
        if root in paths:continue
        paths[root]=()
        q=[root]
        for v in q:
            for w,e in sorted(adj[v]):
                if w not in paths:paths[w]=paths[v]+(e,);q.append(w)
    return paths
def schedule(n,edges):
    paths=forest(n,edges);vertices=[v for v in range(n) if paths[v]]
    index={v:i for i,v in enumerate(vertices)};q=len(vertices)
    compute=[(index[v],q+e) for e,uv in enumerate(edges) for v in uv if v in index]
    uncompute=[(q+e,index[v]) for v in vertices for e in paths[v]]
    return vertices,compute,uncompute
def run(ops,s):
    for control,target in ops:
        if s>>control&1:s^=1<<target
    return s
def packet(raw):
    manifest=json.loads(raw);rows=[];negative=0
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        n=g["vertex_count"];edges=[tuple(x) for x in g["edges"]];m=len(edges)
        enc=build_parity_encoding(n,edges)
        vertices,compute,uncompute=schedule(n,edges);q=len(vertices);mask=(1<<q)-1
        gates=compute+uncompute;support=set();defect=False
        for i in range(1<<q):
            bits=[0]*n
            for j,v in enumerate(vertices):bits[v]=(i>>j)&1
            z=tuple(bits[u]^bits[v] for u,v in edges)
            require(enc.encode_logical(bits)==z,"encoding")
            out=run(gates,i)
            require(out&mask==0 and out>>q==sum(b<<i for i,b in enumerate(z)),"prep or scratch mismatch")
            require(run(reversed(gates),out)==i,"inverse")
            support.add(out>>q)
            if uncompute and run(compute+uncompute[1:],i)&mask:defect=True
        require(len(support)==1<<q,"uniform quotient support")
        all_feasible={i for i in range(1<<m) if enc.is_valid_physical(tuple((i>>j)&1 for j in range(m)))}
        require(support==all_feasible,"incomplete support")
        require(defect,"omitted uncompute not detected");negative+=1
        rows.append({"id":g["id"],"split":g["split"],"edge_register_width":m,
            "logical_scratch_width":q,"basis_columns":1<<q,"logical_H":q,
            "logical_compute_CNOT":len(compute),"logical_uncompute_CNOT":len(uncompute),
            "support_equal_feasible":True,"native_gate_count":None,"physical_qubits":None})
    return {"evidence_class":"EXACT_ABSTRACT_CLEAN_PARITY_PREPARATION",
            "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"cases":rows,
            "basis_columns":sum(r["basis_columns"] for r in rows),"omitted_uncompute_defects_detected":negative,
            "test_split_touched":False,"qpu_runs":0,"sdk_runs":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
