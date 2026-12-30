#!/usr/bin/env python3
"""SCM correlated stipulated repair weights with identical marginal supports."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"]
    base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    schemes={"independent":base,"coupled_G_A":[x for x in base if x["G"]==x["A"] and x["D"]==x["B"] and x["G"]+x["D"]==4],"coupled_G_B":[x for x in base if x["G"]==x["B"] and x["D"]==x["A"] and x["G"]+x["D"]==4]}
    rows=[]
    for name,sc in schemes.items():
        possible=set()
        for cost in sc:
            v=[sum(cost[k] for k in r["removed"]) for r in repairs];m=min(v);possible|={i for i,x in enumerate(v) if x==m}
        chosen=[repairs[i] for i in sorted(possible)]
        marg={k:sorted({x[k] for x in sc}) for k in sc[0]}
        rows.append(dict(case=name,scenarios=len(sc),marginal_support=marg,possible_minimizers=[r["removed"] for r in chosen],conditional_union_bounds=[str(min(F(r["bounds"][0]) for r in chosen)),str(max(F(r["bounds"][1]) for r in chosen))]))
    assert rows[0]["marginal_support"]==rows[1]["marginal_support"]==rows[2]["marginal_support"]
    assert [r["scenarios"] for r in rows]==[16,2,2]
    assert rows[0]["conditional_union_bounds"]==["1/4","3/4"] and rows[1]["conditional_union_bounds"]==["3/8","3/4"] and rows[2]["conditional_union_bounds"]==["1/4","5/8"]
    return dict(evidence_class="ACTUAL_HOST_SCM_COUPLED_REPAIR_COST_SCOPE",full_bounds=None,rows=rows,identical_marginal_supports_not_joint_constraints=True,costs_stipulated_not_evidence=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
