import json,itertools
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    sa,sb=F(3,4),F(1,4);delta=(b-a)*(sa-sb);ca=a*(1-sa);vb=F(1,16)
    d=lambda w:(1-w)*sa+w*sb;r=lambda w:(1-w)*a+w*b
    for budget,vmin in ((F(1,8),F(0)),(F(1,16),F(0)),(F(1,16),F(1,128)),(F(1,16),F(1,64)),(F(1,128),F(1,64))):
        cons=[(-1,0,0),(1,0,ca),(0,-1,-vmin),(0,1,vb),(1,1,budget)]
        vertices=set()
        for (p,q,t),(P,Q,T) in itertools.combinations(cons,2):
            det=p*Q-P*q
            if det:
                u,v=F(t*Q-T*q,det),F(p*T-P*t,det)
                if all(i*u+j*v<=k for i,j,k in cons):vertices.add((u,v))
        valid=bool(vertices)
        if valid:
            umax=min(ca,budget-vmin);vmax=min(vb,budget)
            assert (umax,vmin) in vertices and (F(0),vmax) in vertices
            low=lambda w:-delta*w*(1-w)-w*vmax
            high=lambda w:-delta*w*(1-w)+(1-w)*umax-w*vmin
            vh=(delta+umax+vmin)/(2*delta)
            assert all((b*sb-v)*sa-(a*sa+u)*sb>0 for u,v in ((0,vmax),(umax,vmin)))
        for tau in (F(3,8),F(5,8)):
            lo,hi=F(1,4),min(F(3,4),(sa-tau)/(sa-sb))
            for eps in (F(3,128),F(1,32),F(1,16)):
                pieces=[];selected=[];gap=None
                if valid:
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
                rows.append(dict(joint_budget=str(budget),compulsory_negative_B=str(vmin),joint_polygon_vertices=[list(map(str,z)) for z in sorted(vertices)],minimum_support=str(tau),marginal_tolerance=str(eps),weight_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in pieces],selected_components=[[[str(z) for z in x],[str(z) for z in y]] for x,y in selected],selected_gap_width_bracket=list(map(str,gap)) if gap else [None,None],gap_certified=gap is not None and gap[0]>0))
    assert rows[0]["weight_components"]==rows[6]["weight_components"] and rows[0]["selected_components"]==rows[6]["selected_components"]
    assert len(rows[0]["weight_components"])==2 and len(rows[12]["weight_components"])==1
    assert len(rows[13]["weight_components"])==2
    assert all(not r["joint_polygon_vertices"] for r in rows[24:])
    return dict(evidence_class="ACTUAL_HOST_SCM_JOINT_POLYGON_CONTINUOUS_WEIGHT",rows=rows,stipulated_inclusion=["3/4","1/4"],stipulated_source_band=["1/4","3/4"],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
