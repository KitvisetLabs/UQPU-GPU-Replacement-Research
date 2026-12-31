import hashlib,json,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
# Frozen synthetic W01 acceptance workload; not a model/GPU workload.
TASKS=[("convert_m_to_mm","3/8","375"),("convert_h_to_s","7/4","6300"),("sum","13/9,5/6","41/18"),("multiply","9/14,21/5","27/10"),("parse_count",'{"x":[1,2,3],"y":0}',"3"),("parse_value",'{"value":"37/12"}',"37/12")]
def run_task(op,data):
    if op=="convert_m_to_mm":return str(F(data)*1000)
    if op=="convert_h_to_s":return str(F(data)*3600)
    if op in ("sum","multiply"):
        x,y=map(F,data.split(","));return str(x+y if op=="sum" else x*y)
    if op=="parse_count":return str(len(json.loads(data)["x"]))
    if op=="parse_value":return str(F(json.loads(data)["value"]))
    raise ValueError("unknown operation")
def once():
    result=[run_task(op,d) for op,d,_ in TASKS]
    assert result==[z for _,_,z in TASKS]
    return dict(accepted=len(result),outputs=result,sha256=hashlib.sha256(json.dumps(result,separators=(",",":")).encode()).hexdigest())
def packet():
    base=once();cold=[];warm=[]
    for _ in range(5):
        start=time.perf_counter_ns()
        proc=subprocess.run([sys.executable,str(Path(__file__).resolve()),"--child"],capture_output=True,text=True,check=True)
        ms=time.perf_counter_ns()-start
        assert json.loads(proc.stdout)==base
        cold.append(dict(wall_ns=ms,accepted=base["accepted"],boundary="Python process startup + task execution + stdout capture"))
    for _ in range(5):
        start=time.perf_counter_ns()
        for _ in range(100):assert once()==base
        ns=time.perf_counter_ns()-start
        warm.append(dict(wall_ns=ns,accepted=100*base["accepted"],boundary="in-process 100 fixture repetitions + exact acceptance check"))
    negatives=[]
    for op,data in (("unknown","0"),("parse_value","{}"),("sum","1/0,1")):
        try:run_task(op,data)
        except (ValueError,KeyError,ZeroDivisionError):negatives.append(op)
        else:raise AssertionError("invalid input admitted")
    assert run_task("sum","1,2")!="4";negatives.append("wrong_expected_output")
    return dict(evidence_class="ACTUAL_HOST_EXP05_W01_EXACT_ACCEPTANCE",fixture=TASKS,baseline=base,cold_runs=cold,warm_runs=warm,negative_controls=negatives,total_accepted=5*base["accepted"]+500*base["accepted"],actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,energy_j=None,memory_bytes=None,cost=None,comparison_validated=False)
if __name__=="__main__":print(json.dumps(once() if "--child" in sys.argv else packet(),indent=2))
