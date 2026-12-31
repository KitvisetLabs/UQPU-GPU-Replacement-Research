import json,itertools
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    sa,sb=F(3,4),F(1,4);delta=(b-a)*(sa-sb);ca=a*(1-sa);vb=F(1,16)
    d=lambda w:(1-w)*sa+w*sb;r=lambda w:(1-w)*a+w*b
    for budget,umin,vmin in ((F(1,16),F(0),F(1,128)),(F(1,16),F(1,64),F(1,128)),(F(1,16),F(1,32),F(1,128)),(F(1,32),F(1,32),F(1,64))):
        cons=[(-1,0,-umin),(1,0,ca),(0,-1,-vmin),(0,1,vb),(1,1,budget)]
        vertices=set()
        for (p,q,t),(P,Q,T) in itertools.combinations(cons,2):
            det=p*Q-P*q
            if det:
                u,v=F(t*Q-T*q,det),F(p*T-P*t,det)
                if all(i*u+j*v<=k for i,j,k in cons):vertices.add((u,v))
        valid=bool(vertices)
        if valid:
            umax=min(ca,budget-vmin);vmax=min(vb,budget-umin)
            assert (umax,vmin) in vertices and (umin,vmax) in vertices
            low=lambda w:-delta*w*(1-w)+(1-w)*umin-w*vmax
            high=lambda w:-delta*w*(1-w)+(1-w)*umax-w*vmin
            vh=(delta+umax+vmin)/(2*delta)
            assert all((b*sb-v)*sa-(a*sa+u)*sb>0 for u,v in ((umin,vmax),(umax,vmin)))
        for sl,sh in ((F(1,4),F(3,4)),(F(1,2),F(3,4)),(F(1,4),F(7,10))):
            for tau in (F(3,8),F(5,8)):
                lo,hi=sl,min(sh,(sa-tau)/(sa-sb))
                for eps in (F(3,128),F(1,32)):
                    pieces=[];selected=[];gap=None
                    if valid and lo<=hi:
                        assert b-a>eps*(sa-sb)/(d(hi)*d(hi))
                        pts=sorted(set((lo,hi,max(lo,min(hi,vh)))))
                        for x,y in list(zip(pts,pts[1:])) or [(lo,hi)]:
                            fx,fy=high(x)>=-eps,high(y)>=-eps
                            if fx and fy:pieces.append(((x,x),(y,y)))
                            elif fx!=fy:
                                L,R=x,y
                                for _ in range(20):
                                    m=(L+R)/2
                                    if (high(m)>=-eps)==fx:L=m
                                    else:R=m
                                assert (high(L)>=-eps)==fx and (high(R)>=-eps)==fy
                                pieces.append(((x,x),(L,R)) if fx else ((L,R),(y,y)))
                        if len(pieces)==2 and pieces[0][1]==pieces[1][0]:pieces=[(pieces[0][0],pieces[1][1])]
                        def score(w,end):return r(w)+(max(low(w),-eps) if end==0 else min(high(w),eps))/d(w)
                        def bracket_score(z,end):return (score(z[0],end),score(z[0],end)) if z[0]==z[1] else tuple(r(w)-eps/d(w) for w in z)
                        for st,en in pieces:selected.append((bracket_score(st,0),bracket_score(en,1)))
                        if len(selected)==2:gap=[selected[1][0][0]-selected[0][1][1],selected[1][0][1]-selected[0][1][0]]
                    rows.append(dict(joint_budget=str(budget),compulsory_positive_A=str(umin),compulsory_negative_B=str(vmin),stipulated_source_band=[str(sl),str(sh)],support_weight_band=[str(lo),str(hi)] if lo<=hi else [None,None],joint_polygon_vertices=[list(map(str,z)) for z in sorted(vertices)],minimum_support=str(tau),marginal_tolerance=str(eps),weight_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in pieces],selected_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in selected],selected_gap_width_bracket=list(map(str,gap)) if gap else [None,None],gap_certified=gap is not None and gap[0]>0))
    assert len(rows)==48
    assert rows[1]["gap_certified"] and rows[13]["gap_certified"] and rows[25]["gap_certified"]
    assert rows[1]["weight_components"]==rows[13]["weight_components"]==rows[25]["weight_components"]
    assert rows[1]["selected_gap_width_bracket"]==rows[13]["selected_gap_width_bracket"]==rows[25]["selected_gap_width_bracket"]
    assert all(not r["joint_polygon_vertices"] for r in rows[36:])
    return dict(evidence_class="ACTUAL_HOST_SCM_COMPULSORY_POLYGON_SOURCE_BANDS",rows=rows,stipulated_inclusion=["3/4","1/4"],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
