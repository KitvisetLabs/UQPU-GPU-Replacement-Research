import hashlib,json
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
    required=subset(correct,(2,3)); weak=subset(correct,(0,1))
    def admits(xs,indices,expect):
        return pin(subset(xs,indices))==expect
    assert admits(correct,(2,3),pin(required))
    assert not admits(alt,(2,3),pin(required))
    assert admits(alt,(0,1),pin(weak))
    assert not admits(alt,(0,1),pin(required))
    return dict(evidence_class="ACTUAL_HOST_TOY_CHECKPOINT_SUBSET_EXPECTATION",caller_weak_subset_replacement_accepts=True,independent_subset_denies_replacement=True,independent_expected_covered_checkpoint_denies_drift=True,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
