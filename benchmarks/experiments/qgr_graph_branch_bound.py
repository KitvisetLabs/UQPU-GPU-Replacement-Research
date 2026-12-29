#!/usr/bin/env python3
"""Exact one-witness branch bound; not all optimum enumeration."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
import qgr_graph_signed_consistency as signed
def solve(d):
    n,edges,w,den,adj=d
    order=sorted(range(1,n),key=lambda a:(-sum(abs(v) for _,v in adj[a]),a))
    labels={0:0}; best=0; witness="0"*n; nodes=prunes=leaves=0
    def visit(i):
        nonlocal best,witness,nodes,prunes,leaves
        nodes+=1
        upper=sum(v*(labels[a]^labels[b]) if a in labels and b in labels else max(0,v) for (a,b),v in zip(edges,w))
        if upper<=best:
            prunes+=1;return
        if i==len(order):
            leaves+=1;best=upper;witness="".join(str(labels[a]) for a in range(n));return
        a=order[i]
        # Order by assigned-neighbor objective contribution, ties deterministic.
        vals=sorted((0,1),key=lambda b:(-sum(v*(b^labels[t]) for t,v in adj[a] if t in labels),b))
        for b in vals:labels[a]=b;visit(i+1)
        del labels[a]
    visit(0)
    assert sum(v*(int(witness[a])^int(witness[b])) for (a,b),v in zip(edges,w))==best
    return {"optimum":str(F(best,den)),"witness":witness,"nodes":nodes,"prunes":prunes,"improved_leaves":leaves}
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F); refs=json.loads(rb,parse_float=F)
    assert refs["manifest_sha256"]==hashlib.sha256(mb).hexdigest()
    certs={r["instance_id"]:r for r in refs["certificates"]};rows=[]
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g);out,timing=exact.measure(lambda:solve(d));c=certs[g["id"]]
        assert F(out["optimum"])==F(c["optimum_score"]) and out["witness"] in c["optimal_assignments"]
        rows.append({"id":g["id"],**out,"resident_ns":timing})
    controls=[]
    for flip in (False,True):
        d=exact.prepare(signed.synthetic(flip));out=solve(d);score,argmax=exact.gray(d)
        assert F(out["optimum"])==score and out["witness"] in argmax
        controls.append({"id":signed.synthetic(flip)["id"],**out,"cycle_rank":len(d[1])-d[0]+1,"gray_assignments":1<<(d[0]-1)})
    for n in (6,8,10):
        edges=[[a,b] for a in range(n) for b in range(a+1,n)]
        d=exact.prepare({"vertex_count":n,"split":"synthetic-control-only","edges":edges,"weights":[1]*len(edges)})
        out=solve(d);assert F(out["optimum"])==n*n//4
        controls.append({"id":f"all-positive-clique-{n}",**out,"cycle_rank":len(edges)-n+1,"gray_assignments":1<<(n-1)})
    negative=exact.prepare({"vertex_count":3,"split":"synthetic-control-only","edges":[[0,1],[0,2],[1,2]],"weights":[-1,-2,-3]})
    assert solve(negative)["optimum"]=="0"
    return {"evidence_class":"ACTUAL_SHARED_HOST_EXACT_ONE_WITNESS_BRANCH_BOUND","frozen_rows":rows,"synthetic_controls":controls,
            "negative_weight_zero_witness":True,"test_split_touched":False,"qpu_runs":0,"gpu_runs":0,"all_optima_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),(root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
