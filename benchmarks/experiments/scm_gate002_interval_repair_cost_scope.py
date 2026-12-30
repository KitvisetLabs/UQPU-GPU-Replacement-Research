#!/usr/bin/env python3
"""SCM independent integer repair-cost interval sensitivity."""
import json,itertools
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"]
    schemes={"overlap":dict(G=(1,3),D=(1,3),A=(1,2),B=(1,3),C=(4,5)),"separated":dict(G=(4,6),D=(1,2),A=(1,2),B=(4,5),C=(4,6)),"two_way":dict(G=(1,2),D=(1,2),A=(1,2),B=(3,4),C=(3,4))}
    rows=[]
    for label,inter in schemes.items():
        possible=set();always=set(range(len(repairs)));cases=0
        for values in itertools.product(*(range(lo,hi+1) for lo,hi in inter.values())):
            cost=dict(zip(inter,values));scores=[sum(cost[x] for x in p["removed"]) for p in repairs];best=min(scores)
            winners={i for i,v in enumerate(scores) if v==best};possible|=winners;always&=winners;cases+=1
        selection=[repairs[i] for i in sorted(possible)]
        rows.append(dict(case=label,integer_ranges=inter,scenarios=cases,possible_minimizers=[r["removed"] for r in selection],always_minimizers=[repairs[i]["removed"] for i in sorted(always)],conditional_union_bounds=[str(min(F(r["bounds"][0]) for r in selection)),str(max(F(r["bounds"][1]) for r in selection))]))
    assert len(rows[0]["possible_minimizers"])==4 and not rows[0]["always_minimizers"]
    assert rows[1]["possible_minimizers"]==rows[1]["always_minimizers"]==[["D","A"]]
    assert rows[2]["possible_minimizers"]==[["G","A"],["D","A"]] and not rows[2]["always_minimizers"]
    return dict(evidence_class="ACTUAL_HOST_SCM_INTERVAL_REPAIR_COST_SCOPE",full_bounds=None,rows=rows,integer_grid_only=True,costs_stipulated_not_evidence=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
