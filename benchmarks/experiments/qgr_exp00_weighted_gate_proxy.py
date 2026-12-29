#!/usr/bin/env python3
"""Weighted logical CNOT proxy replay, not native/physical resource."""
import hashlib
import json
from pathlib import Path
WEIGHTS=(1,5,10)
OFFSETS=(0,7,16,23)
def require(x,msg):
    if not x:raise ValueError(msg)
def replay(evals,cost,cap,order):
    used=0;seen=[]
    for i in order:
        if used+cost>cap:break
        used+=cost;seen.append(i)
    require(seen and used<=cap,"cap")
    require(len(seen)==len(order) or used+cost>cap,"prefix check")
    return {"evaluations":len(seen),"cost":used,"unused":cap-used,"best_accepted":max(evals[i]["accepted"] for i in seen)}
def ordinary_counts(manifest_raw):
    from uqpu.parity_encoding import build_parity_encoding
    from uqpu.parity_qaoa import parity_qaoa_objective,parity_qaoa_program
    out={}
    for g in json.loads(manifest_raw)['instances']:
        if g['split']=='test':continue
        enc=build_parity_encoding(g['vertex_count'],[tuple(e) for e in g['edges']])
        costs=[-float(x) for x in g['weights']];obj=parity_qaoa_objective(enc,costs,penalty_weight=2*sum(map(abs,costs))+1)
        p=parity_qaoa_program(obj,[.173],[.291]);out[g['id']]=[sum(i.op=='cx' for i in p.instructions),sum(i.op not in ('cx','measure_all') for i in p.instructions)]
    return out
def packet(grid_raw,star_raw,manifest_raw,verified_counts=None):
    grid=json.loads(grid_raw);stars={r["id"]:r for r in json.loads(star_raw)["cases"]}
    counts=ordinary_counts(manifest_raw) if verified_counts is None else verified_counts
    rows=[];controls=0
    for case in grid["cases"]:
        ocx,os=counts[case["id"]]
        require(all(x["abstract_gate_list_count"]==ocx+os for x in case["ordinary_evaluations"]),"ordinary grid count mismatch")
        s=stars[case["id"]];scx=s["logical_prep_gate_counts"]["cx"]+s["logical_phase_mixer_gate_counts"]["cx"]
        ss=sum(s["logical_prep_gate_counts"].values())+sum(s["logical_phase_mixer_gate_counts"].values())-scx
        require(scx+ss==case["star_abstract_gate_count_from_prior_verified_staged_gadgets"],"star count mismatch")
        comparisons=[]
        for w in WEIGHTS:
            oc=os+w*ocx;sc=ss+w*scx;cap=min(oc,sc)*32
            for offset in OFFSETS:
                order=[(13*i+offset)%32 for i in range(32)]
                a=replay(case["ordinary_evaluations"],oc,cap,order);b=replay(case["star_evaluations"],sc,cap,order)
                require(a["cost"]<=cap and b["cost"]<=cap,"cap")
                # A next full evaluation after budget exhaustion is inadmissible.
                require(a["evaluations"]==32 or a["cost"]+oc>cap,"ordinary cap")
                require(b["evaluations"]==32 or b["cost"]+sc>cap,"star cap");controls+=1
                comparisons.append({"cx_weight":w,"offset":offset,"cap":cap,"ordinary":a,"star":b,
                                    "star_quality_higher":b["best_accepted"]>a["best_accepted"]})
        rows.append({"id":case["id"],"split":case["split"],"ordinary_single_other":os,"ordinary_cx":ocx,
                     "star_single_other":ss,"star_cx":scx,"comparisons":comparisons})
    return {"evidence_class":"STORED_GRID_WEIGHTED_LOGICAL_CX_PROXY_REPLAY_ONLY",
            "source_sha256":{"grid":hashlib.sha256(grid_raw.encode()).hexdigest(),
               "star":hashlib.sha256(star_raw.encode()).hexdigest(),"manifest":hashlib.sha256(manifest_raw.encode()).hexdigest()},
            "weights":WEIGHTS,"order_offsets":OFFSETS,"cases":rows,"prefix_budget_controls":controls,
            "new_statevectors":0,"qpu_runs":0,"test_split_touched":False,"native_cost_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"results/qgr-exp00-matched-ideal-grid-2026-12-29.json").read_text(),
      (root/"results/qgr-exp00-composed-star-gadgets-2026-12-29.json").read_text(),
      (root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
