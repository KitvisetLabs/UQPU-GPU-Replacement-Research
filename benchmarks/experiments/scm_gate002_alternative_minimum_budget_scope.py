#!/usr/bin/env python3
"""SCM exact per-alternative admission budget extrema across stipulated weights."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"];base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alts=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for name,obs in (("G1_A1",{"G":1,"A":1}),("G1_D1",{"G":1,"D":1})):
        for x in alts:
            scores=[sum(x[k] for k in r["removed"]) for r in repairs];r=repairs[scores.index(min(scores))]
            budgets=[sum(w for (k,v),w in zip(obs.items(),ws) if x[k]!=v) for ws in itertools.product(range(1,4),repeat=2)]
            rows.append(dict(declaration=name,minimizer=r["removed"],minimum_possible_budget=min(budgets),minimum_all_weights_budget=max(budgets),conditional_bounds=r["bounds"]))
    ga=next(r for r in rows if r["declaration"]=="G1_A1" and r["minimizer"]==["G","A"]);db=next(r for r in rows if r["declaration"]=="G1_A1" and r["minimizer"]==["D","B"])
    assert (ga["minimum_possible_budget"],ga["minimum_all_weights_budget"])==(0,0) and (db["minimum_possible_budget"],db["minimum_all_weights_budget"])==(2,6)
    assert all((r["minimum_possible_budget"],r["minimum_all_weights_budget"])==(1,3) for r in rows if r["declaration"]=="G1_D1")
    return dict(evidence_class="ACTUAL_HOST_SCM_ALTERNATIVE_MINIMUM_BUDGET_SCOPE",full_bounds=None,rows=rows,existential_vs_all_weight_admission_distinct=True,budget_stipulated_not_measured=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
