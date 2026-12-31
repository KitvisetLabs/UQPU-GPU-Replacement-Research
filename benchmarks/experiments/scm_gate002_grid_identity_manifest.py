import json,itertools,hashlib,copy
from scm_gate002_inclusion_polygon_grid import packet as prior
def pin(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def group_key(x):return (tuple(x["stipulated_inclusion"]),tuple(x["compulsory_covariance"]),x["minimum_support"],x["marginal_tolerance"])
def key(x):return group_key(x)+(x["source_weight"],)
def admit(candidate,expected):
    seen={}
    for row in candidate:
        k=key(row);h=pin(row)
        if k in seen:return "duplicate-identical" if seen[k]==h else "duplicate-conflict"
        if k not in expected:return "unexpected-key"
        if h!=expected[k]:return "payload-pin"
        seen[k]=h
    if seen.keys()!=expected.keys():return "missing-key"
    return "accepted"
def packet():
    rows=[]
    for g,source in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=list(source);expected={key(x):pin(x) for x in base}
        assert len(expected)==3
        # The declaration is frozen before the candidate is manipulated.
        wrong=copy.deepcopy(base[0]);wrong["source_weight"]="9/10"
        payload=copy.deepcopy(base[0]);payload["selected_score_exact"]=["invalid","invalid"]
        conflict=copy.deepcopy(base[0]);conflict["selected_score_exact"]=["invalid","invalid"]
        cases=[("complete",base,"accepted"),("reordered",base[::-1],"accepted"),("missing",base[:-1],"missing-key"),("duplicate",base+[base[0]],"duplicate-identical"),("conflict",base+[conflict],"duplicate-conflict"),("unexpected",base[:-1]+[wrong],"unexpected-key"),("changed_payload",[payload]+base[1:],"payload-pin")]
        for label,candidate,expect in cases:
            result=admit(candidate,expected);assert result==expect
            rows.append(dict(stipulated_group=[list(g[0]),list(g[1]),g[2],g[3]],case=label,admission=result,declared_count=len(expected),candidate_count=len(candidate),scientific_result_usable=result=="accepted"))
    assert len(rows)==224
    return dict(evidence_class="ACTUAL_HOST_SCM_GRID_IDENTITY_MANIFEST",rows=rows,scope="frozen prior oracle manifest, unordered identity keys, hold malformed/missing data rather than infer null",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
