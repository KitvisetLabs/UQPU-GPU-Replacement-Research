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
    vh=(delta+ca)/(2*delta)
    assert all((b*sb+cB)*sa-(a*sa+cA)*sb>0 for cA,cB in ((0,cb),(ca,0)))
    for sl,sh in ((F(1,4),F(3,4)),(F(1,2),F(3,4)),(F(1,4),F(7,10))):
        for eps in (F(3,128),F(49,2048),F(51,2048),F(53,2048)):
            lo,hi=sl,sh;pieces=[];selected=[];gap=None
            assert b-a>eps*(sa-sb)/(d(hi)*d(hi))
            pts=sorted(set((lo,hi,max(lo,min(hi,vh)))))
            for x,y in zip(pts,pts[1:]):
                fx,fy=high(x)>=-eps,high(y)>=-eps
                if fx and fy:pieces.append(((x,x),(y,y)))
                elif fx!=fy:
                    L,R=x,y
                    for _ in range(20):
                        mid=(L+R)/2
                        if (high(mid)>=-eps)==fx:L=mid
                        else:R=mid
                    assert (high(L)>=-eps)==fx and (high(R)>=-eps)==fy
                    pieces.append(((x,x),(L,R)) if fx else ((L,R),(y,y)))
            if len(pieces)==2 and pieces[0][1]==pieces[1][0]:pieces=[(pieces[0][0],pieces[1][1])]
            def score(w,end):return r(w)+(max(low(w),-eps) if end==0 else min(high(w),eps))/d(w)
            def bracket_score(z,end):
                return (score(z[0],end),score(z[0],end)) if z[0]==z[1] else tuple(r(w)-eps/d(w) for w in z)
            for st,en in pieces:selected.append((bracket_score(st,0),bracket_score(en,1)))
            if len(selected)==2:gap=[selected[1][0][0]-selected[0][1][1],selected[1][0][1]-selected[0][1][0]]
            rows.append(dict(stipulated_weight_band=[str(sl),str(sh)],marginal_covariance_tolerance=str(eps),weight_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in pieces],selected_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in selected],selected_gap_width_bracket=list(map(str,gap)) if gap else [None,None],gap_certified=gap is not None and gap[0]>0,global_envelope_brackets=[[str(z) for z in selected[0][0]],[str(z) for z in selected[-1][1]]] if selected else None))
    assert all(rows[i]["gap_certified"] for i in (0,1,2))
    assert len(rows[3]["selected_components"])==1 and not rows[3]["gap_certified"]
    assert all(not r["gap_certified"] for r in rows[8:])
    return dict(evidence_class="ACTUAL_HOST_SCM_STATIONARY_SELECTED_UNION",rows=rows,stipulated_inclusion=["3/4","1/4"],profile_covariance_intervals=[["0",str(ca)],[str(cb),"0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
