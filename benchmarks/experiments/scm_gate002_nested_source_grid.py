import json,itertools
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
from scm_gate002_inclusion_polygon_grid import packet as coarse_prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    old=coarse_prior()["rows"]
    def merged(vals):
        result=[]
        for lo,hi in sorted(vals):
            if result and lo<=result[-1][1]:result[-1]=(result[-1][0],max(hi,result[-1][1]))
            else:result.append((lo,hi))
        return result
    for sa,sb in ((F(1,4),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,4)),(F(3,8),F(5,8))):
        ca=min(F(1,16),a*(1-sa),sa*(1-a));vb=min(F(1,16),b*sb,(1-b)*(1-sb))
        for umin,vmin in ((F(0),F(0)),(F(1,64),F(1,128))):
            budget=F(1,16);cons=[(-1,0,-umin),(1,0,ca),(0,-1,-vmin),(0,1,vb),(1,1,budget)]
            vertices=set()
            for (p,q,t),(P,Q,T) in itertools.combinations(cons,2):
                det=p*Q-P*q
                if det:
                    u,v=F(t*Q-T*q,det),F(p*T-P*t,det)
                    if all(i*u+j*v<=k for i,j,k in cons):vertices.add((u,v))
            for tau in (F(1,2),F(5,8)):
                for eps in (F(1,64),F(1,32)):
                    fine=[];coarse=[]
                    for w in (F(1,4),F(3,8),F(1,2),F(5,8),F(3,4)):
                        d=(1-w)*sa+w*sb;r=(1-w)*a+w*b
                        between=w*(1-w)*(b-a)*(sb-sa)
                        vals=[between+(1-w)*u-w*v for u,v in vertices]
                        lo=max(min(vals),-eps) if vals else None;hi=min(max(vals),eps) if vals else None
                        interval=(r+lo/d,r+hi/d) if vals and d>=tau and lo<=hi else None
                        if w in (F(1,4),F(1,2),F(3,4)):
                            ref=next(x for x in old if x["stipulated_inclusion"]==[str(sa),str(sb)] and x["compulsory_covariance"]==[str(umin),str(vmin)] and x["source_weight"]==str(w) and x["minimum_support"]==str(tau) and x["marginal_tolerance"]==str(eps))
                            assert ref["selected_score_exact"]==(list(map(str,interval)) if interval else [None,None])
                            if interval:coarse.append(interval)
                        if interval:fine.append(interval)
                    C,M=merged(coarse),merged(fine)
                    assert all(any(l<=a0<=b0<=h for l,h in M) for a0,b0 in C)
                    width=lambda v:sum((h-l for l,h in v),F(0))
                    rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],compulsory_covariance=[str(umin),str(vmin)],minimum_support=str(tau),marginal_tolerance=str(eps),coarse_feasible_points=len(coarse),fine_feasible_points=len(fine),coarse_union=[list(map(str,x)) for x in C],fine_union=[list(map(str,x)) for x in M],new_covered_width=str(width(M)-width(C)),coarse_component_count=len(C),fine_component_count=len(M)))
    assert len(rows)==32
    assert any(F(r["new_covered_width"])>0 for r in rows)
    return dict(evidence_class="ACTUAL_HOST_SCM_NESTED_SOURCE_GRID",rows=rows,coarse_grid=["1/4","1/2","3/4"],fine_grid=["1/4","3/8","1/2","5/8","3/4"],scope="finite sampled unions, not continuous evidence",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
