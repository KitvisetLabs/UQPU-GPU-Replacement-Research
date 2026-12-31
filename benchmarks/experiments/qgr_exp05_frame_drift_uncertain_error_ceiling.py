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
    def band(e):return (max(F(0),e-F(1,16)),min(F(1),e+F(1,16))) if e is not None else (None,None)
    for scope,other in (((1,2),3),((2,3),1),((1,3),2)):
        ids=list(itertools.combinations(range(4),2))
        accepted=[ix for ix in ids if all(observe(orig,ix)!=observe(chain(j),ix) for j in scope)]
        missed=[ix for ix in accepted if observe(orig,ix)==observe(chain(other),ix)]
        def masses(w):
            mass=lambda xs:sum(math.prod(w[i] for i in ix) for ix in xs)
            return F(mass(accepted),mass(ids)),F(mass(missed),mass(ids))
        da,ma=masses((1,2,3,4));ea=band(ma/da if da else None)
        for label,w in (("early",(4,3,2,1)),("zero eligible",(1,1,0,0))):
            db,mb=masses(w);eb=band(mb/db if db else None)
            for gamma,ba,bb,presence in ((F(1,3),None,None,F(0)),(F(1,3),None,None,F(1,10)),(F(1,2),None,None,F(1,10)),(F(1,2),F(1,2),F(5,8),F(1,10))):
                for name,i in (("possible",0),("robust",1)):
                    tau=F(4,5);lo,hi=presence,1-presence
                    if db<da:hi=min(hi,(da-tau)/(da-db))
                    elif db>da:lo=max(lo,(tau-da)/(db-da))
                    elif da<tau:lo,hi=F(1),F(0)
                    if ba is not None and (ea[i] is None or ea[i]>ba):lo=max(lo,F(1))
                    if bb is not None and (eb[i] is None or eb[i]>bb):hi=min(hi,F(0))
                    q0=da*((ea[i] or F(0))-gamma);q1=db*((eb[i] or F(0))-gamma);slope=q1-q0
                    if slope>0:hi=min(hi,-q0/slope)
                    elif slope<0:lo=max(lo,-q0/slope)
                    elif q0>0:lo,hi=F(1),F(0)
                    d=lambda l:(1-l)*da+l*db
                    valid=lo<=hi and max(d(lo),d(hi))>0
                    rows.append(dict(declared_drift_set=list(scope),outside_drift=other,mixed_scheme=label,pooled_error_ceiling=str(gamma),scheme_error_ceilings=[str(ba) if ba is not None else None,str(bb) if bb is not None else None],minimum_source_fraction_each=str(presence),scheme_error_intervals=[[str(z) if z is not None else None for z in e] for e in (ea,eb)],quantifier=name,source_fraction_bounds=list(map(str,(lo,hi))) if valid else [None,None]))
    assert rows[0]["source_fraction_bounds"]==["0","39/86"] and rows[1]["source_fraction_bounds"]==[None,None]
    assert rows[2]["source_fraction_bounds"]==["1/10","39/86"] and rows[3]["source_fraction_bounds"]==[None,None]
    assert rows[4]["source_fraction_bounds"]==rows[5]["source_fraction_bounds"]==["1/10","1/2"]
    assert rows[6]["source_fraction_bounds"]==["1/10","1/2"] and rows[7]["source_fraction_bounds"]==[None,None]
    return dict(evidence_class="ACTUAL_HOST_TOY_DRIFT_UNCERTAIN_ERROR_CEILING",rows=rows,stipulated_error_radius="1/16",declared_sets_verified_from_real_source=False,checkpoint_probabilities_measured=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
