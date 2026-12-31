#!/usr/bin/env python3
"""Ordinary synthetic selection/reuse versus independent held-out null."""
import itertools,json
from fractions import Fraction

def packet():
    rows=list(itertools.product((0,1),repeat=4))
    passed=both=0
    for candidates in itertools.product(rows,repeat=3):
        # Predeclared tie-break: earliest candidate with highest count.
        selected=max(range(3),key=lambda i:sum(candidates[i]))
        if sum(candidates[selected])<3: continue
        passed+=1
        both+=sum(sum(held)>=3 for held in rows)
    assert passed==2765 and both==13825
    assert Fraction(both,passed*len(rows))==Fraction(5,16)
    assert Fraction(passed,4096)==1-Fraction(11,16)**3
    return dict(evidence_class="ACTUAL_HOST_SCM_SELECTION_HOLDOUT_NULL",training_scenarios=4096,training_pass=passed,paired_scenarios=65536,independent_both_pass=both,selected_reuse_conditional_pass="1",independent_holdout_conditional_pass="5/16",assumptions="stipulated independent fair synthetic binary rows",measured_false_positive_rate=None,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
