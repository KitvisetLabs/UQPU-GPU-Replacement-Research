import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    sa,sb=F(3,4),F(1,4);delta=(b-a)*(sa-sb);ca=a*(1-sa);vb=F(1,16)
    assert -vb>=max(-b*sb,b+sb-1-b*sb)
    for budget,vmin in ((F(1,8),F(0)),(F(1,16),F(0)),(F(1,16),F(1,128)),(F(1,16),F(1,64)),(F(1,128),F(1,64))):
        valid=vmin<=min(vb,budget)
        umax=min(ca,budget-vmin) if valid else None
        vmax=min(vb,budget) if valid else None
        simultaneous=valid and umax+vmax<=budget
        for w in (F(1,4),F(1,2),F(3,4)):
            d=(1-w)*sa+w*sb;r=(1-w)*a+w*b;between=-delta*w*(1-w)
            for eps in (F(0),F(3,128),F(1,32)):
                low=between-w*vmax if valid else None
                high=between+(1-w)*umax-w*vmin if valid else None
                tl,th=(max(low,-eps),min(high,eps)) if valid else (None,None)
                feasible=valid and tl<=th
                rows.append(dict(stipulated_joint_budget=str(budget),stipulated_minimum_negative_B=str(vmin),stipulated_weight=str(w),marginal_tolerance=str(eps),joint_budget_feasible=valid,individual_maxima_simultaneously_feasible=simultaneous,attainable_maximal_positive_A=str(umax) if valid else None,attainable_maximal_negative_B_magnitude=str(vmax) if valid else None,marginal_covariance_range=[str(low),str(high)] if valid else [None,None],selected_score_exact_on_grid=list(map(str,(r+tl/d,r+th/d))) if feasible else [None,None]))
    assert all(rows[i]["selected_score_exact_on_grid"]==rows[i+9]["selected_score_exact_on_grid"] for i in range(9))
    assert rows[0]["individual_maxima_simultaneously_feasible"] and not rows[9]["individual_maxima_simultaneously_feasible"]
    assert rows[16]["selected_score_exact_on_grid"][0] is not None and rows[25]["selected_score_exact_on_grid"]==[None,None]
    assert all(not r["joint_budget_feasible"] for r in rows[36:])
    return dict(evidence_class="ACTUAL_HOST_SCM_COUPLED_COVARIANCE_BUDGET_GRID",rows=rows,stipulated_inclusion=["3/4","1/4"],minimum_support="3/8",scope="finite stipulated grid only",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
