import hashlib,json
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def packet():
    pair={"prior":"toy-old","next":"toy-new"}
    def declaration(task,source):return {"task":task,"source":source}
    d=declaration("toy-task","A")
    wrong=declaration("toy-task","B")
    def capsule(q):return {"pair":pin(pair),"declaration":pin(q)}
    def admits(p,decl,cap,required_decl,required_cap):
        return pin(decl)==required_decl and pin(cap)==required_cap and cap["pair"]==pin(p) and cap["declaration"]==pin(decl)
    assert admits(pair,d,capsule(d),pin(d),pin(capsule(d)))
    assert not admits(pair,wrong,capsule(wrong),pin(d),pin(capsule(wrong)))
    assert not admits(pair,d,capsule(wrong),pin(d),pin(capsule(wrong)))
    assert admits(pair,wrong,capsule(wrong),pin(wrong),pin(capsule(wrong)))
    return dict(evidence_class="ACTUAL_HOST_TOY_TASK_DECLARATION_PIN",same_label_other_source_denied=True,mixed_declaration_capsule_denied=True,caller_replaces_both_expected_pins_accepts=True,protected_source=None,actual_authority=False,qpu_runs=0,native_devices=0,model_inference=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
