#!/usr/bin/env python3
"""SCM synthetic scalar discrimination vs response criterion; no human or sensor data."""
import json,random
from statistics import NormalDist
def packet():
    nd=NormalDist();rng=random.Random(93002);n=20000
    noise=[rng.gauss(0,1) for _ in range(n)];signal=[rng.gauss(1,1) for _ in range(n)]
    rows=[]
    for t in (1.0,0.0):
        h=sum(x>=t for x in signal)/n;f=sum(x>=t for x in noise)/n
        zh,zf=nd.inv_cdf(h),nd.inv_cdf(f);d=zh-zf;c=-(zh+zf)/2
        assert abs(d-1)<.07 and abs(c-(t-.5))<.05
        precision=lambda p:p*h/(p*h+(1-p)*f)
        rows.append(dict(threshold=t,hit_rate=h,false_alarm_rate=f,d_prime=d,criterion=c,precision_equal_prevalence=precision(.5),precision_quarter_prevalence=precision(.25),analytic_hit=1-nd.cdf(t-1),analytic_false_alarm=1-nd.cdf(t)))
    assert rows[1]["hit_rate"]>rows[0]["hit_rate"] and rows[1]["false_alarm_rate"]>rows[0]["false_alarm_rate"]
    assert abs(rows[1]["d_prime"]-rows[0]["d_prime"])<.07
    assert all(r["precision_quarter_prevalence"]<r["precision_equal_prevalence"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_SCM_CRITERION_SENSITIVITY_SYNTHETIC",seed=93002,per_class=n,paired_scores=True,rows=rows,criterion_change_not_discrimination_gain=True,prevalence_changes_precision_not_fixed_conditional_rates=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
