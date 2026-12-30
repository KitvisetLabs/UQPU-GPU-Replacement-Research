#!/usr/bin/env python3
"""SCM independently stipulated unequal declaration error weights."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"];base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alts=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for label,obs in (("G1_A1",{"G":1,"A":1}),("G1_D1",{"G":1,"D":1})):
        keys=list(obs)
        for name,w in (("equal",(1,1)),("first_priority",(3,1)),("second_priority",(1,3))):
            weights=dict(zip(keys,w));cases=[x for x in alts if sum(weights[k] for k,v in obs.items() if x[k]!=v)<=1];chosen=set()
            for x in cases:
                scores=[sum(x[k] for k in r["removed"]) for r in repairs];m=min(scores);chosen|={i for i,c in enumerate(scores) if c==m}
            sel=[repairs[i] for i in sorted(chosen)]
            rows.append(dict(case=label,weights=weights,error_cost_budget=1,scenarios=len(cases),minimizers=[r["removed"] for r in sel],conditional_bounds=[str(min(F(r["bounds"][0]) for r in sel)),str(max(F(r["bounds"][1]) for r in sel))] if sel else None))
    assert [r["scenarios"] for r in rows]==[3,2,2,4,2,2]
    assert [r["conditional_bounds"] for r in rows]==[["1/4","3/4"],["3/8","3/4"],["1/4","3/4"],["1/4","3/4"],["3/8","3/4"],["1/4","5/8"]]
    return dict(evidence_class="ACTUAL_HOST_SCM_WEIGHTED_DECLARATION_RELIABILITY",full_bounds=None,rows=rows,weights_stipulated_not_empirical_reliability=True,no_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
