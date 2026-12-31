import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    initial={"label":"A","revision":1,"content":"X"}
    def chain(mid_content):
        mid={"label":"A","revision":2,"content":mid_content,"prior":pin(initial)}
        end={"label":"A","revision":3,"content":"X","prior":pin(mid)}
        return [initial,mid,end]
    good,alt=chain("Y"),chain("Z")
    def linked(xs):return all(b["revision"]==a["revision"]+1 and b["prior"]==pin(a) for a,b in zip(xs,xs[1:]))
    def partial(xs):return {"initial":pin(xs[0]),"last_revision":xs[-1]["revision"],"last_content":pin(xs[-1]["content"])}
    assert linked(good) and linked(alt) and pin(partial(good))==pin(partial(alt))
    assert pin(good)!=pin(alt)
    def complete(xs,expect):return linked(xs) and pin(xs)==expect
    assert complete(good,pin(good)) and not complete(alt,pin(good))
    return dict(evidence_class="ACTUAL_HOST_TOY_PARTIAL_HISTORY_CHECKPOINT",partial_projection_aliases=True,alternate_chain_links_valid=True,independently_expected_full_history_denies=True,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
