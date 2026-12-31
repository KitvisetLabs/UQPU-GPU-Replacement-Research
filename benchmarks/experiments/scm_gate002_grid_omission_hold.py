import json,itertools
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]);rows=[]
    grid=(F(1,4),F(3,8),F(1,2),F(5,8),F(3,4))
    def merge(vals):
        out=[]
        for lo,hi in sorted(vals):
            if out and lo<=out[-1][1]:out[-1]=(out[-1][0],max(hi,out[-1][1]))
            else:out.append((lo,hi))
        return out
    for sa,sb in ((F(1,4),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,4)),(F(3,8),F(5,8))):
        ca=min(F(1,16),a*(1-sa),sa*(1-a));vb=min(F(1,16),b*sb,(1-b)*(1-sb))
        for umin,vmin in ((F(0),F(0)),(F(1,64),F(1,128))):
            cons=[(-1,0,-umin),(1,0,ca),(0,-1,-vmin),(0,1,vb),(1,1,F(1,16))]
            vertices=set()
            for (p,q,t),(P,Q,T) in itertools.combinations(cons,2):
                det=p*Q-P*q
                if det:
                    u,v=F(t*Q-T*q,det),F(p*T-P*t,det)
                    if all(i*u+j*v<=k for i,j,k in cons):vertices.add((u,v))
            for tau in (F(1,2),F(5,8)):
                for eps in (F(1,64),F(1,32)):
                    full={};outer={}
                    for w in grid:
                        d=(1-w)*sa+w*sb;r=(1-w)*a+w*b;between=w*(1-w)*(b-a)*(sb-sa)
                        vals=[between+(1-w)*u-w*v for u,v in vertices]
                        lo=max(min(vals),-eps) if vals else None;hi=min(max(vals),eps) if vals else None
                        full[w]=(r+lo/d,r+hi/d) if vals and d>=tau and lo<=hi else None
                        outer[w]=(max(F(0),r-eps/d),min(F(1),r+eps/d)) if d>=tau else None
                    truth=merge(z for z in full.values() if z)
                    for label,mask in (("complete",set()),("omit center",{F(1,2)}),("omit refined",{F(3,8),F(5,8)})):
                        observed=[full[w] for w in grid if w not in mask]
                        known_unknown=[w for w in mask if outer[w] is not None]
                        known_false=any(z is None for z in observed) or any(outer[w] is None for w in mask)
                        inner=merge(z for z in observed if z)
                        upper=merge([z for z in observed if z]+[outer[w] for w in known_unknown])
                        some=True if inner else None if known_unknown else False
                        all_grid=False if known_false else None if known_unknown else True
                        assert all(any(l<=x<=y<=h for l,h in truth) for x,y in inner)
                        assert all(any(l<=x<=y<=h for l,h in upper) for x,y in truth)
                        rows.append(dict(stipulated_inclusion=[str(sa),str(sb)],compulsory_covariance=[str(umin),str(vmin)],minimum_support=str(tau),marginal_tolerance=str(eps),manifest_scope=label,omitted_weights=list(map(str,sorted(mask))),omitted_support_possible=list(map(str,sorted(known_unknown))),some_grid_feasible=some,all_grid_feasible=all_grid,observed_inner_union=[list(map(str,z)) for z in inner],conservative_outer_union=[list(map(str,z)) for z in upper],oracle_full_union_for_validation=[list(map(str,z)) for z in truth]))
    assert len(rows)==96 and any(r["all_grid_feasible"] is None for r in rows)
    assert all(r["observed_inner_union"]==r["conservative_outer_union"] for r in rows if r["manifest_scope"]=="complete")
    return dict(evidence_class="ACTUAL_HOST_SCM_GRID_OMISSION_HOLD",rows=rows,scope="finite grid missing-result hold; oracle separate validation only",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
