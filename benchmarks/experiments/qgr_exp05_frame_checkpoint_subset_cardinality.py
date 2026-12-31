import hashlib,itertools,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    start={"revision":1,"content":"X"}
    first={"revision":2,"content":"Y","prior":pin(start)}
    def chain(c):
        mid={"revision":3,"content":c,"prior":pin(first)}
        end={"revision":4,"content":"X","prior":pin(mid)}
        return [start,first,mid,end]
    correct,alt=chain("Z"),chain("W")
    def subset(xs,indices):return {"indices":list(indices),"pins":[pin(xs[i]) for i in indices]}
    rows=[]
    for n in range(5):
        ids=list(itertools.combinations(range(4),n))
        denied=[pin(subset(correct,i))!=pin(subset(alt,i)) for i in ids]
        rows.append(dict(subset_cardinality=n,candidates=len(ids),denied=sum(denied),guaranteed=all(denied) if n else None))
    assert [(r["candidates"],r["denied"],r["guaranteed"]) for r in rows]==[(1,0,None),(4,2,False),(6,5,False),(4,4,True),(1,1,True)]
    return dict(evidence_class="ACTUAL_HOST_TOY_CHECKPOINT_SUBSET_CARDINALITY",rows=rows,checkpoint_probabilities=None,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
