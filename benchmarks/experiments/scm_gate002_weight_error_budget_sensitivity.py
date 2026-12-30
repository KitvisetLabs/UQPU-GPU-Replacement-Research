#!/usr/bin/env python3
"""SCM exact error-budget grid sensitivity, no conditional bound promoted."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"];base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alts=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for name,decl in (("G1_A1",{"G":1,"A":1}),("G1_D1",{"G":1,"D":1})):
        for budget in range(4):
            feasible=0;possible=set()
            for vals in itertools.product(range(1,4),repeat=2):
                w=dict(zip(decl,vals));cases=[x for x in alts if sum(w[k] for k,v in decl.items() if x[k]!=v)<=budget]
                if not cases:continue
                feasible+=1
                for x in cases:
                    costs=[sum(x[k] for k in r["removed"]) for r in repairs];m=min(costs);possible|={i for i,v in enumerate(costs) if v==m}
            subset=[repairs[i] for i in sorted(possible)]
            rows.append(dict(case=name,error_budget=budget,feasible_weight_scenarios=feasible,contradictory_weight_scenarios=9-feasible,conditional_union=[str(min(F(r["bounds"][0]) for r in subset)),str(max(F(r["bounds"][1]) for r in subset))] if subset else None,all_weight_scenarios_feasible=feasible==9))
    assert [r["feasible_weight_scenarios"] for r in rows]==[9,9,9,9,0,5,8,9]
    assert rows[0]["conditional_union"]==["1/2","3/4"] and rows[1]["conditional_union"]==["1/4","3/4"] and rows[4]["conditional_union"] is None
    return dict(evidence_class="ACTUAL_HOST_SCM_WEIGHT_ERROR_BUDGET_SENSITIVITY",full_bounds=None,rows=rows,budget_stipulated_not_measured=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
