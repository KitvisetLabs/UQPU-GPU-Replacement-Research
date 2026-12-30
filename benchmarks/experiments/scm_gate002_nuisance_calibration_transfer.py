#!/usr/bin/env python3
"""Synthetic held-out nuisance calibration transfer; independent group IDs."""
import json,random
from statistics import NormalDist
def quantile(x,p):return sorted(x)[int(p*len(x))]
def packet():
    rng=random.Random(95002);n=10000;shifts=(0.,.75);target=.84
    training={j:[rng.gauss(mu,1) for _ in range(n)] for j,mu in enumerate(shifts)}
    conditional={j:quantile(x,target) for j,x in training.items()}
    pooled=quantile(training[0]+training[1],target)
    held={j:([rng.gauss(mu,1) for _ in range(n)],[rng.gauss(mu+1,1) for _ in range(n)]) for j,mu in enumerate(shifts)}
    rows=[]
    for route in ("pooled","conditional"):
        rates=[]
        for j,(null,signal) in held.items():
            t=pooled if route=="pooled" else conditional[j]
            f=sum(x>=t for x in null)/n;h=sum(x>=t for x in signal)/n
            rates.append(dict(nuisance=j,threshold=t,false_alarm=f,hit=h))
        mix=lambda p:(1-p)*rates[0]["false_alarm"]+p*rates[1]["false_alarm"]
        rows.append(dict(route=route,rates=rates,balanced_false_alarm=mix(.5),held_scope_high_nuisance_false_alarm=mix(.9)))
    assert abs(rows[0]["balanced_false_alarm"]-.16)<.025
    assert rows[0]["held_scope_high_nuisance_false_alarm"]>.20
    assert all(abs(r["false_alarm"]-.16)<.025 for r in rows[1]["rates"])
    assert abs(rows[1]["held_scope_high_nuisance_false_alarm"]-.16)<.025
    return dict(evidence_class="ACTUAL_HOST_SCM_NUISANCE_CALIBRATION_TRANSFER",seed=95002,calibration_null_groups_per_nuisance=n,held_groups_per_class_per_nuisance=n,distinct_calibration_and_holdout=True,rows=rows,nuisance_id_declared_synthetic_only=True,unknown_nuisance_requires_hold=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
