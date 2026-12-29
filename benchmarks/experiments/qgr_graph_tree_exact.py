#!/usr/bin/env python3
"""Tree-specific exact signed MaxCut, constructive linear constraints before output."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
def require(ok,msg):
    if not ok:raise ValueError(msg)
def tree_solve(data):
    n,edges,w,den,adj=data;require(len(edges)==n-1,"not tree edge count")
    seen={0};todo=[0]
    while todo:
        u=todo.pop()
        for v,_ in adj[u]:
            if v not in seen:seen.add(v);todo.append(v)
    require(len(seen)==n,"not connected")
    # Every positive edge wants XOR1, every negative edge XOR0.
    # Zero edges are unconstrained, separate components.
    bits={};components=[]
    for root in range(n):
        if root in bits:continue
        bits[root]=0;todo=[root];component=0
        while todo:
            u=todo.pop();component|=1<<u
            for v,weight in adj[u]:
                if not weight:continue
                wanted=bits[u]^int(weight>0)
                if v in bits:require(bits[v]==wanted,"inconsistent signed constraints")
                else:bits[v]=wanted;todo.append(v)
        components.append(component)
    initial=sum(v<<i for i,v in bits.items());masks=[initial]
    for component in components:masks += [m^component for m in masks]
    return F(sum(max(0,x) for x in w),den),exact.strings(masks,n)
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);ref=json.loads(rb,parse_float=F)
    require(ref["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest")
    certs={r["instance_id"]:r for r in ref["certificates"]};rows=[];rejected=[]
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g)
        if g["family"]!="tree":
            try:tree_solve(d)
            except ValueError:rejected.append(g["id"]);continue
            raise AssertionError("non-tree accepted")
        cert=certs[g["id"]];out,t=exact.measure(lambda:tree_solve(d));exact.verify(out,cert)
        accepted,at=exact.measure(lambda:exact.verify(tree_solve(exact.prepare(g)),cert));require(accepted==out,"accepted")
        require(out==exact.brute(d),"independent exact")
        rows.append({"id":g["id"],"split":g["split"],"vertices":d[0],"edges":len(d[1]),"optimal_score":str(out[0]),
                     "full_argmax_count":len(out[1]),"resident_tree":t,"accepted_tree_prepare_validate":at})
    zero=exact.prepare({"vertex_count":3,"split":"train","edges":[[0,1],[1,2]],"weights":[1,0]})
    require(tree_solve(zero)==exact.brute(zero) and len(tree_solve(zero)[1])==4,"zero edge degeneracy")
    tri=exact.prepare({"vertex_count":3,"split":"train","edges":[[0,1],[0,2],[1,2]],"weights":[1,1,1]})
    try:tree_solve(tri)
    except ValueError:require(exact.brute(tri)[0]==2,"triangle conflict")
    else:raise AssertionError("triangle accepted")
    return {"evidence_class":"ACTUAL_SHARED_HOST_SIGNED_TREE_EXACT_ONLY","rows":rows,"non_tree_rejected":rejected,
            "zero_edge_degeneracy_control":True,"positive_triangle_conflict_control":True,
            "test_split_touched":False,"qpu_runs":0,"gpu_runs":0,"complete_EXP01_gate":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
