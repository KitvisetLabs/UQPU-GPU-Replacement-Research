import json,time
from fractions import Fraction as F
from qgr_exp05_w10_cost_scope import FRAME as PRIOR,pin,encode
TASKS=[["a","divide","5/6,2/3","math",3],["b","abs","-8/11","math",1],["c","upper","toy","text",1],["d","length","[0,1,2]","json",2],["e","day_h","7/12","unit",2]]
EXPECTED=["5/4","8/11","TOY","3","14"]
PREVIOUS="bf32b16a0190328a522b99e9524f5eb12e8905b9679541e2a8830b74617e4fdb"
COST={"divide":["math",3],"abs":["math",1],"upper":["text",1],"length":["json",2],"day_h":["unit",2]}
CAPS={"math":4,"text":1,"json":2,"unit":2}
FRAME={"protocol":"W11","revision":11,"prior":PREVIOUS,"source":"toy-fixture-v11","count":5,"task_pin":pin(TASKS),"cost_pin":pin(COST),"domain_cap_pin":pin(CAPS),"unit_budget":9}
def task(op,d):
    if op=="divide":
        a,b=map(F,d.split(","));return str(a/b)
    if op=="abs":return str(abs(F(d)))
    if op=="upper":return d.upper()
    if op=="length":return str(len(json.loads(d)))
    if op=="day_h":return str(F(d)*24)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W11" or frame.get("revision")!=11:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v11":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if any(type(cost) is not int or COST.get(op)!=[domain,cost] for _,op,_,domain,cost in rows):return "cost-domain-hold"
    if sum(cost for *_,cost in rows)>frame["unit_budget"]:return "budget-hold"
    if any(sum(cost for _,_,_,d,cost in rows if d==domain)>cap for domain,cap in CAPS.items()):return "domain-budget-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","day_h","1","unit",2]];bad=TASKS[:-1]+[["e","day_h","7/12","text",2]];over=TASKS[:-1]+[["e","divide","1,2","math",3]];domain=TASKS[:-1]+[["e","abs","1","math",1]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=10),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_budget",dict(FRAME,unit_budget=99),over,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_domain",FRAME,bad,"cost-domain-hold"),("bool_cost",FRAME,TASKS[:-1]+[["e","day_h","7/12","unit",True]],"cost-domain-hold"),("over_budget",FRAME,over,"budget-hold"),("domain_over",FRAME,domain,"domain-budget-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"manifest-hold")]:
        r=admit(fr,rs,exp);assert r==w;neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),stipulated_units=9*n,output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W11_COST_DOMAIN",frame=FRAME,domain_caps=CAPS,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),stipulated_total_units=sum(x["stipulated_units"] for x in runs),scope="warm Python CPU only; synthetic units and per-domain caps, not energy/currency",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
