#!/usr/bin/env python3
"""SCM uncertain coupling with independently stipulated toy observations."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"]
    base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alternatives=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for label,cond in (("unrestricted",{}),("G1",{"G":1}),("G1_A1",{"G":1,"A":1}),("G1_B1",{"G":1,"B":1}),("G1_D1",{"G":1,"D":1})):
        cases=[x for x in alternatives if all(x[k]==v for k,v in cond.items())];chosen=set()
        for cost in cases:
            scores=[sum(cost[k] for k in r["removed"]) for r in repairs];m=min(scores);chosen|={i for i,v in enumerate(scores) if v==m}
        subset=[repairs[i] for i in sorted(chosen)]
        rows.append(dict(case=label,stipulated_restriction=cond,scenarios=len(cases),possible_minimizers=[r["removed"] for r in subset],conditional_bounds=[str(min(F(r["bounds"][0]) for r in subset)),str(max(F(r["bounds"][1]) for r in subset))] if subset else None))
    assert [r["scenarios"] for r in rows]==[4,2,1,1,0]
    assert [r["conditional_bounds"] for r in rows]==[["1/4","3/4"],["3/8","3/4"],["1/2","3/4"],["3/8","5/8"],None]
    return dict(evidence_class="ACTUAL_HOST_SCM_COUPLING_STIPULATED_RESTRICTION",full_bounds=None,rows=rows,restriction_is_stipulated_not_evidence=True,contradiction_not_zero=True,no_coupling_or_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
