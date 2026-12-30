#!/usr/bin/env python3
"""Exact resistance total accumulation order versus operator spatial order."""
import json
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from qgr_exp05_weighted_maximum_principle_boundary import weighted,apply,solve
from qgr_exp05_resistance_coordinate_certificate import serialize,pin,certify
def packet():
    cases=[("two-five",[2,2,5,5,5,5,5],[5,5,5,5,5,2,2]),("three-four",[3,3,4,3,4,4,4],[3,3,3,4,4,4,4]),("two-three-four",[2,2,3,3,3,4,4],[2,3,3,3,4,4,2])]
    rows=[]
    for label,original,scheduled in cases:
        c=list(map(F,original));s=list(map(F,scheduled));assert sorted(c)==sorted(s)
        T=sum(1/v for v in c);assert T==sum(1/v for v in s)
        old=incremental(c,3);new=incremental(s,3);assert old[0] is None and new[0] and F(*new[0])==T
        n=len(c)-1;r=[F(1) if i==0 else F(0) for i in range(n)];z=[F(0)]*n
        raw=serialize(c,z);expected=pin(raw);got=certify(raw,expected,r);d,o,b=weighted(c,z,r);x,_=solve(d,o,b);assert apply(d,o,x)==r and got[1]==max(map(abs,x))
        swapped=serialize(s,z);assert certify(swapped,expected,r) is None
        d,o,b=weighted(s,z,r);y,_=solve(d,o,b);assert apply(d,o,y)==r
        rows.append(dict(case=label,original_operator=list(map(str,c)),sum_schedule=list(map(str,s)),exact_total=str(T),original_schedule_cap3_denied=old[1],alternative_schedule_cap3_admitted=True,original_operator_forward_inf=str(max(map(abs,x))),physically_reordered_operator_forward_inf=str(max(map(abs,y))),operator_pin_changed=pin(swapped)!=expected,original_pin_rejects_reordered_operator=True))
    assert any(r["original_operator_forward_inf"]!=r["physically_reordered_operator_forward_inf"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_RESISTANCE_SUM_ORDER_SCOPE",rows=rows,sum_reordering_not_operator_reordering=True,predeclared_cap3=True,physical_memory_peak=None,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
