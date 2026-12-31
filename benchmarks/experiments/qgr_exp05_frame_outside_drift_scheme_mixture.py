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
            def masses(w):
                mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
                z=mass(ids)
                return (F(mass(accepted),z),F(mass(missed),z)) if z else None
            for label,w in (("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
                first,second=masses((1,2,3,4)),masses(w)
                for lam in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                    d=m=None
                    if first is not None and (second is not None or lam==0):
                        d=(1-lam)*first[0]+lam*(second or (0,0))[0]
                        m=(1-lam)*first[1]+lam*(second or (0,0))[1]
                    naive=(1-lam)*first[1]/first[0]+lam*second[1]/second[0] if first and second and first[0] and second[0] else None
                    rows.append(dict(declared_drift_set=list(scope),outside_drift=other,subset_cardinality=n,mixed_scheme=label,source_fraction=str(lam),eligible_mass=str(d) if d is not None else None,missed_mass=str(m) if m is not None else None,conditional_miss=str(m/d) if d else None,naive_selected_average=str(naive) if naive is not None else None))
    assert rows[12]["conditional_miss"]=="23/56" and rows[12]["naive_selected_average"]=="223/506"
    assert [r["conditional_miss"] for r in rows[15:20]]==["3/11","3/11","3/11","3/11",None]
    assert all(r["conditional_miss"] in ("0",None) for r in rows[40:])
    return dict(evidence_class="ACTUAL_HOST_TOY_OUTSIDE_DRIFT_SCHEME_MIXTURE",rows=rows,declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
