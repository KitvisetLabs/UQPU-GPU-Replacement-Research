#!/usr/bin/env python3
"""SCM union of admitted alternatives vs simultaneous admission under one grid."""
import json,itertools
from scm_gate002_alternative_minimum_budget_scope import packet as prior
def packet():
    rows=prior()["rows"];r={k:[] for k in ("G1_A1","G1_D1")}
    for x in rows:r[x["declaration"]].append(x)
    def mismatch_cost(decl,m,w1,w2):
        # For these four coupling alternatives, removed pair is unique minimizer and denotes low penalty=1.
        first,second=decl.split("_");return (w1 if first[0] not in m else 0)+(w2 if second[0] not in m else 0)
    out=[]
    for decl,pair in (("G1_A1",(("G","B"),("D","A"))),("G1_D1",(("G","A"),("D","A")))):
        for budget in (1,2,3):
            scenarios=[]
            for w1,w2 in itertools.product(range(1,4),repeat=2):
                admitted={tuple(x["minimizer"]) for x in r[decl] if mismatch_cost(decl,x["minimizer"],w1,w2)<=budget}
                scenarios.append(admitted)
            counts=[sum(m in x for x in scenarios) for m in pair]
            out.append(dict(declaration=decl,budget=budget,alternatives=pair,individual_admission_counts=counts,either_admission=sum(bool(set(pair)&x) for x in scenarios),joint_admission=sum(set(pair)<=x for x in scenarios),all_weights_joint=all(set(pair)<=x for x in scenarios)))
    assert out[0]["individual_admission_counts"]==[3,3] and out[0]["either_admission"]==5 and out[0]["joint_admission"]==1
    assert out[3]["individual_admission_counts"]==[3,3] and out[3]["either_admission"]==5 and out[3]["joint_admission"]==1
    assert out[2]["all_weights_joint"] and out[5]["all_weights_joint"]
    return dict(evidence_class="ACTUAL_HOST_SCM_JOINT_ALTERNATIVE_BUDGET_SCOPE",full_bounds=None,rows=out,union_not_simultaneous_admission=True,stipulated_grid_not_probability=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
