#!/usr/bin/env python3
"""SCM robust union over unresolved stipulated cost coupling alternatives."""
import json
from fractions import Fraction as F
from scm_gate002_coupled_repair_cost_scope import packet as prior
def packet():
    rows=prior()["rows"];base=rows[0];alternatives=rows[1:]
    bounds=[tuple(F(v) for v in r["conditional_union_bounds"]) for r in alternatives]
    union=(min(x[0] for x in bounds),max(x[1] for x in bounds))
    intersection=(max(x[0] for x in bounds),min(x[1] for x in bounds))
    possible=sorted({tuple(m) for r in alternatives for m in r["possible_minimizers"]})
    common=set(tuple(m) for m in alternatives[0]["possible_minimizers"])
    for r in alternatives[1:]:common&=set(tuple(m) for m in r["possible_minimizers"])
    assert tuple(F(x) for x in base["conditional_union_bounds"])==union==(F(1,4),F(3,4))
    assert intersection==(F(3,8),F(5,8)) and not common and len(possible)==4
    return dict(evidence_class="ACTUAL_HOST_SCM_UNCERTAIN_COUPLING_UNION",full_bounds=None,alternative_count=len(alternatives),allowed_minimizers_union=possible,minimizer_intersection=sorted(common),conditional_robust_union=[str(x) for x in union],interval_intersection=[str(x) for x in intersection],intersection_excludes_feasible_extrema=True,excluded_witness_extrema=[str(union[0]),str(union[1])],independent_support_union_matches=True,no_coupling_or_repair_selected=True,actual_sensing=False,actual_communication=False,entity_identified=False,scm_evidence_state="E0/E1_CONTROL_ONLY")
if __name__=="__main__":print(json.dumps(packet(),indent=2))
