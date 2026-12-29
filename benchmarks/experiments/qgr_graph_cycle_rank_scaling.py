#!/usr/bin/env python3
"""Separate synthetic cactus graphs: rank vs vertices vs exact-output growth."""
import hashlib,json,statistics,time
from fractions import Fraction as F
import qgr_graph_cpu_baseline as exact
import qgr_graph_cycle_syndrome_dp as dp
CASES=((0,16),(1,0),(2,0),(4,0),(6,0),(2,16),(2,64),(4,64))
REPS=11;BATCH=5
def require(ok,msg):
    if not ok:raise ValueError(msg)
def graph(rank,tail):
    weighted=[]
    for i in range(rank):
        a,b=2*i+1,2*i+2
        weighted.extend(((0,a,1),(0,b,1),(a,b,1)))
    prev=0
    for i in range(tail):
        v=1+2*rank+i;weighted.append((min(prev,v),max(prev,v),1 if i%2==0 else -1));prev=v
    weighted.sort()
    return {"id":f"synthetic-cactus-r{rank}-tail{tail}","split":"synthetic-control-only",
            "vertex_count":1+2*rank+tail,"edges":[[a,b] for a,b,w in weighted],"weights":[w for a,b,w in weighted]}
def packet():
    rows=[]
    for rank,tail in CASES:
        g=graph(rank,tail);d=exact.prepare(g);b=dp.build(d)
        out,metrics=dp.solve(b);expected=2*rank+(tail+1)//2;count=2*3**rank
        require(out[0]==F(expected) and len(out[1])==count and len(set(out[1]))==count,"analytic cactus optimum and degeneracy")
        require(metrics["cycle_rank"]==rank and metrics["peak_states"]==1<<rank and metrics["state_transitions"]<=2*len(g["edges"])*(1<<rank),"rank state bound")
        for bits in out[1]:
            require(sum(w*(int(bits[a])^int(bits[c])) for (a,c),w in zip(g["edges"],g["weights"]))==expected,"each exact output")
        samples=[]
        for _ in range(3):dp.solve(b)
        for _ in range(REPS):
            t=time.perf_counter_ns()
            for _ in range(BATCH):last=dp.solve(b)
            samples.append((time.perf_counter_ns()-t)/BATCH);require(last[0]==out,"repeat")
        rows.append({"id":g["id"],"rank":rank,"vertices":g["vertex_count"],"edges":len(g["edges"]),"tail":tail,
            "input_sha256":hashlib.sha256(json.dumps(g,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
            "optimum_exact":expected,"argmax_count":count,"argmax_sha256":hashlib.sha256(json.dumps(out[1],separators=(",",":")).encode()).hexdigest(),
            **metrics,"resident_full_output_batch_means_ns":samples,"median_ns":statistics.median(samples)})
    return {"evidence_class":"ACTUAL_HOST_SYNTHETIC_CYCLE_RANK_COMPLEXITY_CONTROL","rows":rows,"repetitions":REPS,"calls_per_batch":BATCH,
        "synthetic_only_not_frozen_benchmark":True,"heldout_touched":False,"qpu_runs":0,"gpu_runs":0,"universal_polynomial_maxcut_claim":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
