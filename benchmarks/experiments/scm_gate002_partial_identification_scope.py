#!/usr/bin/env python3
"""SCM exact finite partial identification under uncertain nuisance and score."""
import json,itertools
from fractions import Fraction as F
def packet():
    # Scores in quarter units; low/high nuisance thresholds 4 and 7.
    records=[(2,(0,)),(5,(0,)),(6,(1,)),(8,(1,)),(5,(0,1)),(6,(0,1)),(None,(0,1)),(None,(1,))]
    def possibilities(high_count=None):
        out=[]
        for labels in itertools.product(*(x[1] for x in records)):
            if high_count is not None and sum(labels)!=high_count:continue
            missing=[i for i,(value,_) in enumerate(records) if value is None]
            for flags in itertools.product((0,1),repeat=len(missing)):
                m=dict(zip(missing,flags));hits=sum(m[i] if x[0] is None else int(x[0]>=(4,7)[labels[i]]) for i,x in enumerate(records))
                out.append(hits)
        return sorted(set(out)),len(out)
    unrestricted,n=possibilities();known,k=possibilities(5)
    assert unrestricted==list(range(2,7)) and known==list(range(2,6))
    assert k<n
    # No assumption of common truly observed labels; complete-case rate differs from bounds.
    known_measured=[(x,labels[0]) for x,labels in records if x is not None and len(labels)==1]
    observed=sum(v>=(4,7)[j] for v,j in known_measured)
    return dict(evidence_class="ACTUAL_HOST_SCM_PARTIAL_IDENTIFICATION_SCOPE",groups=len(records),scores_quarter_unit=True,threshold_quarter_units=[4,7],unrestricted_assignments=n,unrestricted_flags=unrestricted,unrestricted_rate_bounds=[str(F(min(unrestricted),len(records))),str(F(max(unrestricted),len(records)))],declared_high_count=5,constrained_assignments=k,constrained_flags=known,constrained_rate_bounds=[str(F(min(known),len(records))),str(F(max(known),len(records)))],complete_case_count=len(known_measured),complete_case_rate=str(F(observed,len(known_measured))),declared_count_not_empirical_identity=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
