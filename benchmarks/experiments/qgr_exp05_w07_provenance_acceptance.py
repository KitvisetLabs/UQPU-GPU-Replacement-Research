import json,time
from fractions import Fraction as F
from qgr_exp05_w06_lineage_acceptance import FRAME as PRIOR,pin,encode
TASKS=[["a","subtract","11/12,5/8"],["b","square","-7/9"],["c","reverse","abc"],["d","list_sum","[2,-1,5]"],["e","hour_min","7/6"]]
EXPECTED=["7/24","49/81","cba","6","70"]
PREVIOUS="4bc85d49f27c577afa4490471bac22d23af4a3f82296fcb461fd9ecf92eb9290"
FRAME={"protocol":"W07","revision":7,"prior":PREVIOUS,"source":"local-toy-fixture-v7","count":5,"task_pin":pin(TASKS)}
def task(op,d):
    if op=="subtract":
        a,b=map(F,d.split(","));return str(a-b)
    if op=="square":return str(F(d)**2)
    if op=="reverse":return d[::-1]
    if op=="list_sum":return str(sum(json.loads(d)))
    if op=="hour_min":return str(F(d)*60)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W07" or frame.get("revision")!=7:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="local-toy-fixture-v7":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","hour_min","2"]]
    for label,fr,rs,want in [("stale",dict(FRAME,revision=6),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="unknown"),TASKS,"source-hold"),("self_declared",dict(FRAME,task_pin=pin(changed)),changed,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("changed",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"manifest-hold")]:
        got=admit(fr,rs,exp);assert got==want;neg.append([label,got])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W07_PROVENANCE_ACCEPTANCE",frame=FRAME,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python CPU only; prior frame and toy fixture source declared; no hardware comparisons",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
