#!/usr/bin/env python3
"""SCM stipulated restriction reliability: bounded declaration errors."""
import itertools,json
from fractions import Fraction as F
from scm_gate002_multiple_conflict_repairs import packet as prior
def packet():
    repairs=prior()["minimal_repair_candidates"]
    base=[dict(zip(("G","D","A","B","C"),x+(5,))) for x in itertools.product((1,3),repeat=4)]
    alts=[x for x in base if x["G"]+x["D"]==4 and ((x["G"]==x["A"] and x["D"]==x["B"]) or (x["G"]==x["B"] and x["D"]==x["A"]))]
    rows=[]
    for label,obs in (("G1_A1",{"G":1,"A":1}),("G1_D1",{"G":1,"D":1})):
        for budget in (0,1,2):
            cases=[x for x in alts if sum(x[k]!=v for k,v in obs.items())<=budget];chosen=set()
            for x in cases:
                costs=[sum(x[k] for k in r["removed"]) for r in repairs];m=min(costs);chosen|={i for i,v in enumerate(costs) if v==m}
            sel=[repairs[i] for i in sorted(chosen)]
            rows.append(dict(case=label,max_wrong_declarations=budget,scenarios=len(cases),possible_minimizers=[r["removed"] for r in sel],conditional_bounds=[str(min(F(r["bounds"][0]) for r in sel)),str(max(F(r["bounds"][1]) for r in sel))] if sel else None))
    assert [r["scenarios"] for r in rows]==[1,3,4,0,4,4]
    assert rows[0]["conditional_bounds"]==["1/2","3/4"] and rows[1]["conditional_bounds"]==["1/4","3/4"] and rows[3]["conditional_bounds"] is None
    return dict(evidence_class="ACTUAL_HOST_SCM_RESTRICTION_RELIABILITY_SCOPE",full_bounds=None,rows=rows,declared_error_budget_not_empirical_reliability=True,no_coupling_or_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
