import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    initial={"label":"A","revision":1,"content":"X"}
    def chain(mid_content):
        mid={"label":"A","revision":2,"content":mid_content,"prior":pin(initial)}
        end={"label":"A","revision":3,"content":"X","prior":pin(mid)}
        return [initial,mid,end]
    good,alt=chain("Y"),chain("Z")
    def linked(xs):
        return all(b["revision"]==a["revision"]+1 and b["prior"]==pin(a) for a,b in zip(xs,xs[1:]))
    def accepts(xs,expected):
        return linked(xs) and pin(xs)==expected
    assert linked(good) and linked(alt)
    assert good[-1]["content"]==alt[-1]["content"]
    assert accepts(good,pin(good)) and accepts(alt,pin(alt))
    assert not accepts(alt,pin(good))
    return dict(evidence_class="ACTUAL_HOST_TOY_SOURCE_HISTORY_EXPECTATION",current_content_equal=True,alternate_adjacent_chain_individually_valid=True,caller_history_rehash_accepts=True,independent_history_digest_denies=True,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
