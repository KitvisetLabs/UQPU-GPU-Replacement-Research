#!/usr/bin/env python3
"""SCM coupled shared error weights vs independent admission scenarios."""
import itertools,json
from scm_gate002_joint_alternative_budget_scope import packet as prior
def packet():
    baseline=prior();grid=list(itertools.product(range(1,4),repeat=2))
    schemes={"independent":grid,"equal":[x for x in grid if x[0]==x[1]],"complementary":[x for x in grid if sum(x)==4]}
    rows=[]
    for name,weights in schemes.items():
        for b in (1,2,3):
            left=sum(x[0]<=b for x in weights);right=sum(x[1]<=b for x in weights)
            rows.append(dict(case=name,budget=b,scenarios=len(weights),individual=[left,right],either=sum(x[0]<=b or x[1]<=b for x in weights),joint=sum(x[0]<=b and x[1]<=b for x in weights),marginals=[sorted({x[0] for x in weights}),sorted({x[1] for x in weights})]))
    assert rows[0]["joint"]==baseline["rows"][0]["joint_admission"]==1
    assert all(r["marginals"]==[[1,2,3],[1,2,3]] for r in rows)
    assert rows[3]["joint"]==1 and rows[6]["joint"]==0 and rows[6]["either"]==2
    assert rows[7]["joint"]==1 and rows[7]["either"]==3
    return dict(evidence_class="ACTUAL_HOST_SCM_SHARED_WEIGHT_COUPLING_ADMISSION",full_bounds=None,rows=rows,normalized_counts_not_probabilities=True,no_repair_or_coupling_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
