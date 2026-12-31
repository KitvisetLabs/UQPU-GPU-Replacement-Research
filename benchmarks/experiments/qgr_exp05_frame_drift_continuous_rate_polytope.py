import hashlib,itertools,json,math
from fractions import Fraction as F
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def det(a):return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
def solve(rows):
    a=[[F(z) for z in r[:3]] for r in rows];b=[F(r[3]) for r in rows];d=det(a)
    if d==0:return None
    return tuple(det([[b[i] if j==k else a[i][j] for j in range(3)] for i in range(3)])/d for k in range(3))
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
                # Variables lambda,x,y; x and y are weighted eligibility contributions.
                cons=[(-1,0,0,0),(1,0,0,1),(-da[0],-1,0,-da[0]),(da[1],1,0,da[1]),(db[0],0,-1,0),(-db[1],0,1,0),(0,-1,-1,-tau),(0,ea[0]-gamma,eb[0]-gamma,0)]
                vertices=set()
                for rs in itertools.combinations(cons,3):
                    z=solve(rs)
                    if z is not None and all(sum(r[i]*z[i] for i in range(3))<=r[3] for r in cons):vertices.add(z)
                possible=(min(z[0] for z in vertices),max(z[0] for z in vertices)) if vertices else None
                lo,hi=F(0),F(1)
                # Robust across eligibility corners with upper conditional errors.
                for x,y in itertools.product(da,db):
                    for intercept,slope in ((tau-x,x-y),((ea[1]-gamma)*x,(eb[1]-gamma)*y-(ea[1]-gamma)*x)):
                        if slope>0:hi=min(hi,-intercept/slope)
                        elif slope<0:lo=max(lo,-intercept/slope)
                        elif intercept>0:lo,hi=F(1),F(0)
                robust=(lo,hi) if lo<=hi else None
                if robust:assert possible and possible[0]<=robust[0]<=robust[1]<=possible[1]
                rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,pooled_error_ceiling=str(gamma),pooled_support=str(tau),possible_source_fraction_bounds=list(map(str,possible)) if possible else [None,None],robust_source_fraction_bounds=list(map(str,robust)) if robust else [None,None],possible_vertices=len(vertices),possible_boundary_witnesses=[list(map(str,min(vertices))),list(map(str,max(vertices)))] if vertices else []))
    assert rows[0]["possible_source_fraction_bounds"][0]=="0" and rows[0]["robust_source_fraction_bounds"]==[None,None]
    assert F(rows[0]["possible_source_fraction_bounds"][1])>=F(2,5) and F(rows[0]["possible_source_fraction_bounds"][1])<F(1,2)
    assert F(rows[1]["robust_source_fraction_bounds"][1])>=F(1,4) and F(rows[1]["robust_source_fraction_bounds"][1])<F(2,5)
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_CONTINUOUS_RATE_POLYTOPE",rows=rows,stipulated_error_radius="1/16",stipulated_nonzero_eligibility_radius="1/32",zero_eligible_scope="structural zero; conditional error unused in zero mass",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
