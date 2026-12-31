import json,itertools,copy
from fractions import Fraction as F
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
def reason(row):
    if F(row["support_mass"])<F(row["minimum_support"]):return "support-hold"
    lo,hi=row["joint_covariance_range"]
    if lo is None or hi is None:return "empty-polygon"
    eps=F(row["marginal_tolerance"])
    if max(F(lo),-eps)>min(F(hi),eps):return "covariance-hold"
    return "feasible"
def gate(decl,rows,expected_decl,expected):
    if decl.get("source")!="R151":return "source-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if row.get("reason")!=expected[k][0]:return "reason-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-hold"
    return "accepted"
def packet():
    out=[];hist={}
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=[{"payload":x,"reason":reason(x)} for x in it]
        for x in base:
            assert (x["reason"]=="feasible")== (x["payload"]["selected_score_exact"]!=[None,None])
            hist[x["reason"]]=hist.get(x["reason"],0)+1
        expected={key(x["payload"]):(x["reason"],pin(x["payload"])) for x in base}
        d={"source":"R151","group":list(g),"key_reason_pins":sorted([[list(k),v[0],v[1]] for k,v in expected.items()])};p=pin(d)
        wrong=copy.deepcopy(base);wrong[0]["reason"]="unknown"
        changed=copy.deepcopy(base);changed[0]["payload"]["source_weight"]="9/10"
        altered=copy.deepcopy(base);altered[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("unknown_source",dict(d,source="unknown"),base,"source-hold"),("self_redeclared",dict(d,key_reason_pins=[]),wrong,"declaration-hold"),("wrong_reason",d,wrong,"reason-hold"),("missing",d,base[:-1],"missing-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("unknown_key",d,changed,"key-hold"),("altered",d,altered,"payload-hold")]
        for n,decl,rs,w in cases:
            r=gate(decl,rs,p,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,reason_counts={i:sum(x["reason"]==i for x in base) for i in sorted({x["reason"] for x in base})},candidate_count=len(rs)))
    assert len(out)==288
    return dict(evidence_class="ACTUAL_HOST_SCM_NULL_REASON_SCOPE",rows=out,source_reason_counts=hist,scope="ordinary synthetic independent rational reason calculation and pinned key/source/reason, no empirical zero",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
