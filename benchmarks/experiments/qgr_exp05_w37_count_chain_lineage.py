import json,time
from fractions import Fraction as F
from qgr_exp05_w36_count_chain_scope import FRAME as PRIOR,pin,encode
TASKS=[["a","sub","79/99,1/11","math",2],["b","neg","103/109","math",1],["c","lower","REVISION","text",1],["d","count","[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]","json",2],["e","week_day","4/7","unit",2]]
EXPECTED=["70/99","-103/109","revision","16","4"]
PREVIOUS="35f6afb24e832e623b0f688d437e3e7e62506b8e7904c9d1d1c427176ac0e241"
COST={"sub":["math",2],"neg":["math",1],"lower":["text",1],"count":["json",2],"week_day":["unit",2]}
CAPS={"math":4,"text":1,"json":2,"unit":2}
RESIDUAL={"math":1,"text":0,"json":0,"unit":0}
FRAME={"protocol":"W37","revision":37,"prior":PREVIOUS,"source":"toy-fixture-v37","count":5,"task_pin":pin(TASKS),"cost_pin":pin(COST),"domain_cap_pin":pin(CAPS),"residual_pin":pin(RESIDUAL),"identity_pin":pin([x[0] for x in TASKS]),"route_pin":pin([[x[0],x[1],x[3]] for x in TASKS]),"source_route_pin":pin({"source":"toy-fixture-v37","routes":[[x[0],x[1],x[3]] for x in TASKS]}),"source_task_pin":pin({"source":"toy-fixture-v37","tasks":TASKS}),"domain_task_pin":pin({"domain_caps":CAPS,"tasks":[[x[0],x[3],x[4]] for x in TASKS]}),"residual_route_pin":pin({"source":"toy-fixture-v37","residual":RESIDUAL,"routes":[[x[0],x[1],x[3]] for x in TASKS]}),"revision_residual_pin":pin({"revision":37,"source":"toy-fixture-v37","residual":RESIDUAL}),"context_route_pin":pin({"context":"toy-local","source":"toy-fixture-v37","routes":[[x[0],x[1],x[3]] for x in TASKS]}),"context":"toy-local","context_declaration_pin":pin({"context":"toy-local","prior_context_pin":PRIOR["context_route_pin"],"source":"toy-fixture-v37"}),"context_chain_pin":pin({"prior_declaration":PRIOR["context_declaration_pin"],"prior_frame":PREVIOUS,"revision":37}),"source_context_frame_pin":pin({"source":"toy-fixture-v37","context":"toy-local","prior_chain":PRIOR["context_chain_pin"],"prior_frame":PREVIOUS}),"lineage_frame_pin":pin({"previous_binding":PRIOR["source_context_frame_pin"],"prior_frame":PREVIOUS,"revision":37}),"frame_declaration_pin":pin({"prior_binding":PRIOR["lineage_frame_pin"],"prior_frame":PREVIOUS,"source":"toy-fixture-v37","context":"toy-local"}),"frame_manifest_pin":pin({"prior_declaration":PRIOR["frame_declaration_pin"],"prior_frame":PREVIOUS,"manifest":pin(TASKS)}),"typed_count_pin":pin({"count":len(TASKS),"type":"int","prior_frame":PREVIOUS}),"count_manifest_pin":pin({"count":len(TASKS),"prior_count_pin":PRIOR["typed_count_pin"],"manifest":pin(TASKS),"source":"toy-fixture-v37"}),"count_lineage_pin":pin({"prior_manifest":PRIOR["count_manifest_pin"],"count":len(TASKS),"type":"int","source":"toy-fixture-v37"}),"count_expected_pin":pin({"prior_lineage":PRIOR["count_lineage_pin"],"count":5,"manifest":pin(TASKS),"source":"toy-fixture-v37"}),"expected_lineage_pin":pin({"prior_expected":PRIOR["count_expected_pin"],"count":5,"type":"int","context":"toy-local","revision":37}),"expected_scope_pin":pin({"prior_lineage":PRIOR["expected_lineage_pin"],"count":5,"type":"int","source":"toy-fixture-v37","context":"toy-local"}),"expected_ancestry_pin":pin({"prior_scope":PRIOR["expected_scope_pin"],"prior_revision":36,"revision":37,"type":"int","count":5}),"ancestry_scope_pin":pin({"prior_ancestry":PRIOR["expected_ancestry_pin"],"source":"toy-fixture-v37","context":"toy-local","count":5,"revision":37}),"ancestry_chain_pin":pin({"prior_scope":PRIOR["ancestry_scope_pin"],"source":"toy-fixture-v37","prior_revision":36,"next_revision":37,"count":5}),"chain_scope_pin":pin({"prior_chain":PRIOR["ancestry_chain_pin"],"count":5,"type":"int","context":"toy-local","revision":37}),"chain_lineage_pin":pin({"prior_scope":PRIOR["chain_scope_pin"],"prior_revision":36,"current_revision":37,"source":"toy-fixture-v37"}),"unit_budget":9}
def task(op,d):
    if op=="sub":
        a,b=map(F,d.split(","));return str(a-b)
    if op=="neg":return str(-F(d))
    if op=="lower":return d.lower()
    if op=="count":return str(len(json.loads(d)))
    if op=="week_day":return str(F(d)*7)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W37" or frame.get("revision")!=37:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v37":return "source-hold"
    if frame.get("context")!="toy-local":return "context-hold"
    if frame.get("context_declaration_pin")!=pin({"context":"toy-local","prior_context_pin":PRIOR["context_route_pin"],"source":frame["source"]}):return "context-lineage-hold"
    if frame.get("context_chain_pin")!=pin({"prior_declaration":PRIOR["context_declaration_pin"],"prior_frame":PREVIOUS,"revision":37}):return "context-chain-hold"
    if frame.get("source_context_frame_pin")!=pin({"source":frame["source"],"context":frame["context"],"prior_chain":PRIOR["context_chain_pin"],"prior_frame":PREVIOUS}):return "source-context-frame-hold"
    if frame.get("lineage_frame_pin")!=pin({"previous_binding":PRIOR["source_context_frame_pin"],"prior_frame":PREVIOUS,"revision":37}):return "lineage-frame-hold"
    if frame.get("frame_declaration_pin")!=pin({"prior_binding":PRIOR["lineage_frame_pin"],"prior_frame":PREVIOUS,"source":frame["source"],"context":frame["context"]}):return "frame-declaration-hold"
    if frame.get("frame_manifest_pin")!=pin({"prior_declaration":PRIOR["frame_declaration_pin"],"prior_frame":PREVIOUS,"manifest":pin(TASKS)}):return "frame-manifest-hold"
    if type(frame.get("count")) is not int:return "count-type-hold"
    if frame["count"]!=len(TASKS):return "count-value-hold"
    if frame.get("typed_count_pin")!=pin({"count":len(TASKS),"type":"int","prior_frame":PREVIOUS}):return "count-pin-hold"
    if frame.get("count_manifest_pin")!=pin({"count":len(TASKS),"prior_count_pin":PRIOR["typed_count_pin"],"manifest":pin(TASKS),"source":frame["source"]}):return "count-manifest-hold"
    if frame.get("count_lineage_pin")!=pin({"prior_manifest":PRIOR["count_manifest_pin"],"count":len(TASKS),"type":"int","source":frame["source"]}):return "count-lineage-hold"
    if frame.get("count_expected_pin")!=pin({"prior_lineage":PRIOR["count_lineage_pin"],"count":5,"manifest":pin(TASKS),"source":frame["source"]}):return "count-expected-hold"
    if frame.get("expected_lineage_pin")!=pin({"prior_expected":PRIOR["count_expected_pin"],"count":5,"type":"int","context":frame["context"],"revision":37}):return "expected-lineage-hold"
    if frame.get("expected_scope_pin")!=pin({"prior_lineage":PRIOR["expected_lineage_pin"],"count":5,"type":"int","source":frame["source"],"context":frame["context"]}):return "expected-scope-hold"
    if frame.get("expected_ancestry_pin")!=pin({"prior_scope":PRIOR["expected_scope_pin"],"prior_revision":36,"revision":37,"type":"int","count":5}):return "expected-ancestry-hold"
    if frame.get("ancestry_scope_pin")!=pin({"prior_ancestry":PRIOR["expected_ancestry_pin"],"source":frame["source"],"context":frame["context"],"count":5,"revision":37}):return "ancestry-scope-hold"
    if frame.get("ancestry_chain_pin")!=pin({"prior_scope":PRIOR["ancestry_scope_pin"],"source":frame["source"],"prior_revision":36,"next_revision":37,"count":5}):return "ancestry-chain-hold"
    if frame.get("chain_scope_pin")!=pin({"prior_chain":PRIOR["ancestry_chain_pin"],"count":5,"type":"int","context":frame["context"],"revision":37}):return "chain-scope-hold"
    if frame.get("chain_lineage_pin")!=pin({"prior_scope":PRIOR["chain_scope_pin"],"prior_revision":36,"current_revision":37,"source":frame["source"]}):return "chain-lineage-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if any(type(cost) is not int or COST.get(op)!=[domain,cost] for _,op,_,domain,cost in rows):return "cost-domain-hold"
    if sum(cost for *_,cost in rows)>frame["unit_budget"]:return "budget-hold"
    residual={d:cap-sum(cost for _,_,_,domain,cost in rows if domain==d) for d,cap in CAPS.items()}
    if any(x<0 for x in residual.values()):return "domain-budget-hold"
    if pin(residual)!=frame["residual_pin"]:return "residual-hold"
    if pin([x[0] for x in rows])!=frame["identity_pin"]:return "identity-hold"
    if pin([[x[0],x[1],x[3]] for x in rows])!=frame["route_pin"]:return "route-hold"
    if pin({"source":frame["source"],"routes":[[x[0],x[1],x[3]] for x in rows]})!=frame["source_route_pin"]:return "source-route-hold"
    if pin({"context":frame["context"],"source":frame["source"],"routes":[[x[0],x[1],x[3]] for x in rows]})!=frame["context_route_pin"]:return "context-route-hold"
    if pin({"revision":frame["revision"],"source":frame["source"],"residual":residual})!=frame["revision_residual_pin"]:return "revision-residual-hold"
    if pin({"source":frame["source"],"residual":residual,"routes":[[x[0],x[1],x[3]] for x in rows]})!=frame["residual_route_pin"]:return "residual-route-hold"
    if pin({"domain_caps":CAPS,"tasks":[[x[0],x[3],x[4]] for x in rows]})!=frame["domain_task_pin"]:return "domain-task-hold"
    if pin({"source":frame["source"],"tasks":rows})!=frame["source_task_pin"]:return "source-task-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","week_day","1","unit",2]];bad=TASKS[:-1]+[["e","week_day","3/7","text",2]];over=TASKS[:-1]+[["e","sub","1,2","math",2]];shift=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:];under=TASKS[:1]+[["b","lower","X","text",1]]+TASKS[2:];res=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:]
    # total-legal but domain overflow: math becomes 5, total remains 8
    domain=TASKS[:-1]+[["e","sub","1,2","math",2]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=36),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_residual",dict(FRAME,residual_pin="0"*64),TASKS,"frame-hold"),("self_source_route",dict(FRAME,source_route_pin="0"*64),TASKS,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_domain",FRAME,bad,"cost-domain-hold"),("domain_over",FRAME,domain,"domain-budget-hold"),("residual_shift",FRAME,res,"residual-hold"),("changed_value",FRAME,changed,"source-task-hold"),("self_source_task",dict(FRAME,source_task_pin="0"*64),TASKS,"frame-hold"),("self_domain_task",dict(FRAME,domain_task_pin="0"*64),TASKS,"frame-hold"),("self_residual_route",dict(FRAME,residual_route_pin="0"*64),TASKS,"frame-hold"),("self_revision_residual",dict(FRAME,revision_residual_pin="0"*64),TASKS,"frame-hold"),("wrong_context",dict(FRAME,context="other"),TASKS,"context-hold"),("self_context_route",dict(FRAME,context_route_pin="0"*64),TASKS,"frame-hold"),("wrong_context_lineage",dict(FRAME,context_declaration_pin="0"*64),TASKS,"context-lineage-hold"),("wrong_context_chain",dict(FRAME,context_chain_pin="0"*64),TASKS,"context-chain-hold"),("wrong_source_context_frame",dict(FRAME,source_context_frame_pin="0"*64),TASKS,"source-context-frame-hold"),("wrong_lineage_frame",dict(FRAME,lineage_frame_pin="0"*64),TASKS,"lineage-frame-hold"),("wrong_frame_declaration",dict(FRAME,frame_declaration_pin="0"*64),TASKS,"frame-declaration-hold"),("wrong_frame_manifest",dict(FRAME,frame_manifest_pin="0"*64),TASKS,"frame-manifest-hold"),("bool_count",dict(FRAME,count=True),TASKS,"count-type-hold"),("float_count",dict(FRAME,count=5.0),TASKS,"count-type-hold"),("missing_count",{k:v for k,v in FRAME.items() if k!="count"},TASKS,"count-type-hold"),("wrong_count_pin",dict(FRAME,typed_count_pin="0"*64),TASKS,"count-pin-hold"),("wrong_count",dict(FRAME,count=4),TASKS,"count-value-hold"),("wrong_count_manifest",dict(FRAME,count_manifest_pin="wrong"),TASKS,"count-manifest-hold"),("missing_count_manifest",{k:v for k,v in FRAME.items() if k!="count_manifest_pin"},TASKS,"count-manifest-hold"),("wrong_count_lineage",dict(FRAME,count_lineage_pin="wrong"),TASKS,"count-lineage-hold"),("missing_count_lineage",{k:v for k,v in FRAME.items() if k!="count_lineage_pin"},TASKS,"count-lineage-hold"),("wrong_count_expected",dict(FRAME,count_expected_pin="wrong"),TASKS,"count-expected-hold"),("missing_count_expected",{k:v for k,v in FRAME.items() if k!="count_expected_pin"},TASKS,"count-expected-hold"),("wrong_expected_lineage",dict(FRAME,expected_lineage_pin="wrong"),TASKS,"expected-lineage-hold"),("missing_expected_lineage",{k:v for k,v in FRAME.items() if k!="expected_lineage_pin"},TASKS,"expected-lineage-hold"),("wrong_expected_scope",dict(FRAME,expected_scope_pin="wrong"),TASKS,"expected-scope-hold"),("missing_expected_scope",{k:v for k,v in FRAME.items() if k!="expected_scope_pin"},TASKS,"expected-scope-hold"),("wrong_expected_ancestry",dict(FRAME,expected_ancestry_pin="wrong"),TASKS,"expected-ancestry-hold"),("missing_expected_ancestry",{k:v for k,v in FRAME.items() if k!="expected_ancestry_pin"},TASKS,"expected-ancestry-hold"),("wrong_ancestry_scope",dict(FRAME,ancestry_scope_pin="wrong"),TASKS,"ancestry-scope-hold"),("missing_ancestry_scope",{k:v for k,v in FRAME.items() if k!="ancestry_scope_pin"},TASKS,"ancestry-scope-hold"),("wrong_ancestry_chain",dict(FRAME,ancestry_chain_pin="wrong"),TASKS,"ancestry-chain-hold"),("missing_ancestry_chain",{k:v for k,v in FRAME.items() if k!="ancestry_chain_pin"},TASKS,"ancestry-chain-hold"),("wrong_chain_scope",dict(FRAME,chain_scope_pin="wrong"),TASKS,"chain-scope-hold"),("missing_chain_scope",{k:v for k,v in FRAME.items() if k!="chain_scope_pin"},TASKS,"chain-scope-hold"),("wrong_chain_lineage",dict(FRAME,chain_lineage_pin="wrong"),TASKS,"chain-lineage-hold"),("missing_chain_lineage",{k:v for k,v in FRAME.items() if k!="chain_lineage_pin"},TASKS,"chain-lineage-hold"),("reordered",FRAME,TASKS[::-1],"identity-hold"),("route_swap",FRAME,[["a","neg","8/13","math",1],["b","sub","11/12,1/6","math",2]]+TASKS[2:],"route-hold"),("wrong_identity",FRAME,TASKS[:-1]+[["z","week_day","4/7","unit",2]],"identity-hold")]:
        r=admit(fr,rs,exp);assert r==w,(n,r,w);neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),stipulated_units=8*n,output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W37_COUNT_CHAIN_LINEAGE",frame=FRAME,domain_caps=CAPS,domain_residual=RESIDUAL,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),stipulated_total_units=sum(x["stipulated_units"] for x in runs),scope="warm Python CPU only; synthetic units residual and independent typed frame count binding, not energy/currency",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
