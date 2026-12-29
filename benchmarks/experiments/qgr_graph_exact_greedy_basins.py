#!/usr/bin/env python3
"""Exact greedy basins and conditional restart quality, no random sampling claim."""
import hashlib,json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
import qgr_graph_classical_candidate as single
import qgr_graph_sample_quality as sample
BUDGETS=(1,2,4,8,16,32)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def from_mask(data,mask):
    n,edges,w,den,adj=data;s=single.score(mask,data);flips=0
    while True:
        gains=[single.gain(mask,v,adj) for v in range(n)];best=max(gains)
        if best<=0:break
        mask^=1<<gains.index(best);s+=best;flips+=1
        require(flips<1<<n,"strict increase")
    require(s==single.score(mask,data),"score");return mask,s,flips
def packet(mb,rb,sb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F);prior=json.loads(sb)
    mh=hashlib.sha256(mb).hexdigest();require(refs["manifest_sha256"]==prior["manifest_sha256"]==mh and prior["reference_sha256"]==hashlib.sha256(rb).hexdigest(),"source binding")
    graphs=[g for g in manifest["instances"] if g["split"]!="test"];ids={g["id"] for g in graphs};certs={r["instance_id"]:r for r in refs["certificates"] if r["instance_id"] in ids}
    previous={r["id"]:r for r in prior["rows"]};rows=[]
    for g in graphs:
        d=exact.prepare(g);n=d[0];full=(1<<n)-1;cert=certs[g["id"]]
        outcomes=[from_mask(d,m) for m in range(1<<n)];basins=Counter(x[0] for x in outcomes)
        for m,out in enumerate(outcomes):
            comp=outcomes[m^full]
            require(comp==(out[0]^full,out[1],out[2]),"complement symmetry")
            require(max(single.gain(out[0],v,d[4]) for v in range(n))<=0,"local optimum")
        for trial in previous[g["id"]]["trials"]:
            _,start,_,_,_,_,final,score,flips,*_=trial
            require(outcomes[start]==(final,score,flips),"stored seed regression")
        stats={}
        for label,outputs in (("uniform",[(m,single.score(m,d),0) for m in range(1<<n)]),("greedy",outcomes)):
            audited=[single.audit(x,d,cert) for x in outputs]
            pa=F(sum(a for a,o in audited),len(audited));po=F(sum(o for a,o in audited),len(audited))
            require(0<=po<=pa<=1,"quality hierarchy")
            stats[label]={"accepted_mass":str(pa),"optimum_mass":str(po),
                "draws95_accepted":sample.draws95(float(pa)),"draws95_optimum":sample.draws95(float(po)),
                "restart_budget_probabilities":[{"starts":b,"accepted":str(1-(1-pa)**b),"optimum":str(1-(1-po)**b)} for b in BUDGETS]}
        rows.append({"id":g["id"],"split":g["split"],"all_start_masks":len(outcomes),"stored_seed_replays":len(previous[g["id"]]["trials"]),
            "distinct_terminal_masks":len(basins),"nonglobal_terminal_masks":sum(not single.audit((m,single.score(m,d),0),d,cert)[1] for m in basins),
            "basins":[{"terminal_mask":m,"start_count":basins[m],"score":str(F(single.score(m,d),d[3]))} for m in sorted(basins)],
            "max_flips":max(v[2] for v in outcomes),**stats})
    require(any(r["nonglobal_terminal_masks"]>0 for r in rows),"local vs global adverse")
    return {"evidence_class":"EXACT_ALL_START_GREEDY_BASINS_CONDITIONAL_RESTARTS","rows":rows,
        "complement_and_local_optimum_controls":sum(r["all_start_masks"] for r in rows),
        "stored_seed_replays":sum(r["stored_seed_replays"] for r in rows),
        "nonglobal_terminal_counterexamples":sum(r["nonglobal_terminal_masks"] for r in rows),
        "test_split_touched":False,"physical_sample_runs":0,"qpu_runs":0,"matched_native_work_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes(),
        (root/"results/qgr-exp00-classical-single-candidate-2026-12-29.json").read_bytes()),indent=2))
