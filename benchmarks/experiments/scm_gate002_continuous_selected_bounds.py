import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    for sa,sb in ((F(1,4),F(3,4)),(F(1,2),F(1,2))):
        delta=(b-a)*(sb-sa)
        low=lambda w:delta*w*(1-w)-w/16
        high=lambda w:delta*w*(1-w)+(1-w)/16
        d=lambda w:(1-w)*sa+w*sb
        r=lambda w:(1-w)*a+w*b
        # Both unclipped endpoints are ratios of affine numerators and positive affine denominators.
        assert all((b*sb+cb)*sa-(a*sa+ca)*sb>0 for ca,cb in ((0,-F(1,16)),(F(1,16),0)))
        for tau in (F(1,2),F(5,8)):
            lo,hi=F(1,4),F(3,4)
            if sb>sa:lo=max(lo,(tau-sa)/(sb-sa))
            elif sa<tau:lo,hi=F(1),F(0)
            for eps in (F(0),F(1,64),F(1,32),F(1,8)):
                support=lo<=hi
                assert b-a>eps*(sb-sa)/(tau*tau)
                exists=support and low(hi)<=eps
                bracket=None;lower_bracket=None;upper_exact=None
                def score(w,end):return r(w)+(max(low(w),-eps) if end==0 else min(high(w),eps))/d(w)
                if exists:
                    if low(lo)<=eps:bracket=(lo,lo)
                    elif eps==0:bracket=(1-F(1,16)/delta,)*2
                    else:
                        left,right=lo,hi
                        for _ in range(20):
                            mid=(left+right)/2
                            if low(mid)>eps:left=mid
                            else:right=mid
                        assert low(left)>eps>=low(right)
                        bracket=(left,right)
                    # At the irrational boundary score=r(w)+eps/d(w), monotone on support.
                    lower_bracket=(score(bracket[0],0),score(bracket[1],0)) if bracket[0]==bracket[1] else tuple(r(x)+eps/d(x) for x in bracket)
                    upper_exact=score(hi,1)
                exact=bracket is not None and bracket[0]==bracket[1]
                rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],minimum_support=str(tau),marginal_covariance_tolerance=str(eps),support_feasible=support,feasible_weight_exists=exists,lower_weight_bracket=list(map(str,bracket)) if bracket else [None,None],lower_selected_extremum_bracket=list(map(str,lower_bracket)) if lower_bracket else [None,None],upper_selected_extremum_exact=str(upper_exact) if upper_exact is not None else None,selected_score_extrema_exact=[str(lower_bracket[0]),str(upper_exact)] if exact else [None,None]))
    assert rows[0]["selected_score_extrema_exact"]==["3293/6320","3439/6320"]
    assert rows[1]["selected_score_extrema_exact"]==[None,None]
    assert rows[8]["selected_score_extrema_exact"]==["2151/6320","3439/6320"]
    assert all(not r["feasible_weight_exists"] for r in rows[12:])
    return dict(evidence_class="ACTUAL_HOST_SCM_CONTINUOUS_SELECTED_BOUNDS",rows=rows,profile_covariance_intervals=[["0","1/16"],["-1/16","0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
