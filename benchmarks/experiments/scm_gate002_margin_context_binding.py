import json,itertools,copy
from fractions import Fraction as F
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
def margins(row):
    s=F(row["support_mass"])-F(row["minimum_support"])
    lo,hi=row["joint_covariance_range"];eps=F(row["marginal_tolerance"])
    c=None if lo is None or hi is None else min(F(hi),eps)-max(F(lo),-eps)
    return {"support":str(s),"covariance":None if c is None else str(c)}
def gate(decl,rows,expected_decl,expected):
    if decl.get("source")!="R151":return "source-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if "margin" not in row:return "missing-margin-hold"
        if set(row["margin"])!={"support","covariance"}:return "component-hold"
        if any(type(v) is not str for v in row["margin"].values()):return "type-hold"
        try:
            if any(str(F(v))!=v for v in row["margin"].values()):return "canonical-hold"
        except (ValueError,ZeroDivisionError):return "rational-hold"
        if row["margin"]!=expected[k][0]:return "margin-hold"
        if row.get("margin_pin")!=pin(row["margin"]):return "byte-pin-hold"
        if row.get("key_margin_pin")!=pin({"source":"R151","key":list(k),"margin":row["margin"]}):return "key-byte-hold"
        if row.get("revision_domain_pin")!=pin({"source":"R151","revision":151,"domain":"ordinary-synthetic","key":list(k),"margin":row["margin"]}):return "revision-domain-hold"
        if row.get("scope_pin")!=pin({"source":"R151","scope":"frozen-grid","revision_domain_pin":row["revision_domain_pin"],"payload_pin":expected[k][1]}):return "scope-binding-hold"
        if row.get("context_pin")!=pin({"scope_pin":row["scope_pin"],"group":list(group_key(row["payload"])),"context":"frozen-ordinary-grid"}):return "context-binding-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-key-hold"
    return "accepted"
def packet():
    out=[];hist={};source=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=[{"payload":x,"margin":margins(x),"margin_pin":pin(margins(x)),"key_margin_pin":pin({"source":"R151","key":list(key(x)),"margin":margins(x)}),"revision_domain_pin":pin({"source":"R151","revision":151,"domain":"ordinary-synthetic","key":list(key(x)),"margin":margins(x)})} for x in it]
        for x in base:
            a,b=x["margin"]["support"],x["margin"]["covariance"];assert (F(a)>=0 and b is not None and F(b)>=0)==(x["payload"]["selected_score_exact"]!=[None,None])
            z=("zero" if F(a)==0 else "nonzero")+("/unknown" if b is None else "/zero" if F(b)==0 else "/nonzero");hist[z]=hist.get(z,0)+1
            source.append(dict(key=list(key(x["payload"])),margins=x["margin"]))
        expected={key(x["payload"]):(x["margin"],pin(x["payload"])) for x in base}
        for row in base:
            row["scope_pin"]=pin({"source":"R151","scope":"frozen-grid","revision_domain_pin":row["revision_domain_pin"],"payload_pin":pin(row["payload"])})
            row["context_pin"]=pin({"scope_pin":row["scope_pin"],"group":list(group_key(row["payload"])),"context":"frozen-ordinary-grid"})
        d={"source":"R151","group":list(g),"key_margin_pins":sorted([[list(k),v[0],v[1]] for k,v in expected.items()])};p=pin(d)
        missing=copy.deepcopy(base);del missing[0]["margin"]
        wrong=copy.deepcopy(base);wrong[0]["margin"]={"support":None,"covariance":None}
        numeric=copy.deepcopy(base);numeric[0]["margin"]["support"]=float(F(numeric[0]["margin"]["support"]))
        boolean=copy.deepcopy(base);boolean[0]["margin"]["covariance"]=False
        extra=copy.deepcopy(base);extra[0]["margin"]["unit"]="unknown"
        badpin=copy.deepcopy(base);badpin[0]["margin_pin"]="0"*64
        missingpin=copy.deepcopy(base);del missingpin[0]["margin_pin"]
        swappedpin=copy.deepcopy(base);swappedpin[0]["margin_pin"]=pin({"covariance":base[0]["margin"]["covariance"],"support":"bad"})
        foreignkey=copy.deepcopy(base);foreignkey[0]["key_margin_pin"]=base[1]["key_margin_pin"]
        missingkeypin=copy.deepcopy(base);del missingkeypin[0]["key_margin_pin"]
        wrongsourcepin=copy.deepcopy(base);wrongsourcepin[0]["key_margin_pin"]=pin({"source":"R150","key":list(key(base[0]["payload"])),"margin":base[0]["margin"]})
        wrongrevision=copy.deepcopy(base);wrongrevision[0]["revision_domain_pin"]=pin({"source":"R151","revision":150,"domain":"ordinary-synthetic","key":list(key(base[0]["payload"])),"margin":base[0]["margin"]})
        wrongdomain=copy.deepcopy(base);wrongdomain[0]["revision_domain_pin"]=pin({"source":"R151","revision":151,"domain":"other","key":list(key(base[0]["payload"])),"margin":base[0]["margin"]})
        missingrevision=copy.deepcopy(base);del missingrevision[0]["revision_domain_pin"]
        wrongscope=copy.deepcopy(base);wrongscope[0]["scope_pin"]=pin({"source":"R151","scope":"other","revision_domain_pin":base[0]["revision_domain_pin"],"payload_pin":pin(base[0]["payload"])})
        missingscope=copy.deepcopy(base);del missingscope[0]["scope_pin"]
        foreignscope=copy.deepcopy(base);foreignscope[0]["scope_pin"]=base[1]["scope_pin"]
        wrongcontext=copy.deepcopy(base);wrongcontext[0]["context_pin"]=pin({"scope_pin":base[0]["scope_pin"],"group":list(g),"context":"other"})
        missingcontext=copy.deepcopy(base);del missingcontext[0]["context_pin"]
        foreigncontext=copy.deepcopy(base);foreigncontext[0]["context_pin"]=base[1]["context_pin"]
        equivalent=copy.deepcopy(base);a=F(equivalent[0]["margin"]["support"]);equivalent[0]["margin"]["support"]=f"{a.numerator*2}/{a.denominator*2}"
        invalid=copy.deepcopy(base);invalid[0]["margin"]["support"]="1/0"
        whitespace=copy.deepcopy(base);whitespace[0]["margin"]["support"]=" "+whitespace[0]["margin"]["support"]
        component=copy.deepcopy(base);del component[0]["margin"]["covariance"]
        swapped=copy.deepcopy(base);swapped[0]["margin"]={"support":base[0]["margin"]["covariance"],"covariance":base[0]["margin"]["support"]}
        if swapped==base:swapped[0]["margin"]["support"]=str(F(swapped[0]["margin"]["support"])+1)
        changed=copy.deepcopy(base);changed[0]["payload"]["source_weight"]="9/10"
        altered=copy.deepcopy(base);altered[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        rounded=copy.deepcopy(base);rounded[0]["margin"]["support"]=str(float(F(rounded[0]["margin"]["support"])))
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("unknown_source",dict(d,source="unknown"),base,"source-hold"),("self_redeclared",dict(d,key_margin_pins=[]),wrong,"declaration-hold"),("missing_margin",d,missing,"missing-margin-hold"),("null_margin",d,wrong,"type-hold"),("missing_key",d,base[:-1],"missing-key-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("unknown_key",d,changed,"key-hold"),("altered",d,altered,"payload-hold"),("rounded_text",d,rounded,"canonical-hold"),("missing_component",d,component,"component-hold"),("swapped_component",d,swapped,"margin-hold"),("equivalent_noncanonical",d,equivalent,"canonical-hold"),("invalid_denominator",d,invalid,"rational-hold"),("whitespace",d,whitespace,"canonical-hold"),("wrong_margin_pin",d,badpin,"byte-pin-hold"),("missing_margin_pin",d,missingpin,"byte-pin-hold"),("foreign_margin_pin",d,swappedpin,"byte-pin-hold"),("foreign_key_pin",d,foreignkey,"key-byte-hold"),("missing_key_pin",d,missingkeypin,"key-byte-hold"),("wrong_source_pin",d,wrongsourcepin,"key-byte-hold"),("wrong_revision",d,wrongrevision,"revision-domain-hold"),("wrong_domain",d,wrongdomain,"revision-domain-hold"),("missing_revision_domain",d,missingrevision,"revision-domain-hold"),("wrong_scope",d,wrongscope,"scope-binding-hold"),("missing_scope",d,missingscope,"scope-binding-hold"),("foreign_scope",d,foreignscope,"scope-binding-hold"),("wrong_context",d,wrongcontext,"context-binding-hold"),("missing_context",d,missingcontext,"context-binding-hold"),("foreign_context",d,foreigncontext,"context-binding-hold"),("numeric_coercion",d,numeric,"type-hold"),("boolean_coercion",d,boolean,"type-hold"),("extra_component",d,extra,"component-hold")]
        for n,decl,rs,w in cases:
            r=gate(decl,rs,p,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,margins=[x["margin"] for x in base],candidate_count=len(rs)))
    assert len(out)==1088
    return dict(evidence_class="ACTUAL_HOST_SCM_MARGIN_CONTEXT_BINDING",rows=out,source_margin_counts=hist,source_margins=source,scope="ordinary synthetic exact rational source/key/revision/domain/payload scope bound to independently declared group context",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
