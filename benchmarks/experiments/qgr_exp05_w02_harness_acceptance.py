import hashlib,json,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
TASKS=[("sort_integers","[3,-2,3,0]","[-2,0,3,3]"),("mean","2/3,5/6,1/2","2/3"),("parse_int",'{"n":7}',"7"),("unit_kg_to_g","-9/8","-1125"),("subtract","7/5,3/8","41/40"),("count_keys",'{"a":1,"b":2}',"2"),("normalize_space","  a  b ","a b")]
def run_task(op,data):
    if op=="sort_integers":
        seq=json.loads(data)
        if not isinstance(seq,list) or not all(type(z) is int for z in seq):raise ValueError("integer list")
        return json.dumps(sorted(seq),separators=(",",":"))
    if op=="mean":
        xs=list(map(F,data.split(",")));return str(sum(xs)/len(xs))
    if op=="parse_int":
        x=json.loads(data)["n"]
        if type(x) is not int:raise ValueError("strict integer")
        return str(x)
    if op=="unit_kg_to_g":return str(F(data)*1000)
    if op=="subtract":
        x,y=map(F,data.split(","));return str(x-y)
    if op=="count_keys":return str(len(json.loads(data)))
    if op=="normalize_space":return " ".join(data.split())
    raise ValueError("unknown operation")
def once():
    result=[run_task(op,d) for op,d,_ in TASKS]
    assert result==[z for _,_,z in TASKS]
    return dict(accepted=len(result),outputs=result,sha256=hashlib.sha256(json.dumps(result,separators=(",",":")).encode()).hexdigest())
def noop():return {"sentinel":"EMPTY_CONTROL","accepted":0}
def cold(flag,expect):
    start=time.perf_counter_ns()
    proc=subprocess.run([sys.executable,str(Path(__file__).resolve()),flag],capture_output=True,text=True,check=True)
    elapsed=time.perf_counter_ns()-start;assert json.loads(proc.stdout)==expect
    return elapsed
def packet():
    base=once();rows=[]
    for i in range(5):
        c=cold("--child",base);n=cold("--noop",noop())
        start=time.perf_counter_ns()
        for _ in range(100):assert once()==base
        warm=time.perf_counter_ns()-start
        start=time.perf_counter_ns()
        for _ in range(100):assert noop()=={"sentinel":"EMPTY_CONTROL","accepted":0}
        empty=time.perf_counter_ns()-start
        rows.append(dict(pair=i+1,cold_task_wall_ns=c,cold_noop_wall_ns=n,warm_100_task_wall_ns=warm,warm_100_noop_wall_ns=empty,cold_accepted=7,warm_accepted=700,noop_accepted=0))
    negatives=[]
    for op,data in (("parse_int",'{"n":true}'),("parse_int",'{"n":"7"}'),("sort_integers","[1,true]"),("unknown","0")):
        try:run_task(op,data)
        except ValueError:negatives.append([op,data])
        else:raise AssertionError("invalid admitted")
    assert run_task("subtract","2,1")!="2";negatives.append(["wrong_expected_output","2"])
    return dict(evidence_class="ACTUAL_HOST_EXP05_W02_HARNESS_ACCEPTANCE",fixture=TASKS,baseline=base,paired_runs=rows,total_task_accepted=3535,negative_controls=negatives,timing_boundary="cold process + stdout; warm in-process repeated validation; no-op controls distinct and not subtracted",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,energy_j=None,memory_bytes=None,cost=None,comparison_validated=False)
if __name__=="__main__":print(json.dumps(once() if "--child" in sys.argv else noop() if "--noop" in sys.argv else packet(),indent=2))
