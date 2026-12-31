import json,time
from fractions import Fraction as F
from qgr_exp05_w13_manifest_residual import FRAME as PRIOR,pin,encode
TASKS=[["a","sub","11/12,1/6","math",2],["b","neg","8/13","math",1],["c","lower","SCOPE","text",1],["d","count","[1,2]","json",2],["e","week_day","5/7","unit",2]]
EXPECTED=["3/4","-8/13","scope","2","5"]
PREVIOUS="ca6bed6a1c00d1ace95beb3f6713c28c36599a1ed5bb07e6ce2e3a080a6205c3"
COST={"sub":["math",2],"neg":["math",1],"lower":["text",1],"count":["json",2],"week_day":["unit",2]}
CAPS={"math":4,"text":1,"json":2,"unit":2}
RESIDUAL={"math":1,"text":0,"json":0,"unit":0}
FRAME={"protocol":"W14","revision":14,"prior":PREVIOUS,"source":"toy-fixture-v14","count":5,"task_pin":pin(TASKS),"cost_pin":pin(COST),"domain_cap_pin":pin(CAPS),"residual_pin":pin(RESIDUAL),"identity_pin":pin([x[0] for x in TASKS]),"route_pin":pin([[x[0],x[1],x[3]] for x in TASKS]),"unit_budget":9}
def task(op,d):
    if op=="sub":
        a,b=map(F,d.split(","));return str(a-b)
    if op=="neg":return str(-F(d))
    if op=="lower":return d.lower()
    if op=="count":return str(len(json.loads(d)))
    if op=="week_day":return str(F(d)*7)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W14" or frame.get("revision")!=14:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v14":return "source-hold"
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
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","week_day","1","unit",2]];bad=TASKS[:-1]+[["e","week_day","3/7","text",2]];over=TASKS[:-1]+[["e","sub","1,2","math",2]];shift=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:];under=TASKS[:1]+[["b","lower","X","text",1]]+TASKS[2:];res=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:]
    # total-legal but domain overflow: math becomes 5, total remains 8
    domain=TASKS[:-1]+[["e","sub","1,2","math",2]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=13),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_residual",dict(FRAME,residual_pin="0"*64),TASKS,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_domain",FRAME,bad,"cost-domain-hold"),("domain_over",FRAME,domain,"domain-budget-hold"),("residual_shift",FRAME,res,"residual-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"identity-hold"),("route_swap",FRAME,[["a","neg","8/13","math",1],["b","sub","11/12,1/6","math",2]]+TASKS[2:],"route-hold"),("wrong_identity",FRAME,TASKS[:-1]+[["z","week_day","4/7","unit",2]],"identity-hold")]:
        r=admit(fr,rs,exp);assert r==w;neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),stipulated_units=8*n,output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W14_SOURCE_MANIFEST",frame=FRAME,domain_caps=CAPS,domain_residual=RESIDUAL,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),stipulated_total_units=sum(x["stipulated_units"] for x in runs),scope="warm Python CPU only; synthetic units domain residual, identity and operation route manifest, not energy/currency",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
