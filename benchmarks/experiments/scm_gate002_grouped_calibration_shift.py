#!/usr/bin/env python3
"""SCM grouped synthetic calibration shifts at fixed numerical threshold."""
import json,random,math
from statistics import NormalDist
def packet():
    rng=random.Random(94002);nd=NormalDist();n=10000;rep=3;threshold=1.
    noise=[rng.gauss(0,1) for _ in range(n)];signal=[rng.gauss(1,1) for _ in range(n)]
    rows=[]
    for name,ns,ss in (("baseline",0,0),("common_shift",.75,.75),("noise_only_shift",.75,0)):
        nh=sum(x+ss>=threshold for x in signal);nf=sum(x+ns>=threshold for x in noise)
        h,f=nh/n,nf/n;zh,zf=nd.inv_cdf(h),nd.inv_cdf(f)
        se=math.sqrt(f*(1-f)/n);naive_se=math.sqrt(f*(1-f)/(n*rep))
        rows.append(dict(case=name,hit=h,false_alarm=f,d_prime=zh-zf,relative_criterion=-(zh+zf)/2,noise_group_hits=nf,noise_record_hits=rep*nf,group_se=se,naive_repeated_record_se=naive_se,analytic_d_prime=1+ss-ns))
        assert abs((zh-zf)-(1+ss-ns))<.08 and abs(se/naive_se-math.sqrt(rep))<1e-12
    assert rows[1]["false_alarm"]>rows[0]["false_alarm"] and rows[1]["hit"]>rows[0]["hit"]
    assert abs(rows[1]["d_prime"]-rows[0]["d_prime"])<.08 and rows[2]["d_prime"]<.35
    return dict(evidence_class="ACTUAL_HOST_SCM_GROUPED_CALIBRATION_SHIFT",seed=94002,groups_per_class=n,repeated_records_per_group=rep,locked_threshold=threshold,rows=rows,relative_criterion_not_locked_by_absolute_threshold=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
