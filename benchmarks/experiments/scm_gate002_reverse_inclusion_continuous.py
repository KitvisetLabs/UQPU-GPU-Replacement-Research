import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    sa,sb=F(3,4),F(1,4);delta=(b-a)*(sa-sb)
    ca=min(F(1,16),a*(1-sa));cb=-F(1,16)
    assert ca==F(1507,25280) and cb>=max(-b*sb,b+sb-1-b*sb)
    low=lambda w:-delta*w*(1-w)+w*cb
    high=lambda w:-delta*w*(1-w)+(1-w)*ca
    d=lambda w:(1-w)*sa+w*sb
    r=lambda w:(1-w)*a+w*b
    assert all((b*sb+cB)*sa-(a*sa+cA)*sb>0 for cA,cB in ((0,cb),(ca,0)))
    for tau in (F(1,2),F(5,8),F(3,4)):
        lo,hi=F(1,4),min(F(3,4),(sa-tau)/(sa-sb))
        for eps in (F(0),F(1,64),F(1,32),F(1,8)):
            support=lo<=hi
            assert b-a>eps*(sa-sb)/(tau*tau)
            exists=support and high(lo)>=-eps
            bracket=None;upper_bracket=None;lower_exact=None
            def score(w,end):return r(w)+(max(low(w),-eps) if end==0 else min(high(w),eps))/d(w)
            if exists:
                if high(hi)>=-eps:bracket=(hi,hi)
                elif eps==0:bracket=(ca/delta,)*2
                else:
                    left,right=lo,hi
                    for _ in range(20):
                        mid=(left+right)/2
                        if high(mid)>=-eps:left=mid
                        else:right=mid
                    assert high(left)>=-eps>high(right)
                    bracket=(left,right)
                lower_exact=score(lo,0)
                upper_bracket=(score(bracket[0],1),score(bracket[1],1)) if bracket[0]==bracket[1] else tuple(r(x)-eps/d(x) for x in bracket)
            exact=bracket is not None and bracket[0]==bracket[1]
            rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],minimum_support=str(tau),marginal_covariance_tolerance=str(eps),support_feasible=support,feasible_weight_exists=exists,lower_feasible_weight=str(lo) if exists else None,upper_weight_bracket=list(map(str,bracket)) if bracket else [None,None],lower_selected_extremum_exact=str(lower_exact) if lower_exact is not None else None,upper_selected_extremum_bracket=list(map(str,upper_bracket)) if upper_bracket else [None,None],selected_score_extrema_exact=[str(lower_exact),str(upper_bracket[0])] if exact else [None,None]))
    assert rows[0]["upper_weight_bracket"]==["1507/5152","1507/5152"]
    assert rows[1]["selected_score_extrema_exact"]==[None,None]
    assert rows[2]["upper_weight_bracket"]==["1/2","1/2"]
    assert all(r["feasible_weight_exists"] for r in rows[:8]) and all(not r["support_feasible"] for r in rows[8:])
    return dict(evidence_class="ACTUAL_HOST_SCM_REVERSE_INCLUSION_CONTINUOUS",rows=rows,profile_covariance_intervals_after_frechet=[["0",str(ca)],[str(cb),"0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
