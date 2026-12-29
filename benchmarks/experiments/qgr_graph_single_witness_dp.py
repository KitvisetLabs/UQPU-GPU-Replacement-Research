#!/usr/bin/env python3
"""Exact one-witness syndrome DP vs full argmax enumeration, separate outputs."""
import hashlib,json,statistics,time
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
import qgr_graph_cycle_syndrome_dp as dp
import qgr_graph_cycle_rank_scaling as scaling
REPS=11;BATCH=5
def require(ok,msg):
    if not ok:raise ValueError(msg)
def one(built):
    d,parent,order,columns,chords=built;n,edges,w,den,_=d
    states={0:(0,0)};transitions=0;peak=1
    for i,weight in enumerate(w):
        nxt={}
        for syndrome,(score,mask) in states.items():
            for z in (0,1):
                target=syndrome^(columns[i] if z else 0);candidate=score+weight*z;transitions+=1
                old=nxt.get(target)
                # One deterministic first witness on ties; no all-tie list.
                if old is None or candidate>old[0]:nxt[target]=(candidate,mask|(z<<i))
        states=nxt;peak=max(peak,len(states))
    optimum,parity=states[0];logical=dp.decode(parity,built)
    bits=exact.strings([logical],n)[0]
    require(sum(v*(int(bits[a])^int(bits[b])) for (a,b),v in zip(edges,w))==optimum,"witness score")
    return (F(optimum,den),bits),{"peak_states":peak,"state_transitions":transitions}
def measure(fn):
    for _ in range(3):fn()
    samples=[]
    for _ in range(REPS):
        t=time.perf_counter_ns()
        for _ in range(BATCH):out=fn()
        samples.append((time.perf_counter_ns()-t)/BATCH)
    return out,{"all_batch_mean_ns":samples,"median_ns":statistics.median(samples)}
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F)
    require(refs["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest")
    certs={r["instance_id"]:r for r in refs["certificates"]};rows=[]
    graphs=[(g,None) for g in manifest["instances"] if g["split"]!="test"]+[(scaling.graph(r,t),(r,t)) for r,t in scaling.CASES]
    for g,synthetic in graphs:
        b=dp.build(exact.prepare(g));(full,metrics),ft=measure(lambda:dp.solve(b));(witness,wm),wt=measure(lambda:one(b))
        require(full[0]==witness[0] and witness[1] in full[1],"witness agreement")
        require(wm["peak_states"]==metrics["peak_states"] and wm["state_transitions"]==metrics["state_transitions"],"state transitions")
        if synthetic is None:exact.verify(full,certs[g["id"]])
        else:
            r,t=synthetic;require(full[0]==2*r+(t+1)//2 and len(full[1])==2*3**r,"synthetic exact analytic")
        rows.append({"id":g["id"],"scope":"frozen-train-validation" if synthetic is None else "separate-synthetic-control",
            "cycle_rank":metrics["cycle_rank"],"state_transitions":metrics["state_transitions"],"peak_states":metrics["peak_states"],
            "full_argmax_count":len(full[1]),"single_witness_count":1,"optimum_exact":str(witness[0]),
            "witness":witness[1],"full_output_resident":ft,"single_witness_resident":wt})
    return {"evidence_class":"ACTUAL_SHARED_HOST_EXACT_SINGLE_WITNESS_VS_FULL_OUTPUT",
        "rows":rows,"repetitions":REPS,"calls_per_batch":BATCH,"exact_witness_controls":len(rows),
        "one_witness_is_full_argmax":False,"test_split_touched":False,"gpu_runs":0,"qpu_runs":0,"matched_physical_work_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
