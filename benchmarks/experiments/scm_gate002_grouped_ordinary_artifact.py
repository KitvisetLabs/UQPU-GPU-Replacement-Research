#!/usr/bin/env python3
"""SCM synthetic grouped ordinary artifact controls, no actual sensor or people."""
import json,random,math
from fractions import Fraction as F
from scm_gate002_multiplicity_leakage_null import tail
def packet():
    groups,repeats,k=4,3,4
    naive=tail(groups*repeats,k,9);group=tail(groups,k,3);strict=tail(groups,k,4)
    assert naive<F(1,20)<group and strict<F(1,20)
    rng=random.Random(92002);N=6000;counts=dict(naive=0,group_strict=0,heldout_shared_artifact=0,heldout_independent_label=0)
    for _ in range(N):
        # Ordinary latent artifact drives two generated views; no anomalous channel.
        artifact=[rng.randrange(k) for _ in range(groups)]
        view_a=artifact[:];view_b=[(x+1)%k for x in artifact]
        independent_target=[rng.randrange(k) for _ in artifact]
        predicted=[(v-1)%k for v in view_b]
        hits=sum(a==b for a,b in zip(predicted,independent_target))
        counts["naive"]+=repeats*hits>=9;counts["group_strict"]+=hits==4
        counts["heldout_shared_artifact"]+=sum(a==b for a,b in zip(predicted,view_a))==4
        counts["heldout_independent_label"]+=hits==4
    assert counts["heldout_shared_artifact"]==N and abs(counts["naive"]/N-float(group))<.02
    assert abs(counts["group_strict"]/N-float(strict))<.01
    return dict(evidence_class="ACTUAL_HOST_SCM_GROUPED_ORDINARY_ARTIFACT",seed=92002,trials=N,groups=groups,repeated_records_per_group=repeats,naive_record_tail=str(naive),exact_group_tail=str(group),exact_group_all_four_tail=str(strict),counts=counts,shared_artifact_not_anomalous=True,independent_unit="group",actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
