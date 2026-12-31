import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4);delta=(b-a)*(sb-sa);rows=[]
    lower=lambda w:delta*w*(1-w)-w/16
    upper=lambda w:delta*w*(1-w)+(1-w)/16
    threshold=1-F(1,16)/delta
    for sl,sh in ((F(1,4),F(3,4)),(F(1,2),F(5,8)),(F(7,10),F(3,4))):
        for tau in (F(1,2),F(5,8),F(3,4)):
            lo,hi=max(sl,(tau-sa)/(sb-sa)),sh
            for eps in (F(0),F(1,128),F(1,64),F(1,32),F(1,8)):
                support=lo<=hi
                exists=support and lower(hi)<=eps
                all_weights=support and lower(lo)<=eps
                all_joint=support and lower(hi)>=-eps and upper(lo)<=eps
                bracket=None
                if exists:
                    if all_weights:bracket=(lo,lo)
                    elif eps==0:bracket=(threshold,threshold)
                    else:
                        left,right=lo,hi
                        for _ in range(20):
                            mid=(left+right)/2
                            if lower(mid)>eps:left=mid
                            else:right=mid
                        assert lower(left)>eps>=lower(right)
                        bracket=(left,right)
                exact_marginal_zero=None
                outer=None
                if bracket:
                    outer=[max(F(0),a+(b-a)*bracket[0]-eps/tau),min(F(1),a+(b-a)*hi+eps/tau)]
                    if eps==0:exact_marginal_zero=outer
                rows.append(dict(stipulated_source_weight_band=[str(sl),str(sh)],minimum_support=str(tau),marginal_covariance_tolerance=str(eps),support_feasible=support,some_weight_can_satisfy=exists,every_weight_has_feasible_joint=all_weights,every_admitted_joint_satisfies=all_joint,lower_feasible_boundary_bracket=list(map(str,bracket)) if bracket else [None,None],upper_feasible_weight=str(hi) if exists else None,selected_score_conservative_outer_bounds=list(map(str,outer)) if outer else [None,None],selected_score_exact_if_marginal_zero=list(map(str,exact_marginal_zero)) if exact_marginal_zero else [None,None]))
    assert rows[0]["lower_feasible_boundary_bracket"]==["893/1288","893/1288"]
    assert rows[2]["some_weight_can_satisfy"] and not rows[2]["every_weight_has_feasible_joint"]
    assert rows[4]["every_admitted_joint_satisfies"]
    assert not rows[15]["some_weight_can_satisfy"] and not rows[16]["some_weight_can_satisfy"] and rows[17]["some_weight_can_satisfy"]
    assert all(not r["some_weight_can_satisfy"] for r in rows if not r["support_feasible"])
    return dict(evidence_class="ACTUAL_HOST_SCM_MARGINAL_TOLERANCE_SCOPE",rows=rows,bracket_bisections=20,actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
