#!/usr/bin/env python3
"""SCM conditional weighted repair sensitivity, no repair selected."""
import json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    r=prior();repairs=r["minimal_repair_candidates"]
    schemes={"uniform":dict(G=1,D=1,A=1,B=1,C=1),"favor_G_B_C":dict(G=9,D=1,A=1,B=9,C=9),"favor_D_B_C":dict(G=1,D=9,A=1,B=9,C=9),"favor_G_A_C":dict(G=9,D=1,A=9,B=1,C=9)}
    rows=[]
    for name,cost in schemes.items():
        values=[sum(cost[x] for x in p["removed"]) for p in repairs];best=min(values);w=[p for p,v in zip(repairs,values) if v==best]
        bounds=[str(min(F(x["bounds"][0]) for x in w)),str(max(F(x["bounds"][1]) for x in w))]
        rows.append(dict(case=name,stipulated_costs=cost,min_cost=best,minimizers=[x["removed"] for x in w],conditional_bounds=bounds))
    assert len(rows[0]["minimizers"])==6
    assert rows[1]["minimizers"]==[["D","A"]] and rows[1]["conditional_bounds"]==["1/4","1/2"]
    assert rows[2]["minimizers"]==[["G","A"]] and rows[2]["conditional_bounds"]==["1/2","3/4"]
    assert rows[3]["minimizers"]==[["D","B"]] and rows[3]["conditional_bounds"]==["3/8","5/8"]
    return dict(evidence_class="ACTUAL_HOST_SCM_STIPULATED_REPAIR_COST_SENSITIVITY",full_bounds=None,rows=rows,costs_synthetic_not_evidentiary=True,no_repair_selected=True,conflict_not_culpability=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
