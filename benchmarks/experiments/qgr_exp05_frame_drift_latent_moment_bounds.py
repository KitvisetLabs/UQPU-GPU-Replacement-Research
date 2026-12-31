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
    scope,other=(1,2),3
    ids=list(itertools.combinations(range(4),2))
    accepted=[ix for ix in ids if all(observe(orig,ix)!=observe(chain(j),ix) for j in scope)]
    missed=[ix for ix in accepted if observe(orig,ix)==observe(chain(other),ix)]
    def masses(w):
        mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
        return F(mass(accepted),mass(ids)),F(mass(missed),mass(ids))
    da,ea=scheme(*masses((1,2,3,4)))
    for label,w in (("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
        db,eb=scheme(*masses(w))
        for lam in (F(1,4),F(1,2),F(3,5)):
            for mu in (F(1,4),F(1,2),F(3,4)):
                for coupling,inds in (("aligned favorable adverse",((0,1,0,1),(1,0,1,0))),("cross favorable adverse",((0,1,1,0),(1,0,0,1))),("same direction",((0,0,0,0),(1,1,1,1)))):
                    i,j,k,l=inds[0];I,J,K,L=inds[1]
                    d0=(1-lam)*da[i]+lam*db[k];d1=(1-lam)*da[I]+lam*db[K]
                    support=d0+(d1-d0)*mu
                    def prod(x,y,z,t):return (x*z,(y-x)*z+x*(t-z),(y-x)*(t-z))
                    a=prod(da[i],da[I],ea[j],ea[J]);b=prod(db[k],db[K],eb[l],eb[L])
                    m0,m1,m2=((1-lam)*a[n]+lam*b[n] for n in range(3))
                    for cap in (F(1),F(1,32)):
                        low,high=mu*mu,min(mu,mu*mu+cap)
                        assert low<=high<=mu
                        masses_=[m0+m1*mu+m2*z for z in (low,high)]
                        interval=[min(masses_)/support,max(masses_)/support] if support>=F(4,5) else None
                        for gamma in (F(1,3),F(1,2)):
                            rows.append(dict(mixed_scheme=label,source_fraction=str(lam),latent_mean=str(mu),latent_variance_cap=str(cap),coupling=coupling,pooled_error_ceiling=str(gamma),expected_support=str(support),second_moment_bounds=list(map(str,(low,high))),expected_pooled_error_bounds=list(map(str,interval)) if interval else [None,None],possible=interval is not None and interval[0]<=gamma,robust=interval is not None and interval[1]<=gamma))
    assert len(rows)==216 and all(not r["robust"] or r["possible"] for r in rows)
    # Constraining variance never broadens admissible bounds for the same fixed mean.
    for n in range(0,len(rows),4):
        for i in (0,1):
            u,v=rows[n+i],rows[n+2+i]
            if u["expected_pooled_error_bounds"][0] is not None:
                A,B=map(F,u["expected_pooled_error_bounds"]);C,D=map(F,v["expected_pooled_error_bounds"])
                assert A<=C<=D<=B
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_LATENT_MOMENT_BOUNDS",rows=rows,declared_drift_set=[1,2],outside_drift=3,stipulated_error_radius="1/16",stipulated_nonzero_eligibility_radius="1/32",scope="stipulated mean and variance cap, not measured probability; ratio of expected masses",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
