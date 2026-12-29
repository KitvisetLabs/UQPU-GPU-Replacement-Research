#!/usr/bin/env python3
"""Exact signed graph classical DP over fundamental cycle syndrome."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
def require(ok,msg):
    if not ok:raise ValueError(msg)
def build(d):
    n,edges,w,den,_=d;adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(edges):adj[a].append((b,i));adj[b].append((a,i))
    parent={0:(-1,-1)};depth={0:0};order=[0];tree=set()
    for a in order:
        for b,i in sorted(adj[a]):
            if b not in parent:parent[b]=(a,i);depth[b]=depth[a]+1;order.append(b);tree.add(i)
    require(len(order)==n,"connected graph")
    chords=[i for i in range(len(edges)) if i not in tree];columns=[0]*len(edges)
    for j,i in enumerate(chords):
        a,b=edges[i];mask=1<<j;columns[i]|=mask
        while a!=b:
            if depth[a]>=depth[b]:a,e=parent[a];columns[e]|=mask
            else:b,e=parent[b];columns[e]|=mask
    require(len(chords)==len(edges)-n+1 and all(columns[i]==1<<j for j,i in enumerate(chords)),"fundamental cycle rank")
    return d,parent,order,columns,chords
def decode(z,built):
    d,parent,order,columns,chords=built;n,edges,w,den,_=d;bits={0:0}
    for v in order[1:]:
        p,e=parent[v];bits[v]=bits[p]^((z>>e)&1)
    require(all((bits[a]^bits[b])==((z>>i)&1) for i,(a,b) in enumerate(edges)),"infeasible parity")
    return sum(v<<i for i,v in bits.items())
def solve(built):
    d,parent,order,columns,chords=built;n,edges,w,den,_=d
    states={0:(0,[0])};transitions=0;peak=1
    for i,weight in enumerate(w):
        nxt={}
        for syndrome,(score,masks) in states.items():
            for z in (0,1):
                target=syndrome^(columns[i] if z else 0);value=score+weight*z;transitions+=1
                new=[m|(z<<i) for m in masks]
                old=nxt.get(target)
                if old is None or value>old[0]:nxt[target]=(value,new)
                elif value==old[0]:nxt[target]=(value,old[1]+new)
        states=nxt;peak=max(peak,len(states));require(peak<=1<<len(chords),"syndrome space")
    best,parities=states[0];masks=[decode(z,built) for z in parities];full=(1<<n)-1
    require(len(set(masks))==len(masks),"unique parity decoding")
    return (F(best,den),exact.strings(masks+[m^full for m in masks],n)),{"cycle_rank":len(chords),"state_transitions":transitions,"peak_states":peak,"optimal_parities":len(parities)}
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);ref=json.loads(rb,parse_float=F);require(ref["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest")
    certs={r["instance_id"]:r for r in ref["certificates"]};rows=[];negative=0
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g);built=build(d);cert=certs[g["id"]]
        result,rt=exact.measure(lambda:solve(built));out,metrics=result;exact.verify(out,cert);require(out==exact.brute(d),"brute reference")
        _,at=exact.measure(lambda:exact.verify(solve(build(exact.prepare(g)))[0],cert))
        if built[-1]:
            try:decode(1<<built[-1][0],built)
            except ValueError:negative+=1
            else:raise AssertionError("single-chord bad parity accepted")
        rows.append({"id":g["id"],"split":g["split"],"optimum":str(out[0]),"full_argmax_count":len(out[1]),
                     **metrics,"resident_dp":rt,"accepted_prepare_dp_validate":at})
    zero=exact.prepare({"vertex_count":3,"split":"train","edges":[[0,1],[1,2]],"weights":[1,0]})
    require(solve(build(zero))[0]==exact.brute(zero) and len(solve(build(zero))[0][1])==4,"zero edge degeneracy")
    tri=exact.prepare({"vertex_count":3,"split":"train","edges":[[0,1],[0,2],[1,2]],"weights":[1,1,1]})
    require(solve(build(tri))[0]==exact.brute(tri) and solve(build(tri))[0][0]==2,"odd cycle")
    return {"evidence_class":"ACTUAL_SHARED_CPU_CYCLE_SYNDROME_DP_EXACT_ONLY","rows":rows,"invalid_chord_parity_controls":negative,
            "zero_edge_degeneracy_control":True,"odd_cycle_conflict_control":True,"test_split_touched":False,
            "gpu_runs":0,"qpu_runs":0,"complete_EXP01_gate":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
