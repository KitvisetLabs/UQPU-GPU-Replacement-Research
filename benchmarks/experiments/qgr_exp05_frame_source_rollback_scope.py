import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    initial={"label":"A","revision":1,"content":"X"}
    mid={"label":"A","revision":2,"content":"Y","prior":pin(initial)}
    restored={"label":"A","revision":3,"content":"X","prior":pin(mid)}
    invented={"label":"A","revision":3,"content":"X","prior":pin(initial)}
    assert pin(initial["content"])==pin(restored["content"])
    def linked(a,b,expected_prior):
        return pin(a)==expected_prior and a["label"]==b["label"] and b["revision"]==a["revision"]+1 and b["prior"]==pin(a)
    assert linked(mid,restored,pin(mid))
    assert not linked(initial,invented,pin(initial))
    assert not linked(initial,restored,pin(mid))
    return dict(evidence_class="ACTUAL_HOST_TOY_SOURCE_ROLLBACK_SCOPE",restored_content_equal=True,restored_full_revision_not_equal=pin(initial)!=pin(restored),skipped_rollback_denied=True,independent_previous_link_distinguishes=True,protected_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
