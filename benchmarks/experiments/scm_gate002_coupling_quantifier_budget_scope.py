#!/usr/bin/env python3
"""Exact existential versus universal stipulated joint count budget."""
import json
from scm_gate002_coupling_permutation_budget_scope import packet as prior
def packet():
    rows=prior()["rows"];results=[]
    for k in range(4):
        low=min(r["budget"] for r in rows if r["joint_count_range"][1]>=k)
        high=min(r["budget"] for r in rows if r["joint_count_range"][0]>=k)
        results.append(dict(required_joint_count=k,existential_min_budget=low,universal_min_budget=high))
    assert [(x["existential_min_budget"],x["universal_min_budget"]) for x in results]==[(0,0),(1,2),(2,3),(3,3)]
    return dict(evidence_class="ACTUAL_HOST_SCM_COUPLING_QUANTIFIER_BUDGET_SCOPE",requirements=results,full_bounds=None,counts_not_probabilities=True,coupling_or_repair_selected=False,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
