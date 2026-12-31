import hashlib,itertools,json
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
            rows.append(dict(declared_drift_set=list(scope),outside_drift=other,subset_cardinality=n,candidates=len(ids),declared_scope_guarantee=len(accepted),outside_drift_missed=len(missed),outside_conditional_miss_fraction=[len(missed),len(accepted)] if accepted else None))
    assert [(r["declared_scope_guarantee"],r["outside_drift_missed"]) for r in rows[:4]]==[(2,1),(5,2),(4,1),(1,0)]
    assert all(r["outside_drift_missed"]==0 for r in rows[4:])
    return dict(evidence_class="ACTUAL_HOST_TOY_OUTSIDE_DRIFT_SCOPE",rows=rows,declared_sets_verified_from_real_source=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
