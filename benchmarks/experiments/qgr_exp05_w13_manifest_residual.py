import json,time
from fractions import Fraction as F
from qgr_exp05_w12_domain_residual import FRAME as PRIOR,pin,encode
TASKS=[["a","sub","5/6,1/4","math",2],["b","neg","7/9","math",1],["c","lower","TEST","text",1],["d","count","[1,2,3]","json",2],["e","week_day","4/7","unit",2]]
EXPECTED=["7/12","-7/9","test","3","4"]
PREVIOUS="2664865d79183e072cda934d2f549f4ef060b4df3ac28d6db4a3646bd267a032"
COST={"sub":["math",2],"neg":["math",1],"lower":["text",1],"count":["json",2],"week_day":["unit",2]}
CAPS={"math":4,"text":1,"json":2,"unit":2}
RESIDUAL={"math":1,"text":0,"json":0,"unit":0}
FRAME={"protocol":"W13","revision":13,"prior":PREVIOUS,"source":"toy-fixture-v13","count":5,"task_pin":pin(TASKS),"cost_pin":pin(COST),"domain_cap_pin":pin(CAPS),"residual_pin":pin(RESIDUAL),"identity_pin":pin([x[0] for x in TASKS]),"unit_budget":9}
def task(op,d):
    if op=="sub":
        a,b=map(F,d.split(","));return str(a-b)
    if op=="neg":return str(-F(d))
    if op=="lower":return d.lower()
    if op=="count":return str(len(json.loads(d)))
    if op=="week_day":return str(F(d)*7)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W13" or frame.get("revision")!=13:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v13":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if any(type(cost) is not int or COST.get(op)!=[domain,cost] for _,op,_,domain,cost in rows):return "cost-domain-hold"
    if sum(cost for *_,cost in rows)>frame["unit_budget"]:return "budget-hold"
    residual={d:cap-sum(cost for _,_,_,domain,cost in rows if domain==d) for d,cap in CAPS.items()}
    if any(x<0 for x in residual.values()):return "domain-budget-hold"
    if pin(residual)!=frame["residual_pin"]:return "residual-hold"
    if pin([x[0] for x in rows])!=frame["identity_pin"]:return "identity-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","week_day","1","unit",2]];bad=TASKS[:-1]+[["e","week_day","3/7","text",2]];over=TASKS[:-1]+[["e","sub","1,2","math",2]];shift=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:];under=TASKS[:1]+[["b","lower","X","text",1]]+TASKS[2:];res=TASKS[:1]+[["b","sub","1,2","math",2]]+TASKS[2:]
    # total-legal but domain overflow: math becomes 5, total remains 8
    domain=TASKS[:-1]+[["e","sub","1,2","math",2]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=12),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_residual",dict(FRAME,residual_pin="0"*64),TASKS,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_domain",FRAME,bad,"cost-domain-hold"),("domain_over",FRAME,domain,"domain-budget-hold"),("residual_shift",FRAME,res,"residual-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"identity-hold"),("wrong_identity",FRAME,TASKS[:-1]+[["z","week_day","4/7","unit",2]],"identity-hold")]:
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
    return dict(evidence_class="ACTUAL_HOST_EXP05_W13_MANIFEST_RESIDUAL",frame=FRAME,domain_caps=CAPS,domain_residual=RESIDUAL,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),stipulated_total_units=sum(x["stipulated_units"] for x in runs),scope="warm Python CPU only; synthetic units domain residual and identity manifest, not energy/currency",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
