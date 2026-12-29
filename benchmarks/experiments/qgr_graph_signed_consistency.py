#!/usr/bin/env python3
"""Signed-edge preference consistency, high rank need not imply hardness."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
def require(ok,msg):
    if not ok:raise ValueError(msg)
def solve(d):
    n,edges,w,den,_=d;adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(edges):
        if w[i]:adj[a].append((b,i));adj[b].append((a,i))
    label={};parent={};depth={};components=0
    def path(a,b):
        ids=[]
        while a!=b:
            if depth[a]>=depth[b]:a,e=parent[a];ids.append(e)
            else:b,e=parent[b];ids.append(e)
        return ids
    for root in range(n):
        if root in label:continue
        components+=1;label[root]=0;depth[root]=0;parent[root]=(-1,-1);queue=[root]
        for a in queue:
            for b,i in adj[a]:
                wanted=label[a]^int(w[i]>0)
                if b not in label:
                    label[b]=wanted;parent[b]=(a,i);depth[b]=depth[a]+1;queue.append(b)
                elif label[b]!=wanted:
                    cycle=path(a,b)+[i]
                    require(len(cycle)==len(set(cycle)) and sum(w[e]>0 for e in cycle)%2==1,"odd preference cycle certificate")
                    return {"consistent":False,"upper_bound":str(F(sum(max(0,v) for v in w),den)),
                            "conflicting_cycle_edge_indices":cycle,"witness":None,"argmax_count_if_consistent":None}
    witness="".join(str(label[i]) for i in range(n));upper=sum(max(0,v) for v in w)
    require(sum(v*(label[a]^label[b]) for (a,b),v in zip(edges,w))==upper,"preference upper bound")
    return {"consistent":True,"upper_bound":str(F(upper,den)),"conflicting_cycle_edge_indices":None,
            "witness":witness,"argmax_count_if_consistent":2**components}
def synthetic(flip=False):
    n=12;labels=[int(i%3==0) for i in range(n)];edges=[];w=[]
    for a in range(n):
        for b in range(a+1,n):
            v=(1+(a+b)%3)*(1 if labels[a]^labels[b] else -1);edges.append([a,b]);w.append(v)
    if flip:w[0]=-w[0]
    return {"id":"synthetic-clique-sign-flip" if flip else "synthetic-consistent-clique","split":"synthetic-control-only","vertex_count":n,"edges":edges,"weights":w}
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F);require(refs["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest")
    certs={r["instance_id"]:r for r in refs["certificates"]};rows=[]
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g);result,timing=exact.measure(lambda:solve(d));cert=certs[g["id"]]
        score=F(cert["optimum_score"]);upper=F(result["upper_bound"])
        if result["consistent"]:
            require(score==upper and result["witness"] in cert["optimal_assignments"] and result["argmax_count_if_consistent"]==len(cert["optimal_assignments"]),"consistent exact optimum")
        else:require(score<upper,"conflict upper bound")
        rows.append({"id":g["id"],"split":g["split"],"cycle_rank":len(d[1])-d[0]+1,"reference_optimum":str(score),
                    **result,"resident_consistency":timing})
    controls=[]
    for flip in (False,True):
        g=synthetic(flip);d=exact.prepare(g);r=solve(d);require(r["consistent"] is (not flip),"high rank sign consistency")
        if not flip:require(r["argmax_count_if_consistent"]==2,"connected signed clique")
        controls.append({"id":g["id"],"vertices":d[0],"edges":len(d[1]),"cycle_rank":len(d[1])-d[0]+1,**r})
    zero=exact.prepare({"vertex_count":3,"split":"synthetic-control-only","edges":[[0,1],[1,2]],"weights":[1,0]})
    require(solve(zero)["argmax_count_if_consistent"]==4,"zero preference components")
    return {"evidence_class":"ACTUAL_SHARED_HOST_SIGN_PREFERENCE_CONSISTENCY_CONTROL","rows":rows,
            "synthetic_high_rank_controls":controls,"zero_preference_component_control":True,
            "test_split_touched":False,"qpu_runs":0,"gpu_runs":0,"universal_maxcut_solver_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
