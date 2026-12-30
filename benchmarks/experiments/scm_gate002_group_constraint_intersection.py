#!/usr/bin/env python3
"""SCM exact constraint intersection on ordinary synthetic group labels."""
import itertools,json
from fractions import Fraction as F
def packet():
    rec=[(2,(0,)),(5,(0,)),(6,(1,)),(8,(1,)),(5,(0,1)),(6,(0,1)),(None,(0,1)),(None,(1,))]
    assignments=[]
    for labels in itertools.product(*(x[1] for x in rec)):
        for missing in itertools.product((0,1),repeat=2):
            m=iter(missing);flags=sum(next(m) if x is None else int(x>=(4,7)[j]) for (x,_),j in zip(rec,labels))
            assignments.append((labels,flags))
    global5=lambda x:sum(x)==5
    a1=lambda x:x[4]+x[5]==1
    b1=lambda x:x[5]+x[6]==1
    a0=lambda x:x[4]+x[5]==0
    def result(name,conditions):
        vals=[f for x,f in assignments if all(c(x) for c in conditions)]
        return dict(case=name,feasible_assignments=len(vals),bounds=[str(F(min(vals),8)),str(F(max(vals),8))] if vals else None,disposition="bounded" if vals else "contradiction_hold")
    rows=[result("global5",[global5]),result("A1",[a1]),result("B1",[b1]),result("intersection",[global5,a1,b1]),result("A0",[a0]),result("contradiction",[global5,a0])]
    assert [r["feasible_assignments"] for r in rows]==[12,16,16,4,8,0]
    assert rows[3]["bounds"]==["3/8","5/8"] and rows[-1]["bounds"] is None
    return dict(evidence_class="ACTUAL_HOST_SCM_GROUP_CONSTRAINT_INTERSECTION",groups=8,rows=rows,individual_feasibility_not_joint_feasibility=True,missing_score_flags_unknown=True,declared_constraints_not_empirical_source=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
