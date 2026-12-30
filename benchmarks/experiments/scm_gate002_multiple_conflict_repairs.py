#!/usr/bin/env python3
"""SCM finite alternative repair sets: two independent conflict cores."""
import itertools,json
from fractions import Fraction as F
def packet():
    rec=[(2,(0,)),(5,(0,)),(6,(1,)),(8,(1,)),(5,(0,1)),(6,(0,1)),(None,(0,1)),(None,(1,))]
    rows=[]
    for labels in itertools.product(*(x[1] for x in rec)):
        for missing in itertools.product((0,1),repeat=2):
            m=iter(missing);flags=sum(next(m) if x is None else int(x>=(4,7)[j]) for (x,_),j in zip(rec,labels))
            rows.append((labels,flags))
    cs={"G":lambda x:sum(x)==5,"D":lambda x:sum(x)==4,"A":lambda x:x[4]+x[5]==1,"B":lambda x:x[5]+x[6]==1,"C":lambda x:x[4]+x[6]==1}
    def vals(names):return [v for x,v in rows if all(cs[c](x) for c in names)]
    cores=[];repairs=[];union=[]
    for size in range(1,len(cs)+1):
        for group in itertools.combinations(cs,size):
            if not vals(group) and all(vals([x for x in group if x!=k]) for k in group):cores.append(list(group))
            keep=[k for k in cs if k not in group];v=vals(keep)
            if v and all(not vals([k for k in cs if k not in group or k==g]) for g in group):
                repairs.append(dict(removed=list(group),assignments=len(v),bounds=[str(F(min(v),8)),str(F(max(v),8))]));union.extend(v)
    assert cores==[["G","D"],["A","B","C"]] and len(repairs)==6
    assert all(len(r["removed"])==2 and r["assignments"]==4 for r in repairs)
    assert not vals(cs)
    return dict(evidence_class="ACTUAL_HOST_SCM_MULTIPLE_CONFLICT_REPAIRS",full_bounds=None,minimal_conflict_sets=cores,minimal_repair_candidates=repairs,conditional_repair_union_bounds=[str(F(min(union),8)),str(F(max(union),8))],no_repair_selected=True,conflict_not_culpability=True,missing_score_flags_unknown=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
