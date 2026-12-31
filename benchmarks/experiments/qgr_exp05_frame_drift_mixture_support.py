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
        ids=list(itertools.combinations(range(4),2))
        accepted=[ix for ix in ids if all(observe(orig,ix)!=observe(chain(j),ix) for j in scope)]
        missed=[ix for ix in accepted if observe(orig,ix)==observe(chain(other),ix)]
        def masses(w):
            mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
            return F(mass(accepted),mass(ids)),F(mass(missed),mass(ids))
        da,ma=masses((1,2,3,4))
        for label,w in (("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
            db,mb=masses(w)
            for tau in (F(0),F(1,2),F(3,4),F(4,5),F(9,10),F(1)):
                lo,hi=F(0),F(1)
                if db<da:hi=min(hi,(da-tau)/(da-db))
                elif db>da:lo=max(lo,(tau-da)/(db-da))
                elif da<tau:lo,hi=F(1),F(0)
                d=lambda l:(1-l)*da+l*db
                m=lambda l:(1-l)*ma+l*mb
                valid=lo<=hi and max(d(lo),d(hi))>0
                if valid:
                    vals=[m(l)/d(l) for l in (lo,hi) if d(l)>0]
                rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,minimum_support=str(tau),source_fraction_bounds=list(map(str,(lo,hi))) if valid else [None,None],endpoint_included=[d(lo)>0,d(hi)>0] if valid else [False,False],conditional_miss_bounds=list(map(str,(min(vals),max(vals)))) if valid else [None,None]))
    assert rows[3]["source_fraction_bounds"]==["0","1/2"] and rows[3]["conditional_miss_bounds"]==["3/11","23/56"]
    assert rows[4]["source_fraction_bounds"]==["0","3/20"]
    assert rows[6]["endpoint_included"]==[True,False] and rows[7]["source_fraction_bounds"]==["0","31/66"]
    assert all(r["conditional_miss_bounds"] in (["0","0"],[None,None]) for r in rows[12:])
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_MIXTURE_SUPPORT",rows=rows,declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
