import json,hashlib,time,copy
from fractions import Fraction as F
TASKS=[["a","mul","7/9,3/14"],["b","parse_int",'{"v":0}'],["c","lower","ABC"],["d","minute_to_second","-3/2"],["e","array_count","[1,2,3,4]"]]
EXPECTED=["1/6","0","abc","-90","4"]
def encode(x):return json.dumps(x,separators=(",",":"),sort_keys=True,ensure_ascii=False).encode()
def pin(x):return hashlib.sha256(encode(x)).hexdigest()
FRAME={"protocol":"W05","revision":5,"count":5,"task_pin":pin(TASKS)}
def task(op,d):
    if op=="mul":
        x,y=map(F,d.split(","));return str(x*y)
    if op=="parse_int":
        x=json.loads(d)["v"]
        if type(x) is not int:raise ValueError("type")
        return str(x)
    if op=="lower":return d.lower()
    if op=="minute_to_second":return str(F(d)*60)
    if op=="array_count":return str(len(json.loads(d)))
    raise ValueError("unknown")
def admit(frame,rows,expected_frame_pin):
    if frame.get("protocol")!="W05" or frame.get("revision")!=5:return "version-hold"
    if pin(frame)!=expected_frame_pin:return "frame-pin-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if pin(rows)!=frame["task_pin"]:return "task-pin-hold"
    return "accepted"
def packet():
    p=pin(FRAME);neg=[]
    altered=TASKS[:-1]+[["e","array_count","[1]"]]
    cases=[("stale",dict(FRAME,revision=4),TASKS,"version-hold"),("wrong_protocol",dict(FRAME,protocol="W04"),TASKS,"version-hold"),("self_redeclared",dict(FRAME,task_pin=pin(altered)),altered,"frame-pin-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("changed_task",FRAME,altered,"task-pin-hold"),("reordered",FRAME,TASKS[::-1],"task-pin-hold")]
    for label,frame,rows,expect in cases:
        result=admit(frame,rows,p);assert result==expect;neg.append([label,result])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,p)=="accepted"
            frame_ns=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d in TASKS] for _ in range(n)];exec_ns=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert all(x==EXPECTED for x in out);digest=pin(out);verify_ns=time.perf_counter_ns()-t
            assert digest==pin([EXPECTED]*n)
            runs.append(dict(batch_size=n,rep=rep+1,frame_admission_wall_ns=frame_ns,execution_wall_ns=exec_ns,verification_wall_ns=verify_ns,accepted=n*len(EXPECTED),output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W05_FRAME_VERSION_ACCEPTANCE",frame=FRAME,expected_frame_pin=p,frame_bytes=len(encode(FRAME)),task_manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python host only; version and manifest pins independently expected; no model comparison",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,energy_j=None,memory_bytes=None,cost=None,comparison_validated=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
