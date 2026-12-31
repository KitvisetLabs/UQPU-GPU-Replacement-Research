import json,itertools
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    for sa,sb in ((F(1,4),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,4)),(F(3,8),F(5,8))):
        ca=min(F(1,16),a*(1-sa),sa*(1-a))
        vb=min(F(1,16),b*sb,(1-b)*(1-sb))
        for umin,vmin in ((F(0),F(0)),(F(1,64),F(1,128))):
            budget=F(1,16)
            cons=[(-1,0,-umin),(1,0,ca),(0,-1,-vmin),(0,1,vb),(1,1,budget)]
            vertices=set()
            for (p,q,t),(P,Q,T) in itertools.combinations(cons,2):
                det=p*Q-P*q
                if det:
                    u,v=F(t*Q-T*q,det),F(p*T-P*t,det)
                    if all(i*u+j*v<=k for i,j,k in cons):vertices.add((u,v))
            for w in (F(1,4),F(1,2),F(3,4)):
                d=(1-w)*sa+w*sb;r=(1-w)*a+w*b
                between=w*(1-w)*(b-a)*(sb-sa)
                vals=[between+(1-w)*u-w*v for u,v in vertices]
                for tau in (F(1,2),F(5,8)):
                    for eps in (F(1,64),F(1,32)):
                        lo=max(min(vals),-eps) if vals else None
                        hi=min(max(vals),eps) if vals else None
                        feasible=bool(vals) and d>=tau and lo<=hi
                        rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],compulsory_covariance=[str(umin),str(vmin)],joint_budget=str(budget),polygon_vertices=[list(map(str,z)) for z in sorted(vertices)],source_weight=str(w),minimum_support=str(tau),support_mass=str(d),marginal_tolerance=str(eps),joint_covariance_range=[str(min(vals)),str(max(vals))] if vals else [None,None],selected_score_exact=list(map(str,(r+lo/d,r+hi/d))) if feasible else [None,None]))
    assert len(rows)==96
    assert all(r["selected_score_exact"]==[None,None] for r in rows if F(r["support_mass"])<F(r["minimum_support"]))
    return dict(evidence_class="ACTUAL_HOST_SCM_INCLUSION_POLYGON_GRID",rows=rows,actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
