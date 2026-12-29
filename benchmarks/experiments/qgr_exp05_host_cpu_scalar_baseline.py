#!/usr/bin/env python3
"""Actual shared-host CPU diagnostic for frozen scalar; no full EXP01/GPU baseline."""
import hashlib,json,math,os,platform,random,statistics,struct,time
from fractions import Fraction
from pathlib import Path
SIZES=(16,32,64,128,256,512,1024)
WARM=10;REPS=31;BATCH=20;TOL=1e-12
def require(ok,msg):
    if not ok:raise ValueError(msg)
def input_data(n):
    return [0.0]+[-1.0]*(n-1),[2.0]*n,[-1.0]*(n-1)+[0.0],[1.0]+[0.0]*(n-1)
def workspace(n):return ([0.0]*n,[0.0]*n,[0.0]*n)
def solve(data,work):
    a,b,c,di=data;u,v,x=work;n=len(b)
    u[0]=c[0]/b[0];v[0]=di[0]/b[0]
    for i in range(1,n):
        pivot=b[i]-a[i]*u[i-1];u[i]=c[i]/pivot;v[i]=(di[i]-a[i]*v[i-1])/pivot
    x[-1]=v[-1]
    for i in range(n-2,-1,-1):x[i]=v[i]-u[i]*x[i+1]
    return x
def validate(n,x,ref):
    err=abs(x[0]-ref);res=max(abs(2*v-(x[i-1] if i else 0)-(x[i+1] if i+1<n else 0)-(1 if i==0 else 0)) for i,v in enumerate(x))
    forward=max(abs(v-(n-i)/(n+1)) for i,v in enumerate(x))
    require(max(err,res,forward)<=TOL,"scalar/residual/forward")
    return {"scalar_abs_error":err,"residual_inf":res,"forward_error_inf":forward}
def summary(samples):
    ordered=sorted(samples);rng=random.Random(146)
    medians=sorted(statistics.median(rng.choices(samples,k=len(samples))) for _ in range(500))
    return {"all_batch_mean_ns":samples,"median_ns":statistics.median(samples),"p95_batch_mean_ns":ordered[math.ceil(.95*len(samples))-1],
        "descriptive_bootstrap_median_95pct_ns":[medians[12],medians[487]]}
def measure(fn):
    start=time.perf_counter_ns();value=fn();first=time.perf_counter_ns()-start
    for _ in range(WARM):fn()
    samples=[]
    for _ in range(REPS):
        start=time.perf_counter_ns()
        for _ in range(BATCH):last=fn()
        samples.append((time.perf_counter_ns()-start)/BATCH)
        require(last is not None,"missing output")
    return value,{"first_call_in_running_process_ns":first,**summary(samples)}
def environment():
    cpu=None;ram=None
    try:
        cpu=next(x.split(":",1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines() if x.startswith("model name"))
        ram=int(next(x.split()[1] for x in Path("/proc/meminfo").read_text().splitlines() if x.startswith("MemTotal:")))*1024
    except (OSError,StopIteration,ValueError):pass
    return {"python":platform.python_version(),"implementation":platform.python_implementation(),"os":platform.system(),
        "kernel":platform.release(),"machine":platform.machine(),"cpu_model_reported":cpu,"host_ram_reported_bytes":ram,
        "logical_cpu_count":os.cpu_count(),"affinity_cpu_count":len(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else None,
        "gpu":None,"vram":None,"clock_power_policy":None,"compiler":None,"runtime":"CPython standard library binary64"}
def packet():
    rows=[]
    for n in SIZES:
        ref=float(Fraction(n,n+1));data=input_data(n);work=workspace(n)
        def kernel():return solve(data,work)[0]
        def accepted():
            x=solve(input_data(n),workspace(n));validate(n,x,ref);return x[0]
        def closed():
            v=n/(n+1);require(abs(v-ref)<=TOL,"closed form scalar");return v
        value,k=measure(kernel);diagnostics=validate(n,work[2],ref)
        a,at=measure(accepted);c,ct=measure(closed)
        require(max(abs(value-ref),abs(a-ref),abs(c-ref))<=TOL,"scalar")
        manifest=json.dumps({"N":n,"A":"tridiag(-1,2,-1)","b":"e1","output":"scalar x[0]"},sort_keys=True,separators=(",",":"))
        rows.append({"N":n,"reference":str(Fraction(n,n+1)),"input_contract_sha256":hashlib.sha256(manifest.encode()).hexdigest(),
                     "scalar_output_binary64":value,"output_sha256_binary64":hashlib.sha256(struct.pack(">d",value)).hexdigest(),
                     "diagnostics":diagnostics,"resident_thomas_kernel":k,"accepted_thomas_task":at,"closed_form_accepted_scalar":ct,
                     "energy":None,"peak_memory":None,"retries":0})
    wrong=[0.]*16
    try:validate(16,wrong,16/17)
    except ValueError:pass
    else:raise AssertionError("wrong solution accepted")
    return {"evidence_class":"ACTUAL_SHARED_HOST_EXP05_CPU_SCALAR_DIAGNOSTIC_ONLY","environment":environment(),
        "timer":"perf_counter_ns","warmup_calls":WARM,"repetitions":REPS,"calls_per_batch":BATCH,
        "rows":rows,"wrong_solution_rejected":True,"process_cold_start_ns":None,"precision":"binary64",
        "gpu_runs":0,"qpu_runs":0,"complete_EXP01_gate":False,"energy_measurement_method":None}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
