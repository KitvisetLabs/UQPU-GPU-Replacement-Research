#!/usr/bin/env python3
"""Same exact balanced-clique full-output task, measured host file sink."""
import hashlib,itertools,json,math,os,platform,resource,subprocess,sys,tempfile,time,tracemalloc
N=20;K=10;WIDTH=3
def items():
    for choice in itertools.combinations(range(N),K):
        yield sum(1<<i for i in choice).to_bytes(WIDTH,"little")
def worker(mode):
    baseline=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    tracemalloc.start();start=time.perf_counter_ns();count=0;sha=hashlib.sha256()
    with tempfile.TemporaryFile() as sink:
        seq=list(items()) if mode=="materialized-list" else items()
        for b in seq:sink.write(b);sha.update(b);count+=1
        sink.flush();os.fsync(sink.fileno());persist_ns=time.perf_counter_ns()-start
        sink.seek(0);audit=hashlib.sha256();total=0
        for b in iter(lambda:sink.read(65536),b""):audit.update(b);total+=len(b)
        assert audit.hexdigest()==sha.hexdigest()
        accepted_ns=time.perf_counter_ns()-start
        _,py_peak=tracemalloc.get_traced_memory();tracemalloc.stop()
    assert count==math.comb(N,K) and total==count*WIDTH
    return {"mode":mode,"count":count,"bytes":total,"digest":sha.hexdigest(),"fsync_elapsed_ns":persist_ns,
            "accepted_elapsed_ns":accepted_ns,"tracemalloc_peak_python_bytes":py_peak,"process_peak_rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "process_prior_peak_rss_kib":baseline}
def packet():
    rows=[]
    for mode in ("streaming","materialized-list"):
        for rep in range(3):
            out=json.loads(subprocess.check_output([sys.executable,__file__,"--worker",mode],text=True));rows.append({"rep":rep,**out})
    assert len({(x["count"],x["bytes"],x["digest"]) for x in rows})==1
    return {"evidence_class":"ACTUAL_SHARED_HOST_MATCHED_OUTPUT_FILE_SINK","n":N,"optimal_count":math.comb(N,K),
            "python":platform.python_version(),"system":platform.system(),"rows":rows,"test_split_touched":False,"qpu_runs":0,"gpu_runs":0,
            "energy":None,"mobile_device":False}
if __name__=="__main__":
    print(json.dumps(worker(sys.argv[2]) if len(sys.argv)>1 and sys.argv[1]=="--worker" else packet(),indent=2))
