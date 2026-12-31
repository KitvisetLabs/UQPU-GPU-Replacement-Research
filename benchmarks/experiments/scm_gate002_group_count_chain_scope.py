import json,itertools,copy
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
from scm_gate002_margin_context_binding import margins
def gate(decl,rows,expected_decl,expected_context,expected):
    if decl.get("source")!="R151":return "source-hold"
    if decl.get("context")!=expected_context:return "context-declaration-hold"
    if decl.get("context_lineage")!=pin({"prior":expected_context,"revision":172}):return "context-lineage-hold"
    if decl.get("context_chain")!=pin({"prior_lineage":decl["context_lineage"],"source":"R151","revision":173}):return "context-chain-hold"
    if decl.get("context_frame")!=pin({"chain":decl["context_chain"],"scope":"ordinary-synthetic","revision":174}):return "context-frame-hold"
    if decl.get("frame_manifest")!=pin({"frame":decl["context_frame"],"payloads":sorted(v[1] for v in expected.values()),"revision":175}):return "frame-manifest-hold"
    if "payload_count" not in decl:return "payload-count-missing"
    if type(decl.get("payload_count")) is not int:return "payload-count-type-hold"
    if decl["payload_count"]!=len(expected):return "payload-count-hold"
    if decl.get("payload_count_pin")!=pin({"manifest":decl["frame_manifest"],"count":len(expected)}):return "payload-count-pin-hold"
    if decl.get("count_scope_pin")!=pin({"context":expected_context,"count_pin":decl["payload_count_pin"],"source":"R151","revision":178}):return "count-scope-hold"
    if decl.get("count_lineage_pin")!=pin({"prior_scope":decl["count_scope_pin"],"group":expected_context["group"],"count_type":"int","revision":179}):return "count-lineage-hold"
    if decl.get("count_expected_pin")!=pin({"lineage":decl["count_lineage_pin"],"count":len(expected),"source":"R151","revision":180}):return "count-expected-hold"
    if decl.get("expected_lineage_pin")!=pin({"prior_expected":decl["count_expected_pin"],"type":"int","group":expected_context["group"],"revision":181}):return "expected-lineage-hold"
    if decl.get("expected_scope_pin")!=pin({"lineage":decl["expected_lineage_pin"],"count":len(expected),"type":"int","source":"R151","domain":expected_context["domain"],"revision":182}):return "expected-scope-hold"
    if decl.get("expected_ancestry_pin")!=pin({"prior_scope":decl["expected_scope_pin"],"previous_revision":182,"revision":183,"group":expected_context["group"]}):return "expected-ancestry-hold"
    if decl.get("ancestry_scope_pin")!=pin({"ancestry":decl["expected_ancestry_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":184}):return "ancestry-scope-hold"
    if decl.get("ancestry_chain_pin")!=pin({"prior_scope":decl["ancestry_scope_pin"],"prior_revision":184,"next_revision":185,"source":"R151","group":expected_context["group"]}):return "ancestry-chain-hold"
    if decl.get("chain_scope_pin")!=pin({"chain":decl["ancestry_chain_pin"],"count":len(expected),"type":"int","domain":expected_context["domain"],"revision":186}):return "chain-scope-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if row.get("context_pin")!=pin(expected_context):return "row-context-hold"
        if row.get("margin")!=expected[k][0]:return "margin-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-key-hold"
    return "accepted"
def packet():
    out=[];source=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        source_rows=list(it);ctx={"group":list(g),"domain":"ordinary-synthetic","source":"R151","revision":151}
        base=[{"payload":x,"margin":margins(x),"context_pin":pin(ctx)} for x in source_rows]
        expected={key(x["payload"]):(x["margin"],pin(x["payload"])) for x in base}
        d={"source":"R151","context":ctx,"context_lineage":pin({"prior":ctx,"revision":172}),"context_chain":pin({"prior_lineage":pin({"prior":ctx,"revision":172}),"source":"R151","revision":173}),"payloads":sorted([v[1] for v in expected.values()])};d["context_frame"]=pin({"chain":d["context_chain"],"scope":"ordinary-synthetic","revision":174});d["frame_manifest"]=pin({"frame":d["context_frame"],"payloads":d["payloads"],"revision":175});d["payload_count"]=len(expected);d["payload_count_pin"]=pin({"manifest":d["frame_manifest"],"count":len(expected)});d["count_scope_pin"]=pin({"context":ctx,"count_pin":d["payload_count_pin"],"source":"R151","revision":178});d["count_lineage_pin"]=pin({"prior_scope":d["count_scope_pin"],"group":ctx["group"],"count_type":"int","revision":179});d["count_expected_pin"]=pin({"lineage":d["count_lineage_pin"],"count":len(expected),"source":"R151","revision":180});d["expected_lineage_pin"]=pin({"prior_expected":d["count_expected_pin"],"type":"int","group":ctx["group"],"revision":181});d["expected_scope_pin"]=pin({"lineage":d["expected_lineage_pin"],"count":len(expected),"type":"int","source":"R151","domain":ctx["domain"],"revision":182});d["expected_ancestry_pin"]=pin({"prior_scope":d["expected_scope_pin"],"previous_revision":182,"revision":183,"group":ctx["group"]});d["ancestry_scope_pin"]=pin({"ancestry":d["expected_ancestry_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":184});d["ancestry_chain_pin"]=pin({"prior_scope":d["ancestry_scope_pin"],"prior_revision":184,"next_revision":185,"source":"R151","group":ctx["group"]});d["chain_scope_pin"]=pin({"chain":d["ancestry_chain_pin"],"count":len(expected),"type":"int","domain":ctx["domain"],"revision":186});p=pin(d)
        wrong=copy.deepcopy(base);wrong[0]["context_pin"]="wrong"
        missing=copy.deepcopy(base);del missing[0]["context_pin"]
        altered=copy.deepcopy(base);altered[0]["margin"]["support"]="invalid"
        changed=copy.deepcopy(base);changed[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("wrong_source",dict(d,source="unknown"),base,"source-hold"),("wrong_context",dict(d,context=dict(ctx,domain="other")),base,"context-declaration-hold"),("wrong_lineage",dict(d,context_lineage="wrong"),base,"context-lineage-hold"),("missing_lineage",{k:v for k,v in d.items() if k!="context_lineage"},base,"context-lineage-hold"),("wrong_chain",dict(d,context_chain="wrong"),base,"context-chain-hold"),("missing_chain",{k:v for k,v in d.items() if k!="context_chain"},base,"context-chain-hold"),("wrong_frame",dict(d,context_frame="wrong"),base,"context-frame-hold"),("missing_frame",{k:v for k,v in d.items() if k!="context_frame"},base,"context-frame-hold"),("wrong_frame_manifest",dict(d,frame_manifest="wrong"),base,"frame-manifest-hold"),("missing_frame_manifest",{k:v for k,v in d.items() if k!="frame_manifest"},base,"frame-manifest-hold"),("wrong_count",dict(d,payload_count=2),base,"payload-count-hold"),("bool_count",dict(d,payload_count=True),base,"payload-count-type-hold"),("float_count",dict(d,payload_count=3.0),base,"payload-count-type-hold"),("string_count",dict(d,payload_count="3"),base,"payload-count-type-hold"),("missing_count",{k:v for k,v in d.items() if k!="payload_count"},base,"payload-count-missing"),("wrong_count_pin",dict(d,payload_count_pin="wrong"),base,"payload-count-pin-hold"),("missing_count_pin",{k:v for k,v in d.items() if k!="payload_count_pin"},base,"payload-count-pin-hold"),("wrong_count_scope",dict(d,count_scope_pin="wrong"),base,"count-scope-hold"),("missing_count_scope",{k:v for k,v in d.items() if k!="count_scope_pin"},base,"count-scope-hold"),("zero_count",dict(d,payload_count=0),base,"payload-count-hold"),("wrong_count_lineage",dict(d,count_lineage_pin="wrong"),base,"count-lineage-hold"),("missing_count_lineage",{k:v for k,v in d.items() if k!="count_lineage_pin"},base,"count-lineage-hold"),("wrong_count_expected",dict(d,count_expected_pin="wrong"),base,"count-expected-hold"),("missing_count_expected",{k:v for k,v in d.items() if k!="count_expected_pin"},base,"count-expected-hold"),("wrong_expected_lineage",dict(d,expected_lineage_pin="wrong"),base,"expected-lineage-hold"),("missing_expected_lineage",{k:v for k,v in d.items() if k!="expected_lineage_pin"},base,"expected-lineage-hold"),("wrong_expected_scope",dict(d,expected_scope_pin="wrong"),base,"expected-scope-hold"),("missing_expected_scope",{k:v for k,v in d.items() if k!="expected_scope_pin"},base,"expected-scope-hold"),("wrong_expected_ancestry",dict(d,expected_ancestry_pin="wrong"),base,"expected-ancestry-hold"),("missing_expected_ancestry",{k:v for k,v in d.items() if k!="expected_ancestry_pin"},base,"expected-ancestry-hold"),("wrong_ancestry_scope",dict(d,ancestry_scope_pin="wrong"),base,"ancestry-scope-hold"),("missing_ancestry_scope",{k:v for k,v in d.items() if k!="ancestry_scope_pin"},base,"ancestry-scope-hold"),("wrong_ancestry_chain",dict(d,ancestry_chain_pin="wrong"),base,"ancestry-chain-hold"),("missing_ancestry_chain",{k:v for k,v in d.items() if k!="ancestry_chain_pin"},base,"ancestry-chain-hold"),("wrong_chain_scope",dict(d,chain_scope_pin="wrong"),base,"chain-scope-hold"),("missing_chain_scope",{k:v for k,v in d.items() if k!="chain_scope_pin"},base,"chain-scope-hold"),("self_redeclared",dict(d,payloads=[]),base,"declaration-hold"),("wrong_row_context",d,wrong,"row-context-hold"),("missing_row_context",d,missing,"row-context-hold"),("missing_key",d,base[:-1],"missing-key-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("altered_margin",d,altered,"margin-hold"),("altered_payload",d,changed,"payload-hold")]
        for x in base:source.append(dict(key=list(key(x["payload"])),margin=x["margin"],context_pin=x["context_pin"]))
        focus={"valid","reordered","wrong_count","zero_count","bool_count","float_count","string_count","missing_count","wrong_count_pin","missing_count_pin","wrong_count_scope","missing_count_scope","wrong_count_lineage","missing_count_lineage","wrong_count_expected","missing_count_expected","wrong_expected_lineage","missing_expected_lineage","wrong_expected_scope","missing_expected_scope","wrong_expected_ancestry","missing_expected_ancestry","wrong_ancestry_scope","missing_ancestry_scope","wrong_ancestry_chain","missing_ancestry_chain","wrong_chain_scope","missing_chain_scope","self_redeclared","altered_margin","altered_payload"}
        for n,decl,rs,w in cases:
            if n not in focus:continue
            r=gate(decl,rs,p,ctx,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,context_pin=pin(ctx),candidate_count=len(rs)))
    assert len(out)==992
    return dict(evidence_class="ACTUAL_HOST_SCM_GROUP_COUNT_CHAIN_SCOPE",rows=out,source_margins=source,scope="ordinary synthetic typed group payload count, missing/type/value and independent count-pin and declared group-context scope and typed lineage and expected count and typed expected lineage, scope, ancestry and ancestry-scope and next chain distinct",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
