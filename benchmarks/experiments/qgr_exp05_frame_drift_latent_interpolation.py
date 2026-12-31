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
            for lam in (F(0),F(1,4),F(1,2),F(3,5),F(3,4)):
                for gamma in (F(1,3),F(1,2)):
                    tau=F(4,5)
                    for coupling,inds in (("aligned favorable adverse",((0,1,0,1),(1,0,1,0))),("cross favorable adverse",((0,1,1,0),(1,0,0,1))),("same direction",((0,0,0,0),(1,1,1,1)))):
                        i,j,k,l=inds[0];I,J,K,L=inds[1]
                        d0=(1-lam)*da[i]+lam*db[k];d1=(1-lam)*da[I]+lam*db[K]
                        def prod(x,y,z,t):return (x*(z-gamma),(y-x)*(z-gamma)+x*(t-z),(y-x)*(t-z))
                        a=prod(da[i],da[I],ea[j],ea[J]);b=prod(db[k],db[K],eb[l],eb[L])
                        q0,q1,q2=((1-lam)*a[n]+lam*b[n] for n in range(3))
                        q=lambda z:q0+q1*z+q2*z*z
                        lo,hi=F(0),F(1);slope=d1-d0
                        if slope>0:lo=max(lo,(tau-d0)/slope)
                        elif slope<0:hi=min(hi,(tau-d0)/slope)
                        elif d0<tau:lo,hi=F(1),F(0)
                        valid=lo<=hi
                        station=-q1/(2*q2) if q2 else None
                        pts=[lo,hi] if valid else []
                        if valid and station is not None and lo<=station<=hi:pts.append(station)
                        possible=valid and min(q(z) for z in pts)<=0
                        robust=min(d0,d1)>=tau and max(q(z) for z in [F(0),F(1)]+([station] if station is not None and 0<=station<=1 else []))<=0
                        endpoint_possible=any(dv>=tau and q(z)<=0 for z,dv in ((F(0),d0),(F(1),d1)))
                        endpoint_robust=min(d0,d1)>=tau and max(q(F(0)),q(F(1)))<=0
                        assert not endpoint_possible or possible
                        assert not robust or endpoint_robust
                        rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,source_fraction=str(lam),pooled_error_ceiling=str(gamma),coupling=coupling,support_latent_interval=list(map(str,(lo,hi))) if valid else [None,None],error_margin_polynomial=list(map(str,(q0,q1,q2))),interior_stationary=str(station) if station is not None and 0<station<1 else None,possible=possible,robust=robust,endpoint_possible=endpoint_possible,endpoint_robust=endpoint_robust))
    assert len(rows)==180 and any(r["interior_stationary"] is not None for r in rows)
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_LATENT_INTERPOLATION",rows=rows,stipulated_error_radius="1/16",stipulated_nonzero_eligibility_radius="1/32",coupling_scope="one shared affine latent parameter in [0,1], fixed source weight grid",zero_eligible_scope="structural zero",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
