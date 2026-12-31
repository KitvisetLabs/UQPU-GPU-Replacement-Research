import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    prior={"epoch":1,"content":"toy-A"}; nxt={"epoch":2,"content":"toy-B","prior":pin(prior)}
    declared={"prior":pin(prior),"next":pin(nxt),"scope":"toy"}
    drift={"epoch":2,"content":"toy-C","prior":pin(prior)}
    bad={"prior":pin(prior),"next":pin(drift),"scope":"toy"}
    def admits(a,b,pair,expected):
        return pin(pair)==expected and pair["prior"]==pin(a) and pair["next"]==pin(b) and b["prior"]==pin(a) and b["epoch"]==a["epoch"]+1
    assert admits(prior,nxt,declared,pin(declared))
    assert not admits(prior,drift,bad,pin(declared))
    assert admits(prior,drift,bad,pin(bad))
    assert not admits(prior,nxt,bad,pin(bad))
    return dict(evidence_class="ACTUAL_HOST_TOY_EXPECTATION_PAIR_SCOPE",paired_expected_content_denies_drift=True,caller_pair_replacement_accepts=True,mixed_pair_denied=True,protected_expectation_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
