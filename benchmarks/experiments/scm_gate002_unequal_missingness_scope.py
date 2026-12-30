#!/usr/bin/env python3
"""SCM unequal synthetic missingness and coverage-weighted reporting."""
import json,random
from scm_gate002_nuisance_calibration_transfer import quantile
def packet():
    rng=random.Random(97002);n=10000;mu=(0.,.75);w=(.1,.9)
    t=[quantile([rng.gauss(m,1) for _ in range(n)],.84) for m in mu]
    held=[[(rng.gauss(m,1),rng.random()) for _ in range(n)] for m in mu]
    rows=[]
    for label in ("complete","unequal_random","score_dependent"):
        strata=[]
        for j,items in enumerate(held):
            admitted=flags=0
            for x,u in items:
                missing=(label=="unequal_random" and u<(.1,.6)[j]) or (label=="score_dependent" and j==1 and x>=t[j])
                if not missing:admitted+=1;flags+=x>=t[j]
            strata.append(dict(nuisance=j,admitted=admitted,unknown=n-admitted,flags=flags,conditional_rate=flags/admitted,coverage=admitted/n))
        cov=sum(wi*r["coverage"] for wi,r in zip(w,strata))
        all_flags=sum(wi*r["flags"]/n for wi,r in zip(w,strata))
        old=sum(wi*r["conditional_rate"] for wi,r in zip(w,strata))
        rows.append(dict(case=label,strata=strata,coverage=cov,conditional_among_admitted=all_flags/cov,preselection_standardized_stratum_rate=old,all_groups_observed_flags=all_flags,missing_outcome_worst_case_upper=all_flags+1-cov))
    assert rows[0]["coverage"]==1 and .42<rows[1]["coverage"]<.48
    assert abs(rows[1]["conditional_among_admitted"]-rows[1]["preselection_standardized_stratum_rate"])>1e-5
    assert rows[2]["strata"][1]["conditional_rate"]==0 and rows[2]["strata"][1]["unknown"]>0
    assert rows[2]["missing_outcome_worst_case_upper"]>=rows[0]["all_groups_observed_flags"]-1e-12
    return dict(evidence_class="ACTUAL_HOST_SCM_UNEQUAL_MISSINGNESS_SCOPE",seed=97002,groups_per_stratum=n,preselection_weights=w,rows=rows,unknown_not_negative=True,source_identification_not_established=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
