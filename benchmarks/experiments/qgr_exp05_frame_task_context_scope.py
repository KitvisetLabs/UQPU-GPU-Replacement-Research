import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    prior={"epoch":1,"content":"toy-A"}; nxt={"epoch":2,"content":"toy-B","prior":pin(prior)}
    pair={"prior":pin(prior),"next":pin(nxt)}
    def capsule(task):return {"pair":pin(pair),"task":task}
    expected=capsule("toy-task-A"); wrong=capsule("toy-task-B")
    def admits(a,b,p,cap,expected_cap,required_task):
        return p["prior"]==pin(a) and p["next"]==pin(b) and b["prior"]==pin(a) and b["epoch"]==a["epoch"]+1 and pin(cap)==expected_cap and cap["pair"]==pin(p) and cap["task"]==required_task
    assert admits(prior,nxt,pair,expected,pin(expected),"toy-task-A")
    assert not admits(prior,nxt,pair,wrong,pin(expected),"toy-task-A")
    assert not admits(prior,nxt,pair,wrong,pin(wrong),"toy-task-A")
    assert admits(prior,nxt,pair,wrong,pin(wrong),"toy-task-B")
    return dict(evidence_class="ACTUAL_HOST_TOY_TASK_CONTEXT_SCOPE",same_pair_cross_context_rejected=True,caller_capsule_rehash_wrong_context_rejected=True,caller_replaces_capsule_and_context_accepts=True,protected_context_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
