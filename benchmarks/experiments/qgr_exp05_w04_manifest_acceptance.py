import json,hashlib,time
from fractions import Fraction as F
MANIFEST=[["a","add","4/7,5/14"],["b","divide","5/8,3/4"],["c","unit_l_to_ml","3/5"],["d","reverse","abc"],["e","parse_int",'{"v":-4}'],["f","keys",'{"z":0,"b":1}']]
EXPECTED=["13/14","5/6","600","cba","-4","b,z"]
def pin(x):return hashlib.sha256(json.dumps(x,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def task(op,d):
    if op in ("add","divide"):
        x,y=map(F,d.split(","));return str(x+y if op=="add" else x/y)
    if op=="unit_l_to_ml":return str(F(d)*1000)
    if op=="reverse":return d[::-1]
    if op=="parse_int":
        x=json.loads(d)["v"]
        if type(x) is not int:raise ValueError("type")
        return str(x)
    if op=="keys":return ",".join(sorted(json.loads(d).keys()))
    raise ValueError("unknown")
def admit(candidate,expected_pin):
    if len(candidate)!=len(MANIFEST):return "length"
    ids=[x[0] for x in candidate]
    if len(set(ids))!=len(ids):return "duplicate"
    if pin(candidate)!=expected_pin:return "manifest-pin"
    return "accepted"
def packet():
    p=pin(MANIFEST);neg=[]
    for label,rows,expect in (("truncated",MANIFEST[:-1],"length"),("trailing",MANIFEST+[["g","reverse","x"]],"length"),("duplicate",MANIFEST[:-1]+[MANIFEST[0]],"duplicate"),("reordered",MANIFEST[::-1],"manifest-pin"),("changed_input",MANIFEST[:-1]+[["f","keys",'{"x":0}']],"manifest-pin")):
        result=admit(rows,p);assert result==expect;neg.append([label,result])
    runs=[]
    for n in (1,8,32):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(MANIFEST,p)=="accepted"
            admit_ns=time.perf_counter_ns()-t
            t=time.perf_counter_ns()
            out=[[task(op,d) for _,op,d in MANIFEST] for _ in range(n)]
            execute_ns=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert all(z==EXPECTED for z in out);result_pin=pin(out);verify_ns=time.perf_counter_ns()-t
            assert result_pin==pin([EXPECTED]*n)
            runs.append(dict(batch_size=n,rep=rep+1,manifest_admission_wall_ns=admit_ns,execution_wall_ns=execute_ns,output_verification_wall_ns=verify_ns,accepted=n*len(EXPECTED),result_pin=result_pin))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W04_MANIFEST_ACCEPTANCE",manifest=MANIFEST,expected_outputs=EXPECTED,manifest_pin=p,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python host exact fixture, phase timings separate; no model comparison",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,energy_j=None,memory_bytes=None,cost=None,comparison_validated=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
