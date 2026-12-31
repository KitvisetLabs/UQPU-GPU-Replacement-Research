import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    pair={"prior":"toy-old","next":"toy-new"}
    source={"label":"A","revision":1};other={"label":"A","revision":2}
    def decl(s):return {"task":"toy-task","source":pin(s)}
    def capsule(d):return {"pair":pin(pair),"declaration":pin(d)}
    d,wrong=decl(source),decl(other)
    def admits(s,p,q,c,required_source,required_decl,required_capsule):
        return pin(s)==required_source and pin(q)==required_decl and pin(c)==required_capsule and q["source"]==pin(s) and c["declaration"]==pin(q) and c["pair"]==pin(p)
    assert admits(source,pair,d,capsule(d),pin(source),pin(d),pin(capsule(d)))
    assert not admits(other,pair,wrong,capsule(wrong),pin(source),pin(wrong),pin(capsule(wrong)))
    assert not admits(source,pair,wrong,capsule(wrong),pin(source),pin(wrong),pin(capsule(wrong)))
    assert admits(other,pair,wrong,capsule(wrong),pin(other),pin(wrong),pin(capsule(wrong)))
    return dict(evidence_class="ACTUAL_HOST_TOY_DECLARATION_SOURCE_REVISION",same_label_other_revision_denied=True,mixed_source_declaration_denied=True,caller_co_replacement_accepts=True,protected_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
