import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    initial={"label":"A","revision":1,"content":"X"}
    first={"label":"A","revision":2,"content":"Y","prior":pin(initial)}
    def chain(c):
        mid={"label":"A","revision":3,"content":c,"prior":pin(first)}
        end={"label":"A","revision":4,"content":"X","prior":pin(mid)}
        return [initial,first,mid,end]
    good,alt=chain("Z"),chain("W")
    def linked(xs):return all(b["revision"]==a["revision"]+1 and b["prior"]==pin(a) for a,b in zip(xs,xs[1:]))
    def projected(xs,i):return {"checkpoint":pin(xs[i]),"last_revision":xs[-1]["revision"],"last_content":pin(xs[-1]["content"])}
    assert linked(good) and linked(alt)
    assert pin(projected(good,1))==pin(projected(alt,1))
    assert pin(projected(good,2))!=pin(projected(alt,2))
    assert pin(good)!=pin(alt)
    return dict(evidence_class="ACTUAL_HOST_TOY_INTERIOR_CHECKPOINT_SCOPE",before_drift_checkpoint_aliases=True,changed_position_checkpoint_denies=True,full_history_differs=True,protected_history_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
