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
            for lam in (F(0),F(1,10),F(1,4),F(2,5),F(1,2),F(3,5),F(3,4),F(1)):
                ax=tuple((1-lam)*x for x in da);by=tuple(lam*y for y in db)
                corners=list(itertools.product(ax,by))
                for gamma in (F(1,3),F(1,2)):
                    tau=F(4,5)
                    # Clip the rectangle to the common support half-plane, then check linear error inequality.
                    points=[(x,y) for x,y in corners if x+y>=tau]
                    for x in ax:
                        if by[0]<=tau-x<=by[1]:points.append((x,tau-x))
                    for y in by:
                        if ax[0]<=tau-y<=ax[1]:points.append((tau-y,y))
                    q=lambda x,y,i:(ea[i]-gamma)*x+(eb[i]-gamma)*y
                    possible=bool(points) and min(q(x,y,0) for x,y in points)<=0
                    robust=all(x+y>=tau and q(x,y,1)<=0 for x,y in corners)
                    assert not robust or possible
                    rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,stipulated_source_fraction=str(lam),pooled_error_ceiling=str(gamma),pooled_support=str(tau),possible=possible,robust=robust,eligible_mass_interval=[str(ax[0]+by[0]),str(ax[1]+by[1])],possible_support_vertices=len(set(points)),minimum_error_margin_at_support=str(min(q(x,y,0) for x,y in points)) if points else None,worst_error_margin=str(max(q(x,y,1) for x,y in corners))))
    assert rows[0]["possible"] and not rows[0]["robust"]
    assert rows[4]["possible"] and not rows[4]["robust"]
    assert rows[5]["robust"]
    assert not rows[15]["possible"]
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_JOINT_RATE_UNCERTAINTY",rows=rows,stipulated_error_radius="1/16",stipulated_nonzero_eligibility_radius="1/32",zero_eligible_scope="structural zero; conditional error unused in zero mass",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
