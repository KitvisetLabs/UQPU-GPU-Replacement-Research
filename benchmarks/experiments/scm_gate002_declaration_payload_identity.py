import json,copy,itertools
from scm_gate002_grid_identity_manifest import pin,group_key,key,admit,prior
ORIGIN="R151-inclusion-polygon-grid"
def gate(decl,rows,expected_pin,expected):
    if decl.get("origin")!=ORIGIN:return "origin-hold"
    if pin(decl)!=expected_pin:return "declaration-hold"
    return admit(rows,expected)
def packet():
    rows=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=list(it);expected={key(x):pin(x) for x in base}
        d={"origin":ORIGIN,"group":list(g),"payload_pins":sorted(expected.values())}
        e=pin(d);null_row=next((x for x in base if x["selected_score_exact"]==[None,None]),None)
        selected=next((x for x in base if x["selected_score_exact"]!=[None,None]),None)
        changed=copy.deepcopy(base);changed[0]["selected_score_exact"]=["invalid","invalid"]
        controls=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("wrong_origin",dict(d,origin="R150"),base,"origin-hold"),("self_pinned",dict(d,payload_pins=sorted(pin(x) for x in changed)),changed,"declaration-hold"),("missing",d,base[:-1],"missing-key"),("changed",d,changed,"payload-pin")]
        if selected is not None:
            q=copy.deepcopy(base);q[base.index(selected)]["selected_score_exact"]=[None,None];controls.append(("injected_null",d,q,"payload-pin"))
        if null_row is not None:
            q=copy.deepcopy(base);q[base.index(null_row)]["selected_score_exact"]=["0","0"];controls.append(("fabricated_zero",d,q,"payload-pin"))
        for name,dec,cand,want in controls:
            got=gate(dec,cand,e,expected);assert got==want
            rows.append(dict(group=list(g),case=name,result=got,declared_pin=e,declared_null_count=sum(x["selected_score_exact"]==[None,None] for x in base),candidate_count=len(cand)))
    return dict(evidence_class="ACTUAL_HOST_SCM_DECLARATION_PAYLOAD_IDENTITY",rows=rows,scope="synthetic frozen source declaration; genuine null differs from missing or fabricated zero",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
