import json,time
from fractions import Fraction as F
from qgr_exp05_w07_provenance_acceptance import FRAME as PRIOR,pin,encode
TASKS=[["a","add","5/14,3/7","toy-math"],["b","reciprocal","-9/4","toy-math"],["c","upper","abc","toy-text"],["d","dict_count",'{"x":1,"y":2}',"toy-json"],["e","kg_g","3/8","toy-unit"]]
EXPECTED=["11/14","-4/9","ABC","2","375"]
PREVIOUS="49bdf70f61575a00540ad03c66207970b31a7922af308792cd291155a587e512"
FRAME={"protocol":"W08","revision":8,"prior":PREVIOUS,"source":"toy-fixture-v8","count":5,"task_pin":pin(TASKS),"source_pin":pin([[x[0],x[3]] for x in TASKS])}
def task(op,d):
    if op=="add":
        a,b=map(F,d.split(","));return str(a+b)
    if op=="reciprocal":return str(1/F(d))
    if op=="upper":return d.upper()
    if op=="dict_count":return str(len(json.loads(d)))
    if op=="kg_g":return str(F(d)*1000)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W08" or frame.get("revision")!=8:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v8":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if pin([[x[0],x[3]] for x in rows])!=frame["source_pin"]:return "task-source-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","kg_g","1","toy-unit"]];bad=TASKS[:-1]+[["e","kg_g","3/8","other"]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=7),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_declared",dict(FRAME,source_pin=pin([[x[0],x[3]] for x in bad]),task_pin=pin(bad)),bad,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("changed_source",FRAME,bad,"task-source-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"task-source-hold")]:
        r=admit(fr,rs,exp);assert r==w;neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W08_TASK_PROVENANCE",frame=FRAME,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python CPU only, per-task toy source pins",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
