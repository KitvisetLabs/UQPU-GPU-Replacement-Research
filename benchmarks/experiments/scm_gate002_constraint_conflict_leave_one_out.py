#!/usr/bin/env python3
"""SCM exact leave-one-out conflict scope on synthetic null groups."""
import itertools,json
from fractions import Fraction as F
def packet():
    rec=[(2,(0,)),(5,(0,)),(6,(1,)),(8,(1,)),(5,(0,1)),(6,(0,1)),(None,(0,1)),(None,(1,))]
    rows=[]
    for labels in itertools.product(*(x[1] for x in rec)):
        for missing in itertools.product((0,1),repeat=2):
            m=iter(missing);flags=sum(next(m) if x is None else int(x>=(4,7)[j]) for (x,_),j in zip(rec,labels))
            rows.append((labels,flags))
    cs={"G":lambda x:sum(x)==5,"A":lambda x:x[4]+x[5]==1,"B":lambda x:x[5]+x[6]==1,"C":lambda x:x[4]+x[6]==1}
    def eval(names):
        f=[v for x,v in rows if all(cs[c](x) for c in names)]
        return dict(constraints=list(names),feasible=len(f),bounds=[str(F(min(f),8)),str(F(max(f),8))] if f else None)
    full=eval(cs);loo=[dict(removed=k,**eval([x for x in cs if x!=k])) for k in cs]
    cores=[]
    for size in range(1,len(cs)+1):
        for group in itertools.combinations(cs,size):
            if not eval(group)["feasible"] and all(eval([x for x in group if x!=k])["feasible"] for k in group):cores.append(list(group))
    assert full["bounds"] is None and cores==[["A","B","C"]]
    assert [r["feasible"] for r in loo]==[0,4,4,4]
    return dict(evidence_class="ACTUAL_HOST_SCM_CONSTRAINT_CONFLICT_LEAVE_ONE_OUT",full=full,leave_one_out=loo,minimal_incompatible_sets=cores,conflict_not_culpability=True,missing_score_flags_unknown=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
