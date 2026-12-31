import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4);delta=(b-a)*(sb-sa);rows=[]
    threshold=1-F(1,16)/delta
    assert threshold==F(893,1288)
    lower=lambda w:delta*w*(1-w)-w/16
    upper=lambda w:delta*w*(1-w)+(1-w)/16
    for sl,sh in ((F(1,4),F(3,4)),(F(1,2),F(5,8)),(F(5,8),F(3,4)),(F(7,10),F(3,4))):
        for tau in (F(1,2),F(5,8),F(3,4)):
            lo,hi=max(sl,(tau-sa)/(sb-sa)),sh
            support=lo<=hi
            zlo=max(lo,threshold)
            zero=support and zlo<=hi
            cv=None
            if support:
                candidates=[lo,hi]
                vertex=(delta-F(1,16))/(2*delta)
                if lo<=vertex<=hi:candidates.append(vertex)
                cv=[min(lower(lo),lower(hi)),max(upper(w) for w in candidates)]
            rows.append(dict(stipulated_source_weight_band=[str(sl),str(sh)],minimum_support=str(tau),feasible_support_weight_band=[str(lo),str(hi)] if support else [None,None],marginal_covariance_range=list(map(str,cv)) if cv else [None,None],marginal_zero_weight_band=[str(zlo),str(hi)] if zero else [None,None],selected_score_if_marginal_zero=[str((1-zlo)*a+zlo*b),str((1-hi)*a+hi*b)] if zero else [None,None]))
    assert rows[0]["marginal_zero_weight_band"]==["893/1288","3/4"]
    assert rows[3]["marginal_zero_weight_band"]==[None,None]
    assert rows[9]["marginal_zero_weight_band"]==["7/10","3/4"]
    assert all(rows[i]["feasible_support_weight_band"]==[None,None] for i in (2,5,8,11))
    return dict(evidence_class="ACTUAL_HOST_SCM_MARGINAL_ZERO_SOURCE_BAND",rows=rows,delta_between=str(delta),marginal_zero_threshold=str(threshold),actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
