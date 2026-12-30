#!/usr/bin/env python3
"""Exact synthetic partial multiplicity constraint versus unknown marginal."""
import itertools,json
from scm_gate002_missing_marginal_scope import packet as prior
def packet():
    base=prior();allp=list(itertools.product(range(1,4),repeat=3))
    partial=[p for p in allp if max(p.count(x) for x in range(1,4))<=2]
    known=list(itertools.permutations(range(1,4)))
    rows=[]
    for b in range(4):
        def rng(ps):
            v=[sum(x<=b and y<=b for x,y in zip(range(1,4),p)) for p in ps];return [min(v),max(v)]
        rows.append(dict(budget=b,known_range=rng(known),partial_range=rng(partial),missing_range=rng(allp)))
    assert len(partial)==24 and len(known)==6 and len(allp)==27
    assert rows[2]["partial_range"]==[0,2] and rows[2]["known_range"]==[1,2]
    assert rows[2]["missing_range"]==base["rows"][2]["unknown_second_marginal_joint_range"]
    return dict(evidence_class="ACTUAL_HOST_SCM_PARTIAL_MULTIPLICITY_SCOPE",known_scenarios=6,partial_scenarios=24,missing_scenarios=27,rows=rows,full_bounds=None,counts_not_probabilities=True,coupling_or_repair_selected=False,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
