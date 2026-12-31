import json,itertools,copy
from fractions import Fraction as F
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
def flags(row):
    lo,hi=row["joint_covariance_range"];eps=F(row["marginal_tolerance"])
    s=F(row["support_mass"])<F(row["minimum_support"])
    empty=lo is None or hi is None
    c=not empty and max(F(lo),-eps)>min(F(hi),eps)
    return [s,empty,c]
def gate(decl,rows,expected_decl,expected):
    if decl.get("source")!="R151":return "source-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if row.get("flags")!=expected[k][0]:return "flags-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-hold"
    return "accepted"
def packet():
    out=[];hist={}
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=[{"payload":x,"flags":flags(x)} for x in it]
        for x in base:
            assert (not any(x["flags"]))==(x["payload"]["selected_score_exact"]!=[None,None])
            f="".join("1" if v else "0" for v in x["flags"]);hist[f]=hist.get(f,0)+1
        expected={key(x["payload"]):(x["flags"],pin(x["payload"])) for x in base}
        d={"source":"R151","group":list(g),"key_flag_pins":sorted([[list(k),v[0],v[1]] for k,v in expected.items()])};p=pin(d)
        wrong=copy.deepcopy(base);wrong[0]["flags"][0]=not wrong[0]["flags"][0]
        wrong2=copy.deepcopy(base);wrong2[0]["flags"][2]=not wrong2[0]["flags"][2]
        changed=copy.deepcopy(base);changed[0]["payload"]["source_weight"]="9/10"
        altered=copy.deepcopy(base);altered[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("unknown_source",dict(d,source="unknown"),base,"source-hold"),("self_redeclared",dict(d,key_flag_pins=[]),wrong,"declaration-hold"),("wrong_support",d,wrong,"flags-hold"),("wrong_covariance",d,wrong2,"flags-hold"),("missing",d,base[:-1],"missing-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("unknown_key",d,changed,"key-hold"),("altered",d,altered,"payload-hold")]
        for n,decl,rs,w in cases:
            r=gate(decl,rs,p,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,flags=[x["flags"] for x in base],candidate_count=len(rs)))
    assert len(out)==320
    return dict(evidence_class="ACTUAL_HOST_SCM_NULL_REASON_OVERLAP",rows=out,source_flag_counts=hist,flag_order=["support","empty-polygon","covariance"],scope="ordinary synthetic independent exact simultaneous flags, no empirical zero",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
