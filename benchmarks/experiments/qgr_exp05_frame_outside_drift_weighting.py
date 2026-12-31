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
    for scope,other in (((1,2),3),((2,3),1),((1,3),2)):
        for n in (1,2,3,4):
            ids=list(itertools.combinations(range(4),n))
            accepted=[ix for ix in ids if all(observe(orig,ix)!=observe(chain(j),ix) for j in scope)]
            missed=[ix for ix in accepted if observe(orig,ix)==observe(chain(other),ix)]
            for label,w in (("uniform",(1,1,1,1)),("recent",(1,2,3,4)),("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
                mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
                den,num=mass(accepted),mass(missed)
                rows.append(dict(declared_drift_set=list(scope),outside_drift=other,subset_cardinality=n,stipulated_weights=list(w),case=label,eligible_mass=den,missed_mass=num,conditional_miss=str(F(num,den)) if den else None))
    assert [r["conditional_miss"] for r in rows[4:8]]==["2/5","3/11","14/23",None]
    assert all(r["conditional_miss"] in ("0",None) for r in rows[16:])
    return dict(evidence_class="ACTUAL_HOST_TOY_OUTSIDE_DRIFT_WEIGHTING",rows=rows,declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
