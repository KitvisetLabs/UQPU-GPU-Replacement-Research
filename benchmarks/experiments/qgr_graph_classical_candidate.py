#!/usr/bin/env python3
"""Objective-only CPU single-candidate quality diagnostic, no optimality oracle."""
import hashlib,json,random,statistics,time,math,platform
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
SEEDS=tuple(range(128))
def require(ok,msg):
    if not ok:raise ValueError(msg)
def score(mask,data):
    n,edges,weights,den,adj=data
    return sum(w*((mask>>a^mask>>b)&1) for (a,b),w in zip(edges,weights))
def gain(mask,vertex,adj):
    return sum(w if ((mask>>vertex^mask>>other)&1)==0 else -w for other,w in adj[vertex])
def uniform(data,seed):
    mask=random.Random(seed).getrandbits(data[0]);return mask,score(mask,data),0
def greedy(data,seed):
    n,edges,weights,den,adj=data;mask=random.Random(seed).getrandbits(n);s=score(mask,data);flips=0
    while True:
        gains=[gain(mask,v,adj) for v in range(n)]
        best=max(gains)
        if best<=0:break
        vertex=gains.index(best);mask^=1<<vertex;s+=best;flips+=1
        require(flips<(1<<n),"strict improvement cannot cycle")
    return mask,s,flips
def audit(out,data,cert):
    mask,s,flips=out;n,edges,w,den,adj=data
    require(s==score(mask,data),"signed score")
    optimum=F(cert["optimum_score"]);value=F(s,den);norm=max(F(1),sum((abs(F(v,den)) for v in w),F(0)))
    require(value<=optimum,"certificate discrepancy")
    return (optimum-value)/norm<=F(1,20),value==optimum
def timed(fn,data,seed):
    t=time.perf_counter_ns();out=fn(data,seed);return out,time.perf_counter_ns()-t
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F)
    require(refs["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest binding")
    graphs=[g for g in manifest["instances"] if g["split"]!="test"];ids={g["id"] for g in graphs}
    certs={r["instance_id"]:r for r in refs["certificates"] if r["instance_id"] in ids};rows=[]
    for g in graphs:
        d=exact.prepare(g);ref=certs[g["id"]];trials=[];ut=[];gt=[];uc=uo=gc=go=0
        for seed in SEEDS:
            a,an=timed(uniform,d,seed);b,bn=timed(greedy,d,seed)
            ca,oa=audit(a,d,ref);cb,ob=audit(b,d,ref)
            require(b[1]>=a[1] and max(gain(b[0],v,d[4]) for v in range(d[0]))<=0,"monotone local optimum")
            uc+=ca;uo+=oa;gc+=cb;go+=ob;ut.append(an);gt.append(bn)
            trials.append([seed,a[0],a[1],an,int(ca),int(oa),b[0],b[1],b[2],bn,int(cb),int(ob)])
        rows.append({"id":g["id"],"split":g["split"],"score_denominator":d[3],
            "uniform_accepted_count":uc,"uniform_optimum_count":uo,"greedy_accepted_count":gc,"greedy_optimum_count":go,
            "uniform_candidate_median_ns":statistics.median(ut),"greedy_candidate_median_ns":statistics.median(gt),"trials":trials})
    return {"evidence_class":"ACTUAL_SHARED_HOST_OBJECTIVE_ONLY_SINGLE_CANDIDATE_DIAGNOSTIC",
        "manifest_sha256":hashlib.sha256(mb).hexdigest(),"reference_sha256":hashlib.sha256(rb).hexdigest(),
        "seed_range":[SEEDS[0],SEEDS[-1]],"trials_per_method_per_case":len(SEEDS),
        "trial_columns":["seed","uniform_mask","uniform_scaled_score","uniform_candidate_ns","uniform_accepted","uniform_optimum",
            "greedy_mask","greedy_scaled_score","greedy_flips","greedy_candidate_ns","greedy_accepted","greedy_optimum"],
        "rows":rows,"local_improvement_controls":len(rows)*len(SEEDS),"optimum_used_only_after_candidate_generation":True,
        "python":platform.python_version(),"machine":platform.machine(),"kernel":platform.release(),
        "test_split_touched":False,"gpu_runs":0,"qpu_runs":0,"comparable_full_accepted_task_timing":False}
def emit(packet):
    rows=packet.pop("rows")
    print("{")
    for key,val in packet.items():print(json.dumps(key)+": "+json.dumps(val)+",")
    print('"rows": [')
    for i,row in enumerate(rows):print(json.dumps(row,separators=(",",":"))+("," if i<len(rows)-1 else ""))
    print("]")
    print("}")
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    emit(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()))
