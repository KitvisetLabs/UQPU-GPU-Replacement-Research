#!/usr/bin/env python3
"""Finite stipulated coupling permutations, conditional counts only."""
import itertools,json
from fractions import Fraction
from scm_gate002_shared_weight_coupling_admission import packet as prior
def packet():
    baseline=prior()
    rows=[]
    for b in (0,1,2,3):
        counts=[]
        for p in itertools.permutations((1,2,3)):
            weights=list(zip((1,2,3),p))
            a=sum(x<=b for x,y in weights);c=sum(y<=b for x,y in weights)
            joint=sum(x<=b and y<=b for x,y in weights)
            either=a+c-joint
            assert a==c==b
            counts.append(dict(permutation=p,joint=joint,either=either))
        j=[x["joint"] for x in counts];e=[x["either"] for x in counts]
        rows.append(dict(budget=b,permutations=counts,joint_count_range=[min(j),max(j)],either_count_range=[min(e),max(e)],individual_count=b,denominator=3))
    assert rows[1]["joint_count_range"]==[0,1] and rows[2]["joint_count_range"]==[1,2]
    assert rows[0]["joint_count_range"]==[0,0] and rows[3]["joint_count_range"]==[3,3]
    assert baseline["rows"][3]["joint"]==1
    return dict(evidence_class="ACTUAL_HOST_SCM_COUPLING_PERMUTATION_BUDGET_SCOPE",rows=rows,full_bounds=None,counts_not_probabilities=True,coupling_or_repair_selected=False,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
