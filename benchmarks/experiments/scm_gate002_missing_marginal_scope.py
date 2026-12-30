#!/usr/bin/env python3
"""Exact synthetic admission with one missing stipulated marginal."""
import itertools,json
from scm_gate002_coupling_quantifier_budget_scope import packet as prior
def packet():
    baseline=prior();rows=[]
    for b in range(4):
        a=[sum(x<=b and y<=b for x,y in zip(range(1,4),p)) for p in itertools.permutations((1,2,3))]
        u=[sum(x<=b and y<=b for x,y in zip(range(1,4),p)) for p in itertools.product(range(1,4),repeat=3)]
        rows.append(dict(budget=b,known_bijective_joint_range=[min(a),max(a)],unknown_second_marginal_joint_range=[min(u),max(u)],known_scenarios=len(a),unknown_scenarios=len(u)))
    assert rows[2]["known_bijective_joint_range"]==[1,2] and rows[2]["unknown_second_marginal_joint_range"]==[0,2]
    assert rows[3]["unknown_second_marginal_joint_range"]==[3,3]
    assert baseline["requirements"][1]["universal_min_budget"]==2
    return dict(evidence_class="ACTUAL_HOST_SCM_MISSING_MARGINAL_SCOPE",rows=rows,full_bounds=None,counts_not_probabilities=True,coupling_or_repair_selected=False,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
