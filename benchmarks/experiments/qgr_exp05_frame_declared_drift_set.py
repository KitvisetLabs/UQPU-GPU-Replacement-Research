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
    for scope in ((1,2),(2,3),(1,3),(1,2,3)):
        for n in (1,2,3,4):
            ids=list(itertools.combinations(range(4),n))
            flags=[[observe(orig,ix)!=observe(chain(j),ix) for j in scope] for ix in ids]
            rows.append(dict(declared_drift_set=list(scope),subset_cardinality=n,candidates=len(ids),all_drift_denied=sum(all(x) for x in flags),some_drift_denied=sum(any(x) for x in flags)))
    assert [(r["all_drift_denied"],r["some_drift_denied"]) for r in rows[:4]]==[(2,3),(5,6),(4,4),(1,1)]
    assert [(r["all_drift_denied"],r["some_drift_denied"]) for r in rows[4:8]]==[(1,2),(3,5),(3,4),(1,1)]
    return dict(evidence_class="ACTUAL_HOST_TOY_DECLARED_DRIFT_SET",rows=rows,declared_sets_verified_from_real_source=False,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
