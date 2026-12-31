import json,hashlib,time
from fractions import Fraction as F
from qgr_exp05_w05_frame_version_acceptance import FRAME as PRIOR,pin,encode
TASKS=[["a","sum","2/9,7/18"],["b","divide","-4/5,2/3"],["c","cm_mm","11/8"],["d","has_a",'{"a":1}'],["e","sort","b a c"]]
EXPECTED=["11/18","-6/5","55/4","true","a b c"]
PREVIOUS="5849b3e97835c34af2c3902020219675f9c51ee4d5d9a2a89cbc5b463a046142"
FRAME={"protocol":"W06","revision":6,"prior":PREVIOUS,"count":5,"task_pin":pin(TASKS)}
def task(op,d):
    if op in ("sum","divide"):
        a,b=map(F,d.split(","));return str(a+b if op=="sum" else a/b)
    if op=="cm_mm":return str(F(d)*10)
    if op=="has_a":return json.dumps("a" in json.loads(d))
    if op=="sort":return " ".join(sorted(d.split()))
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W06" or frame.get("revision")!=6:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","sort","a"]]
    for label,fr,rs,want in [("stale",dict(FRAME,revision=5),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("self_declared",dict(FRAME,task_pin=pin(changed)),changed,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("changed",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"manifest-hold")]:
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
    return dict(evidence_class="ACTUAL_HOST_EXP05_W06_LINEAGE_ACCEPTANCE",frame=FRAME,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python CPU only; prior frame pinned from W05 result; no hardware/model inference claim",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
