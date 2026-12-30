#!/usr/bin/env python3
"""SCM robust alternatives under uncertain stipulated error penalties."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"];base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alts=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for label,obs in (("G1_A1",{"G":1,"A":1}),("G1_D1",{"G":1,"D":1})):
        keys=list(obs);possible=set();common=None;feasible=0;empty=0
        for weights in itertools.product(range(1,4),repeat=2):
            w=dict(zip(keys,weights));cases=[x for x in alts if sum(w[k] for k,v in obs.items() if x[k]!=v)<=1]
            if not cases:empty+=1;continue
            feasible+=1;chosen=set()
            for x in cases:
                scores=[sum(x[k] for k in r["removed"]) for r in repairs];m=min(scores);chosen|={i for i,v in enumerate(scores) if v==m}
            possible|=chosen;common=chosen if common is None else common&chosen
        sel=[repairs[i] for i in sorted(possible)]
        rows.append(dict(case=label,weight_scenarios=9,feasible_weight_scenarios=feasible,contradictory_weight_scenarios=empty,possible_minimizers=[r["removed"] for r in sel],common_among_feasible=[repairs[i]["removed"] for i in sorted(common or set())],conditional_union_bounds=[str(min(F(r["bounds"][0]) for r in sel)),str(max(F(r["bounds"][1]) for r in sel))],unresolved_contradictions_prevent_unconditional_bound=empty>0))
    assert rows[0]["feasible_weight_scenarios"]==9 and rows[0]["common_among_feasible"]==[["G","A"]]
    assert rows[1]["feasible_weight_scenarios"]==5 and rows[1]["contradictory_weight_scenarios"]==4 and not rows[1]["common_among_feasible"]
    assert all(r["conditional_union_bounds"]==["1/4","3/4"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_SCM_RELIABILITY_WEIGHT_INTERVAL_SCOPE",full_bounds=None,rows=rows,weights_integer_stipulated_only=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
