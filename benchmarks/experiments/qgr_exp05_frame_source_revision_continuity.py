import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    old={"label":"A","revision":1}
    good={"label":"A","revision":2,"prior":pin(old)}
    skipped={"label":"A","revision":3,"prior":pin(old)}
    alt_old={"label":"A","revision":2}
    alt_new={"label":"A","revision":3,"prior":pin(alt_old)}
    def admits(a,b,required_a,required_b):
        return pin(a)==required_a and pin(b)==required_b and a["label"]==b["label"] and b["revision"]==a["revision"]+1 and b["prior"]==pin(a)
    assert admits(old,good,pin(old),pin(good))
    assert not admits(old,skipped,pin(old),pin(skipped))
    assert admits(alt_old,alt_new,pin(alt_old),pin(alt_new))
    assert not admits(alt_old,alt_new,pin(old),pin(alt_new))
    return dict(evidence_class="ACTUAL_HOST_TOY_SOURCE_REVISION_CONTINUITY",self_rehashed_gap_denied=True,co_replaced_adjacent_source_accepts=True,independent_previous_source_pin_denies=True,protected_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
