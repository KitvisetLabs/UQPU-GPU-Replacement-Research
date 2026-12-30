#!/usr/bin/env python3
"""SCM synthetic nuisance declaration uncertainty, held-out groups."""
import json,random
from scm_gate002_nuisance_calibration_transfer import quantile
def packet():
    rng=random.Random(96002);n=10000;mu=(0.,.75)
    t=[quantile([rng.gauss(m,1) for _ in range(n)],.84) for m in mu]
    null=[(j,rng.gauss(mu[j],1),rng.random()) for j in range(2) for _ in range(n)]
    rows=[]
    for label,error,missing in (("correct",0.,0.),("wrong_20pct",.2,0.),("wrong_100pct",1.,0.),("missing_20pct",0.,.2)):
        stats=[]
        for j in range(2):
            admitted=flags=wrong=unknown=0
            for truth,x,u in null:
                if truth!=j:continue
                if u<missing:unknown+=1;continue
                declared=1-truth if u<missing+error else truth
                wrong+=declared!=truth;admitted+=1;flags+=x>=t[declared]
            stats.append(dict(true_nuisance=j,admitted=admitted,unknown=unknown,wrong_declarations=wrong,flags=flags,conditional_false_alarm=flags/admitted,all_group_flag_rate=flags/n))
        rows.append(dict(case=label,groups=stats,high_nuisance_90pct_conditional=sum(w*r["conditional_false_alarm"] for w,r in zip((.1,.9),stats)),high_nuisance_90pct_coverage=sum(w*r["admitted"]/n for w,r in zip((.1,.9),stats))))
    assert abs(rows[0]["high_nuisance_90pct_conditional"]-.16)<.025
    assert rows[1]["high_nuisance_90pct_conditional"]>rows[0]["high_nuisance_90pct_conditional"]+.025
    assert rows[2]["high_nuisance_90pct_conditional"]>rows[1]["high_nuisance_90pct_conditional"]
    assert .77<rows[3]["high_nuisance_90pct_coverage"]<.83
    assert all(r["unknown"]>0 for r in rows[3]["groups"])
    return dict(evidence_class="ACTUAL_HOST_SCM_NUISANCE_DECLARATION_ERROR",seed=96002,groups_per_nuisance=n,thresholds=t,rows=rows,unknown_not_negative_or_positive=True,nuisance_labels_synthetic_only=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
