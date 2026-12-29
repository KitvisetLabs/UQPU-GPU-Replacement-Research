#!/usr/bin/env python3
"""Two-pass exact argmax streaming versus materialized accepted output."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qgr_graph_cpu_baseline as exact
def score(d,m):
    n,e,w,den,_=d
    return sum(v*((m>>a^m>>b)&1) for (a,b),v in zip(e,w))
def packed(n,m):return m.to_bytes((n+7)//8,"little")
def run(d):
    n=d[0];size=1<<n
    best=max(score(d,m) for m in range(size));digest=hashlib.sha256();count=0;max_chunk=0
    # One output at a time, no list of all optimum strings.
    for m in range(size):
        if score(d,m)==best:
            b=packed(n,m);digest.update(b);count+=1;max_chunk=max(max_chunk,len(b))
    return {"optimum":str(F(best,d[3])),"count":count,"sha256":digest.hexdigest(),"total_bytes":count*((n+7)//8),
            "max_output_chunk_bytes":max_chunk,"objective_evaluations":2*size}
def reference(n,a):
    # Frozen bitstrings in vertex-index order; numerical enumeration order.
    masks=sorted(sum(int(b)<<i for i,b in enumerate(s)) for s in a)
    return b"".join(packed(n,m) for m in masks)
def packet(mb,rb):
    m=json.loads(mb,parse_float=F);r=json.loads(rb,parse_float=F);assert r["manifest_sha256"]==hashlib.sha256(mb).hexdigest()
    rows=[];certs={x["instance_id"]:x for x in r["certificates"]}
    for g in m["instances"]:
        if g["split"]=="test":continue
        d=exact.prepare(g);cert=certs[g["id"]];out,t=exact.measure(lambda:run(d));raw=reference(d[0],cert["optimal_assignments"])
        assert F(out["optimum"])==F(cert["optimum_score"]) and out["count"]==len(cert["optimal_assignments"])
        assert out["total_bytes"]==len(raw) and out["sha256"]==hashlib.sha256(raw).hexdigest()
        width=out["max_output_chunk_bytes"];assert width and len(raw)>=2*width
        truncated=raw[:-width];duplicate=raw+raw[:width];reverse=b"".join(raw[i:i+width] for i in range(len(raw)-width,-1,-width))
        assert all(hashlib.sha256(x).hexdigest()!=out["sha256"] for x in (truncated,duplicate,reverse))
        rows.append({"id":g["id"],**out,"negative_controls":3,"resident_two_pass_ns":t})
    return {"evidence_class":"ACTUAL_HOST_EXACT_STREAMED_ARGMAX_CONTROL","rows":rows,"test_split_touched":False,
            "actual_peak_memory":None,"output_sink_measured":False,"gpu_runs":0,"qpu_runs":0}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),(root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes()),indent=2))
