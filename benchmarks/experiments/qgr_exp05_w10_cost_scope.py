import json,time
from fractions import Fraction as F
from qgr_exp05_w09_source_domain import FRAME as PRIOR,pin,encode
TASKS=[["a","add","1/6,5/9",2],["b","neg","-3/7",1],["c","length","abcd",1],["d","sum","[2,3,4]",3],["e","l_ml","3/20",2]]
EXPECTED=["13/18","3/7","4","9","150"]
PREVIOUS="e5600fdb59f62b77e74ae8d9aa5c13235310da67dd3eda50779d3fe5479bad70"
COST={"add":2,"neg":1,"length":1,"sum":3,"l_ml":2}
FRAME={"protocol":"W10","revision":10,"prior":PREVIOUS,"source":"toy-fixture-v10","count":5,"task_pin":pin(TASKS),"cost_pin":pin(COST),"unit_budget":9}
def task(op,d):
    if op=="add":
        a,b=map(F,d.split(","));return str(a+b)
    if op=="neg":return str(-F(d))
    if op=="length":return str(len(d))
    if op=="sum":return str(sum(json.loads(d)))
    if op=="l_ml":return str(F(d)*1000)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W10" or frame.get("revision")!=10:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v10":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if any(type(cost) is not int or COST.get(op)!=cost for _,op,_,cost in rows):return "cost-scope-hold"
    if sum(cost for *_,cost in rows)>frame["unit_budget"]:return "budget-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","l_ml","1",2]];bad=TASKS[:-1]+[["e","l_ml","3/20",1]];over=TASKS[:-1]+[["e","sum","[1]",3]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=9),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_budget",dict(FRAME,unit_budget=99),over,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_cost",FRAME,bad,"cost-scope-hold"),("bool_cost",FRAME,TASKS[:-1]+[["e","l_ml","3/20",True]],"cost-scope-hold"),("over_budget",FRAME,over,"budget-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"manifest-hold")]:
        r=admit(fr,rs,exp);assert r==w;neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),stipulated_units=9*n,output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W10_COST_SCOPE",frame=FRAME,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),stipulated_total_units=sum(x["stipulated_units"] for x in runs),scope="warm Python CPU only, stipulated integer workload units not physical energy or currency",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
