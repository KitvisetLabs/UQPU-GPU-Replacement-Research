#!/usr/bin/env python3
"""Exact stipulated one-count uncertainty widens lower support guarantee."""
import itertools,json
from scm_gate002_partial_lower_support_scope import packet as prior
def packet():
    previous=prior();allp=list(itertools.product(range(1,4),repeat=3))
    partial=[p for p in allp if max(p.count(x) for x in range(1,4))<=2]
    rows=[]
    for k in (1,2,3):
        allowed=[p for p in partial if sum(x<=2 for x in p)>=k]
        counts=[sum(x<=2 and y<=2 for x,y in zip(range(1,4),p)) for p in allowed]
        rows.append(dict(stipulated_minimum=k,scenarios=len(allowed),joint_range=[min(counts),max(counts)]))
    assert [(r["scenarios"],r["joint_range"]) for r in rows]==[(24,[0,2]),(18,[1,2]),(6,[2,2])]
    assert rows[1]["joint_range"]==previous["rows"][2]["partly_observed_range"]
    return dict(evidence_class="ACTUAL_HOST_SCM_LOWER_SUPPORT_COUNT_UNCERTAINTY",rows=rows,uncertain_minimum_1_or_2=[0,2],full_bounds=None,counts_not_probabilities=True,coupling_or_repair_selected=False,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
