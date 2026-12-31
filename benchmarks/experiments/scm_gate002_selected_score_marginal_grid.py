import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    def cov(r,s,lo,hi):return max(-r*s,r+s-1-r*s,lo),min(min(r,s)-r*s,hi)
    for sa,sb in ((F(1,4),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,4)),(F(3,8),F(5,8))):
        ca,cb=cov(a,sa,0,F(1,16)),cov(b,sb,-F(1,16),0)
        for w in (F(1,2),F(5,8),F(3,4)):
            d=(1-w)*sa+w*sb;r=(1-w)*a+w*b
            between=w*(1-w)*(b-a)*(sb-sa)
            low=(1-w)*ca[0]+w*cb[0]+between
            high=(1-w)*ca[1]+w*cb[1]+between
            for tau in (F(1,2),F(5,8)):
                for eps in (F(0),F(1,64),F(1,32)):
                    tl,th=max(low,-eps),min(high,eps)
                    valid=d>=tau and tl<=th
                    exact=(r+tl/d,r+th/d) if valid else None
                    outer=(max(F(0),r-eps/d),min(F(1),r+eps/d)) if d>=tau else None
                    if exact:assert outer[0]<=exact[0]<=exact[1]<=outer[1]
                    rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],stipulated_source_weight=str(w),minimum_support=str(tau),inclusion_mass=str(d),marginal_score=str(r),marginal_tolerance=str(eps),attainable_marginal_covariance=list(map(str,(low,high))),support_feasible=d>=tau,covariance_feasible=tl<=th,selected_score_exact_on_grid=list(map(str,exact)) if exact else [None,None],unclipped_outer_at_fixed_weight=list(map(str,outer)) if outer else [None,None]))
    assert rows[13]["selected_score_exact_on_grid"]==["16757/31600","3597/6320"]
    assert rows[18]["selected_score_exact_on_grid"]==["559/1264","559/1264"]
    assert rows[36]["selected_score_exact_on_grid"]==[None,None]
    assert all(r["selected_score_exact_on_grid"]==[r["marginal_score"]]*2 for r in rows if r["marginal_tolerance"]=="0" and r["selected_score_exact_on_grid"][0] is not None)
    return dict(evidence_class="ACTUAL_HOST_SCM_SELECTED_SCORE_MARGINAL_GRID",rows=rows,profile_covariance_intervals=[["0","1/16"],["-1/16","0"]],scope="finite stipulated grid, not continuous envelope",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
