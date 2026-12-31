import json,copy,itertools
from scm_gate002_grid_identity_manifest import pin,group_key,key,admit,prior
ORIGIN="R151-inclusion-polygon-grid"
CONFIG={"schema":1,"grid":["1/4","1/2","3/4"],"kind":"ordinary-synthetic"}
def gate(frame,rows,expected_frame,expected):
    if frame.get("origin")!=ORIGIN:return "origin-hold"
    if frame.get("config")!=expected_frame["config"]:return "config-hold"
    if pin(frame)!=pin(expected_frame):return "frame-hold"
    return admit(rows,expected)
def packet():
    rows=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        base=list(it);expected={key(x):pin(x) for x in base}
        f={"origin":ORIGIN,"config":CONFIG,"group":list(g),"payload":pin(base)}
        altered=copy.deepcopy(base);altered[0]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",f,base,"accepted"),("reordered",f,base[::-1],"accepted"),("wrong_origin",dict(f,origin="R150"),base,"origin-hold"),("wrong_config",dict(f,config=dict(CONFIG,schema=2)),base,"config-hold"),("wrong_group",dict(f,group=[]),base,"frame-hold"),("redeclared_payload",dict(f,payload=pin(altered)),altered,"frame-hold"),("missing",f,base[:-1],"missing-key"),("changed_payload",f,altered,"payload-pin")]
        for name,frame,candidate,want in cases:
            got=gate(frame,candidate,f,expected);assert got==want
            rows.append(dict(group=list(g),case=name,result=got,declared_frame_pin=pin(f),candidate_count=len(candidate)))
    assert len(rows)==256
    return dict(evidence_class="ACTUAL_HOST_SCM_GRID_ORIGIN_CONFIG",rows=rows,configuration=CONFIG,scope="synthetic reference frame independently frozen before candidate edits; no actual sensing or entities",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
