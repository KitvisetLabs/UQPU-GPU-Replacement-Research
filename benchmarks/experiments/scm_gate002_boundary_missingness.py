import json,itertools,copy
from fractions import Fraction as F
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
def compare(row):
    s=F(row["support_mass"])-F(row["minimum_support"])
    lo,hi=row["joint_covariance_range"];eps=F(row["marginal_tolerance"])
    c=None if lo is None or hi is None else min(F(hi),eps)-max(F(lo),-eps)
    sign=lambda x: None if x is None else ("negative" if x<0 else "zero" if x==0 else "positive")
    return [sign(s),sign(c)]
def gate(decl,rows,expected_decl,expected):
    if decl.get("source")!="R151":return "source-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if "boundary" not in row:return "missing-label-hold"
        if row["boundary"]!=expected[k][0]:return "boundary-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-key-hold"
    return "accepted"
def packet():
    out=[];hist={}
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=[{"payload":x,"boundary":compare(x)} for x in it]
        for x in base:
            a,b=x["boundary"];assert (a!="negative" and b in ("zero","positive"))==(x["payload"]["selected_score_exact"]!=[None,None])
            f=str(a)+"/"+str(b);hist[f]=hist.get(f,0)+1
        expected={key(x["payload"]):(x["boundary"],pin(x["payload"])) for x in base}
        d={"source":"R151","group":list(g),"key_boundary_pins":sorted([[list(k),v[0],v[1]] for k,v in expected.items()])};p=pin(d)
        missing=copy.deepcopy(base);del missing[0]["boundary"]
        wrong=copy.deepcopy(base);wrong[0]["boundary"]=[None,None]
        changed=copy.deepcopy(base);changed[0]["payload"]["source_weight"]="9/10"
        altered=copy.deepcopy(base);altered[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("unknown_source",dict(d,source="unknown"),base,"source-hold"),("self_redeclared",dict(d,key_boundary_pins=[]),wrong,"declaration-hold"),("missing_label",d,missing,"missing-label-hold"),("null_label",d,wrong,"boundary-hold"),("missing_key",d,base[:-1],"missing-key-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("unknown_key",d,changed,"key-hold"),("altered",d,altered,"payload-hold")]
        for n,decl,rs,w in cases:
            r=gate(decl,rs,p,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,boundary=[x["boundary"] for x in base],candidate_count=len(rs)))
    assert len(out)==320
    return dict(evidence_class="ACTUAL_HOST_SCM_BOUNDARY_MISSINGNESS",rows=out,source_boundary_counts=hist,boundary_order=["support_slack","covariance_intersection_width"],scope="ordinary synthetic exact sign/equality and explicit missingness controls",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
