#!/usr/bin/env python3
"""Actual CPU signed graph train/validation comparator, exact Gray-code symmetry."""
import hashlib,json,math,platform,statistics,time
from fractions import Fraction as F
from pathlib import Path
REPS=31;BATCH=20;WARM=10
def require(ok,msg):
    if not ok:raise ValueError(msg)
def prepare(g):
    n=g["vertex_count"];edges=[tuple(e) for e in g["edges"]];weights=[F(w) for w in g["weights"]]
    den=math.lcm(*(x.denominator for x in weights));scaled=[int(w*den) for w in weights]
    require(g["split"]!="test" and len(edges)==len(scaled) and all(0<=a<b<n for a,b in edges),"input")
    adj=[[] for _ in range(n)]
    for (a,b),w in zip(edges,scaled):adj[a].append((b,w));adj[b].append((a,w))
    return n,edges,scaled,den,adj
def strings(masks,n):return sorted("".join(str((m>>i)&1) for i in range(n)) for m in masks)
def brute(data):
    n,edges,w,den,adj=data;best=None;masks=[]
    for m in range(1<<n):
        v=sum(x*((m>>a^m>>b)&1) for (a,b),x in zip(edges,w))
        if best is None or v>best:best=v;masks=[m]
        elif v==best:masks.append(m)
    return F(best,den),strings(masks,n)
def gray(data):
    n,edges,w,den,adj=data;best=score=0;prev=0;masks=[0]
    for i in range(1,1<<(n-1)):
        g=i^(i>>1);bit=(g^prev).bit_length();old=prev<<1
        for other,weight in adj[bit]:score+=weight if ((old>>bit^old>>other)&1)==0 else -weight
        cur=g<<1
        if score>best:best=score;masks=[cur]
        elif score==best:masks.append(cur)
        prev=g
    full=(1<<n)-1
    return F(best,den),strings(masks+[m^full for m in masks],n)
def verify(out,cert):
    require(out[0]==F(cert["optimum_score"]) and out[1]==cert["optimal_assignments"],"full optimum/argmax mismatch")
    return out
def measure(fn):
    for _ in range(WARM):fn()
    samples=[]
    for _ in range(REPS):
        t=time.perf_counter_ns()
        for _ in range(BATCH):out=fn()
        samples.append((time.perf_counter_ns()-t)/BATCH)
    return out,{"all_batch_mean_ns":samples,"median_ns":statistics.median(samples),"p95_batch_mean_ns":sorted(samples)[math.ceil(.95*REPS)-1]}
def packet(mb,rb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F)
    require(refs["manifest_sha256"]==hashlib.sha256(mb).hexdigest(),"manifest binding")
    ids={g["id"] for g in manifest["instances"] if g["split"]!="test"}
    certs={r["instance_id"]:r for r in refs["certificates"] if r["instance_id"] in ids};rows=[]
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        cert=certs[g["id"]];d=prepare(g);n=d[0]
        # independent full integer enumeration versus gauge-fixed incremental Gray walk.
        x,bt=measure(lambda:brute(d));verify(x,cert)
        y,gt=measure(lambda:gray(d));verify(y,cert)
        require(x==y,"independent agreement")
        z,at=measure(lambda:verify(gray(prepare(g)),cert));require(z==x,"accepted outcome")
        bad=(x[0],x[1][:-1])
        try:verify(bad,cert)
        except ValueError:pass
        else:raise AssertionError("missing degenerate optimum")
        rows.append({"id":g["id"],"split":g["split"],"N":n,"brute_evaluations":1<<n,"gray_evaluations":1<<(n-1),
            "optimum_exact":str(z[0]),"full_argmax_count":len(z[1]),"output_sha256":hashlib.sha256(json.dumps([str(z[0]),z[1]],separators=(",",":")).encode()).hexdigest(),
            "resident_brute":bt,"resident_gray":gt,"accepted_gray_prepare_validate":at})
    return {"evidence_class":"ACTUAL_SHARED_CPU_SIGNED_GRAPH_TRAIN_VALIDATION_ONLY","manifest_sha256":hashlib.sha256(mb).hexdigest(),
        "reference_sha256":hashlib.sha256(rb).hexdigest(),"python":platform.python_version(),"os":platform.system(),"machine":platform.machine(),
        "kernel":platform.release(),"cpu_model_reported":next((l.split(":",1)[1].strip() for l in Path("/proc/cpuinfo").read_text().splitlines() if l.startswith("model name")),None),
        "warmup_calls":WARM,"repetitions":REPS,"calls_per_batch":BATCH,"rows":rows,"full_argmax_agreements":len(rows),
        "missing_optimum_defects":len(rows),"test_split_touched":False,"gpu_runs":0,"qpu_runs":0,"energy":None,"peak_memory":None,
        "complete_EXP01_gate":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
