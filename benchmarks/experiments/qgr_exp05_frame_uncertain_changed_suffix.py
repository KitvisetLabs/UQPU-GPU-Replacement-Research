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
    original=chain()
    def subset(xs,ids):return {"indices":list(ids),"pins":[pin(xs[i]) for i in ids]}
    rows=[]
    for drift in (1,2,3):
        alt=chain(drift)
        for n in (1,2,3,4):
            ids=list(itertools.combinations(range(4),n))
            denied=sum(pin(subset(original,i))!=pin(subset(alt,i)) for i in ids)
            rows.append(dict(first_changed_index=drift,subset_cardinality=n,candidates=len(ids),denied=denied,guaranteed=denied==len(ids)))
    assert [(r["denied"],r["candidates"]) for r in rows]==[(3,4),(6,6),(4,4),(1,1),(2,4),(5,6),(4,4),(1,1),(1,4),(3,6),(3,4),(1,1)]
    return dict(evidence_class="ACTUAL_HOST_TOY_UNCERTAIN_CHANGED_SUFFIX",rows=rows,unknown_drift_indices=[1,2,3],worst_case_guarantee_by_cardinality=[False,False,False,True],checkpoint_probabilities=None,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
