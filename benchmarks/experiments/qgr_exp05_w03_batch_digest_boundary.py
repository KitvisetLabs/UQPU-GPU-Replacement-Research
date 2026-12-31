import hashlib,json,math,time
from fractions import Fraction as F
TASKS=[("median","[7,1,4,2]","3"),("gcd","18,24","6"),("keys",'{"z":0,"a":3}',"a,z"),("c_to_f","25/2","109/2"),("divide","-7/8,21/4","-1/6"),("parse_bool",'{"ok":false}',"false")]
def run_task(op,data):
    if op=="median":
        x=json.loads(data)
        if not isinstance(x,list) or len(x)!=4 or not all(type(v) is int for v in x):raise ValueError("strict list")
        x=sorted(x);return str(F(x[1]+x[2],2))
    if op=="gcd":
        x,y=map(int,data.split(","));return str(math.gcd(x,y))
    if op=="keys":
        x=json.loads(data)
        if type(x) is not dict:raise ValueError("object")
        return ",".join(sorted(x.keys()))
    if op=="c_to_f":return str(F(data)*F(9,5)+32)
    if op=="divide":
        x,y=map(F,data.split(","));return str(x/y)
    if op=="parse_bool":
        x=json.loads(data)["ok"]
        if type(x) is not bool:raise ValueError("strict boolean")
        return json.dumps(x)
    raise ValueError("unknown")
def packet():
    expected=[x[2] for x in TASKS];rows=[]
    def digest(x):return hashlib.sha256(json.dumps(x,separators=(",",":")).encode()).hexdigest()
    one=digest(expected)
    for n in (1,16,64):
        for rep in range(5):
            t=time.perf_counter_ns()
            result=[[run_task(op,d) for op,d,_ in TASKS] for _ in range(n)]
            execute=time.perf_counter_ns()-t
            t=time.perf_counter_ns()
            assert all(x==expected for x in result)
            dh=digest(result)
            verify=time.perf_counter_ns()-t
            assert dh==digest([expected]*n)
            rows.append(dict(batch_size=n,rep=rep+1,execution_wall_ns=execute,verification_and_digest_wall_ns=verify,accepted=n*len(expected),batch_digest=dh))
    neg=[]
    for op,data in (("median","[1,true,2,3]"),("parse_bool",'{"ok":0}'),("divide","1,0"),("keys","[1,2]"),("unknown","x")):
        try:run_task(op,data)
        except (ValueError,ZeroDivisionError):neg.append(op)
        else:raise AssertionError("invalid admitted")
    return dict(evidence_class="ACTUAL_HOST_EXP05_W03_BATCH_DIGEST_BOUNDARY",fixture=TASKS,expected_digest=one,runs=rows,total_accepted=sum(r["accepted"] for r in rows),negative_controls=neg,scope="warm Python host compute and separately measured verification/digest; no model comparison",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,energy_j=None,memory_bytes=None,cost=None,comparison_validated=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
