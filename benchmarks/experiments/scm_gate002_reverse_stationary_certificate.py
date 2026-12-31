import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    sa,sb=F(3,4),F(1,4);delta=(b-a)*(sa-sb);ca=a*(1-sa);cb=-F(1,16)
    low=lambda w:-delta*w*(1-w)+w*cb
    high=lambda w:-delta*w*(1-w)+(1-w)*ca
    d=lambda w:(1-w)*sa+w*sb
    r=lambda w:(1-w)*a+w*b
    vh=(delta+ca)/(2*delta);vl=(delta-cb)/(2*delta)
    assert F(1,2)<vh<F(3,4) and F(1,2)<vl<F(3,4)
    assert all((b*sb+cB)*sa-(a*sa+cA)*sb>0 for cA,cB in ((0,cb),(ca,0)))
    for tau in (F(1,4),F(3,8),F(1,2),F(5,8),F(3,4)):
        lo,hi=F(1,4),min(F(3,4),(sa-tau)/(sa-sb))
        for eps in (F(0),F(1,64),F(3,128),F(1,32)):
            support=lo<=hi;pieces=[];bounds=None;lower_exact=None;upper_bracket=None
            if support:
                assert b-a>eps*(sa-sb)/(d(hi)*d(hi))
                # low<0 throughout; high convex, split at its stationary minimum.
                pts=sorted(set((lo,hi,max(lo,min(hi,vh)))))
                segments=list(zip(pts,pts[1:])) or [(lo,hi)]
                for x,y in segments:
                    fx,fy=high(x)>=-eps,high(y)>=-eps
                    if fx and fy:pieces.append(((x,x),(y,y)))
                    elif fx!=fy:
                        L,R=x,y
                        if eps==0 and x<=ca/delta<=y:L=R=ca/delta
                        else:
                            for _ in range(20):
                                m=(L+R)/2
                                if (high(m)>=-eps)==fx:L=m
                                else:R=m
                            assert (high(L)>=-eps)==fx and (high(R)>=-eps)==fy
                        pieces.append(((x,x),(L,R)) if fx else ((L,R),(y,y)))
                if len(pieces)==2 and pieces[0][1]==pieces[1][0]:pieces=[(pieces[0][0],pieces[1][1])]
                def score(w,end):return r(w)+(max(low(w),-eps) if end==0 else min(high(w),eps))/d(w)
                if pieces:
                    start,end=pieces[0][0],pieces[-1][1]
                    assert start[0]==start[1]
                    lower_exact=score(start[0],0)
                    upper_bracket=(score(end[0],1),score(end[1],1)) if end[0]==end[1] else tuple(r(x)-eps/d(x) for x in end)
                    if end[0]==end[1]:bounds=[str(lower_exact),str(upper_bracket[0])]
            rows.append(dict(minimum_support=str(tau),marginal_covariance_tolerance=str(eps),support_weight_band=[str(lo),str(hi)] if support else [None,None],upper_covariance_stationary=str(vh),lower_covariance_stationary=str(vl),upper_covariance_stationary_value=str(high(vh)),feasible_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in pieces],lower_selected_extremum_exact=str(lower_exact) if lower_exact is not None else None,upper_selected_extremum_bracket=list(map(str,upper_bracket)) if upper_bracket else [None,None],selected_score_extrema_exact=bounds or [None,None]))
    assert len(rows[2]["feasible_components"])==2 and len(rows[3]["feasible_components"])==1
    assert rows[0]["feasible_components"][0][1]==["1507/5152","1507/5152"]
    assert all(not r["feasible_components"] for r in rows[16:])
    return dict(evidence_class="ACTUAL_HOST_SCM_REVERSE_STATIONARY_CERTIFICATE",rows=rows,stipulated_inclusion=["3/4","1/4"],profile_covariance_intervals=[["0",str(ca)],[str(cb),"0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
