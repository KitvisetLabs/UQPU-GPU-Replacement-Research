import hashlib,itertools,json,math
from fractions import Fraction as F
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    def chain(change_at=None):
        xs=[]
        for i in range(4):
            row={"revision":i+1,"content":"Y" if i==change_at else "X"}
            if xs:row["prior"]=pin(xs[-1])
            xs.append(row)
        return xs
    orig=chain()
    def observe(xs,ids):return pin({"indices":list(ids),"pins":[pin(xs[i]) for i in ids]})
    rows=[]
    def band(x,eps):return (max(F(0),x-eps),min(F(1),x+eps))
    def scheme(d,m):return (band(d,F(1,32)),band(m/d,F(1,16))) if d else ((F(0),F(0)),(F(0),F(0)))
    for scope,other in (((1,2),3),((2,3),1),((1,3),2)):
        ids=list(itertools.combinations(range(4),2))
        accepted=[ix for ix in ids if all(observe(orig,ix)!=observe(chain(j),ix) for j in scope)]
        missed=[ix for ix in accepted if observe(orig,ix)==observe(chain(other),ix)]
        def masses(w):
            mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
            return F(mass(accepted),mass(ids)),F(mass(missed),mass(ids))
        da,ea=scheme(*masses((1,2,3,4)))
        for label,w in (("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
            db,eb=scheme(*masses(w))
            for gamma in (F(1,3),F(1,2)):
                tau=F(4,5)
                for coupling,inds in (("aligned favorable adverse",((0,1,0,1),(1,0,1,0))),("cross favorable adverse",((0,1,1,0),(1,0,0,1))),("same direction",((0,0,0,0),(1,1,1,1)))):
                    intervals=[]
                    for i,j,k,l in inds:
                        x,y=da[i],db[k];ex,ey=ea[j],eb[l]
                        lo,hi=F(0),F(1)
                        for intercept,slope in ((tau-x,x-y),((ex-gamma)*x,(ey-gamma)*y-(ex-gamma)*x)):
                            if slope>0:hi=min(hi,-intercept/slope)
                            elif slope<0:lo=max(lo,-intercept/slope)
                            elif intercept>0:lo,hi=F(1),F(0)
                        intervals.append((lo,hi) if lo<=hi else None)
                    union=[]
                    for x,y in sorted(z for z in intervals if z is not None):
                        if union and x<=union[-1][1]:union[-1]=(union[-1][0],max(y,union[-1][1]))
                        else:union.append((x,y))
                    robust=(max(z[0] for z in intervals),min(z[1] for z in intervals)) if all(z is not None for z in intervals) else None
                    if robust and robust[0]>robust[1]:robust=None
                    rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,pooled_error_ceiling=str(gamma),pooled_support=str(tau),coupling=coupling,scenario_endpoint_indices=[list(z) for z in inds],scenario_source_intervals=[list(map(str,z)) if z else [None,None] for z in intervals],possible_union=[list(map(str,z)) for z in union],robust_intersection=list(map(str,robust)) if robust else [None,None]))
    assert all(r["possible_union"] for r in rows[:6])
    assert all(r["robust_intersection"]==[None,None] for r in rows[:3])
    assert rows[3]["robust_intersection"]==["0","25/64"]
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_COUPLED_RATE_SCENARIOS",rows=rows,stipulated_error_radius="1/16",stipulated_nonzero_eligibility_radius="1/32",coupling_scope="two finite correlated scenarios per label, not continuum",zero_eligible_scope="structural zero; conditional error unused in zero mass",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
