#!/usr/bin/env python3
"""SCM finite exact count constraints, uncertain declarations and contradiction."""
import itertools,json
from fractions import Fraction as F
def packet():
    rec=[(2,(0,)),(5,(0,)),(6,(1,)),(8,(1,)),(5,(0,1)),(6,(0,1)),(None,(0,1)),(None,(1,))]
    assignments=[]
    for labels in itertools.product(*(x[1] for x in rec)):
        for missing in itertools.product((0,1),repeat=2):
            m=iter(missing);flags=sum(next(m) if x is None else int(x>=(4,7)[j]) for (x,_),j in zip(rec,labels))
            assignments.append((sum(labels),flags))
    rows=[]
    for lo,hi in ((2,2),(3,3),(4,4),(5,5),(6,6),(7,7),(4,5),(2,7)):
        fits=[f for c,f in assignments if lo<=c<=hi]
        rows.append(dict(declared_high_interval=[lo,hi],feasible_assignments=len(fits),flag_bounds=[min(fits),max(fits)] if fits else None,rate_bounds=[str(F(min(fits),8)),str(F(max(fits),8))] if fits else None,disposition="bounded" if fits else "contradiction_hold"))
    assert [r["feasible_assignments"] for r in rows]==[0,4,12,12,4,0,24,32]
    assert rows[3]["flag_bounds"]==[2,5] and rows[6]["flag_bounds"]==[2,6] and rows[7]["flag_bounds"]==[2,6]
    assert rows[0]["rate_bounds"] is None and rows[5]["rate_bounds"] is None
    return dict(evidence_class="ACTUAL_HOST_SCM_DECLARED_COUNT_FEASIBILITY",groups=8,rows=rows,missing_score_flags_unresolved=True,infeasible_not_zero_or_confirmation=True,declared_count_not_empirical_identity=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
