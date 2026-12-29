#!/usr/bin/env python3
"""Compose clean prep, signed phase and star X-string gate gadgets."""
import cmath
import hashlib
import importlib.util
import json
import math
from pathlib import Path
GAMMA=.173;BETA=.291;TOL=1e-10
def load_prep():
    p=Path(__file__).resolve().with_name("qgr_exp00_clean_parity_prep.py")
    spec=importlib.util.spec_from_file_location("prep_fixture",p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def require(ok,msg):
    if not ok:raise ValueError(msg)
def add(s,k,a):s[k]=s.get(k,0j)+a
def execute(gates):
    state={0:1+0j}
    for op,q,arg in gates:
        out={}
        for i,a in state.items():
            if op=="h":
                add(out,i&~(1<<q),a/math.sqrt(2));add(out,i|(1<<q),(-a if i&(1<<q) else a)/math.sqrt(2))
            elif op=="cx":add(out,i^(1<<arg) if i&(1<<q) else i,a)
            elif op=="rz":add(out,i,a*cmath.exp((.5j if i&(1<<q) else -.5j)*arg))
            else:raise ValueError(op)
        state={i:a for i,a in out.items() if a!=0}
    return state
def build(prep,n,edges,w):
    vertices,compute,uncompute=prep.schedule(n,edges);q=len(vertices)
    p=[("h",i,0) for i in range(q)]+[("cx",c,t) for c,t in compute+uncompute]
    phase=[("rz",q+i,GAMMA*value) for i,value in enumerate(w) if value]
    mixer=[];defect=None
    for v in range(n):
        star=[q+i for i,e in enumerate(edges) if v in e]
        require(star,"isolated vertex not in frozen scope")
        mixer.extend(("h",i,0) for i in star)
        chain=[("cx",a,b) for a,b in zip(star[:-1],star[1:])]
        mixer.extend(chain);mixer.append(("rz",star[-1],2*BETA))
        if chain and defect is None:defect=len(p)+len(phase)+len(mixer)
        mixer.extend(reversed(chain));mixer.extend(("h",i,0) for i in star)
    return q,p,phase,mixer,defect
def packet(prep,raw):
    rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        edges=[tuple(e) for e in g["edges"]];n=g["vertex_count"];w=g["weights"]
        q,p,phase,mixer,defect=build(prep,n,edges,w);gates=p+phase+mixer
        mapping=[];logical=[]
        for i in range(1<<n):
            z=[((i>>a)^(i>>b))&1 for a,b in edges]
            mapping.append(sum(x<<k for k,x in enumerate(z)))
            logical.append(cmath.exp(1j*GAMMA*sum(a*b for a,b in zip(w,z)))/math.sqrt(1<<n))
        feasible=set(mapping);mult=len(mapping)//len(feasible)
        for v in range(n):logical=[math.cos(BETA)*a-1j*math.sin(BETA)*logical[i^(1<<v)] for i,a in enumerate(logical)]
        reference={}
        for i,z in enumerate(mapping):add(reference,z<<q,logical[i]/math.sqrt(mult))
        shift=cmath.exp(1j*GAMMA*sum(w)/2)
        actual={i:v*shift for i,v in execute(gates).items()}
        err=max(abs(actual.get(i,0)-reference.get(i,0)) for i in actual.keys()|reference.keys())
        require(err<TOL and abs(sum(abs(v)**2 for v in actual.values())-1)<TOL,"composed amplitude")
        require(sum(abs(v)**2 for i,v in actual.items() if (i&((1<<q)-1)) or (i>>q) not in feasible)<TOL,"dirty scratch or infeasible")
        require(defect is not None,"no negative marker")
        bad={i:v*shift for i,v in execute(gates[:defect]+gates[defect+1:]).items()}
        require(max(abs(bad.get(i,0)-reference.get(i,0)) for i in bad.keys()|reference.keys())>TOL,"missing inverse fault")
        rows.append({"id":g["id"],"split":g["split"],"logical_scratch_width":q,"edge_width":len(edges),
            "logical_phase_mixer_gate_counts":{k:sum(a[0]==k for a in phase+mixer) for k in ("h","rz","cx")},
            "logical_prep_gate_counts":{k:sum(a[0]==k for a in p) for k in ("h","cx")},
            "max_amplitude_discrepancy":err,"native_gate_count":None,"physical_qubits":None})
    return {"evidence_class":"ABSTRACT_COMPOSED_STAR_PREP_PHASE_MIXER_CONTROL",
        "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"cases":rows,
        "missing_inverse_defects_detected":len(rows),"test_split_touched":False,"sdk_runs":0,"qpu_runs":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet(load_prep(),(root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
