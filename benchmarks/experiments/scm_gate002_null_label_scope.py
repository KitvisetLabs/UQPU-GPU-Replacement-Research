import json,itertools,copy
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
def label(row):
    return "stipulated-infeasible" if row["selected_score_exact"]==[None,None] else "stipulated-feasible"
def gate(decl,rows,expected_decl,expected):
    if decl.get("source")!="R151":return "source-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if row.get("label")!=expected[k][0]:return "label-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-hold"
    return "accepted"
def packet():
    out=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=[{"payload":x,"label":label(x)} for x in it]
        expected={key(x["payload"]):(x["label"],pin(x["payload"])) for x in base}
        d={"source":"R151","group":list(g),"labels":sorted([list(v) for v in expected.values()])};p=pin(d)
        wrong=copy.deepcopy(base);wrong[0]["label"]="unknown"
        self_decl=dict(d,labels=sorted([[x["label"],pin(x["payload"])] for x in wrong]))
        altered=copy.deepcopy(base);altered[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("unknown_source",dict(d,source="unknown"),base,"source-hold"),("self_relabel",self_decl,wrong,"declaration-hold"),("wrong_label",d,wrong,"label-hold"),("missing",d,base[:-1],"missing-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("altered",d,altered,"payload-hold")]
        for n,decl,rs,w in cases:
            r=gate(decl,rs,p,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,null_count=sum(x["label"]=="stipulated-infeasible" for x in base),candidate_count=len(rs)))
    assert len(out)==256
    return dict(evidence_class="ACTUAL_HOST_SCM_NULL_LABEL_SCOPE",rows=out,scope="synthetic source labels pinned separately from payload; stipulated infeasible is not missing or empirical zero",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
