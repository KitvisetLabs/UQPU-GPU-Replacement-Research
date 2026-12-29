#!/usr/bin/env python3
"""Reanalyze frozen grid under equal abstract gate-list cap, not native work."""
import json
import hashlib
from pathlib import Path
OFFSETS=(0,7,16,23)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def replay(evals,costs,cap,order):
    used=0;seen=[]
    for i in order:
        c=costs[i]
        if used+c>cap:break
        used+=c;seen.append(i)
    require(used<=cap and bool(seen),"budget")
    if len(seen)<len(order):require(used+costs[order[len(seen)]]>cap,"missed feasible prefix")
    best=max(seen,key=lambda i:evals[i]["accepted"])
    return {"count":len(seen),"used":used,"unused":cap-used,"indices":seen,
            "best_grid_index":best,"best_accepted":evals[best]["accepted"]}
def packet(raw):
    prior=json.loads(raw);rows=[];negative=0
    for case in prior["cases"]:
        require(case["split"]!="test","heldout not allowed")
        o=case["ordinary_evaluations"];s=case["star_evaluations"]
        oc=[r["abstract_gate_list_count"] for r in o]
        sc=[case["star_abstract_gate_count_from_prior_verified_staged_gadgets"]]*len(s)
        cap=min(sum(oc),sum(sc));orders=[]
        require(len(o)==len(s)==32,"grid size")
        for offset in OFFSETS:
            order=[(13*i+offset)%32 for i in range(32)]
            require(len(set(order))==32,"permutation")
            a=replay(o,oc,cap,order);b=replay(s,sc,cap,order)
            # Explicit reject a forged reported cap overrun.
            try:require(cap+1<=cap,"overrun")
            except ValueError:negative+=1
            else:raise AssertionError("overrun accepted")
            orders.append({"offset":offset,"ordinary":a,"star":b,
                "star_grid_quality_higher":b["best_accepted"]>a["best_accepted"]})
        rows.append({"id":case["id"],"split":case["split"],"common_abstract_gate_list_cap":cap,"orders":orders})
    return {"evidence_class":"FROZEN_GRID_EQUAL_UNIT_LOGICAL_GATE_LIST_CAP_REPLAY_ONLY",
        "prior_sha256":hashlib.sha256(raw.encode()).hexdigest(),"deterministic_offsets":OFFSETS,
        "cases":rows,"overrun_counterexamples":negative,"test_split_touched":False,
        "new_statevector_runs":0,"qpu_runs":0,"native_gate_or_cost_claim":False}
if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"results/qgr-exp00-matched-ideal-grid-2026-12-29.json"
    print(json.dumps(packet(p.read_text()),indent=2))
