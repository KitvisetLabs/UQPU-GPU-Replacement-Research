#!/usr/bin/env python3
"""Provider-neutral one-layer phase/mixer cross-check (train+validation only)."""
import cmath
import hashlib
import json
import math
from pathlib import Path
from uqpu.parity_encoding import build_parity_encoding
from uqpu.parity_qaoa import parity_qaoa_objective,parity_qaoa_program
GAMMA=.173; BETA=.291; TOL=1e-10
def require(x,msg):
    if not x:raise ValueError(msg)
def pairs(state,q,a,b,c,d):
    for i in range(len(state)):
        if i&(1<<q):continue
        j=i|(1<<q);x,y=state[i],state[j]
        state[i]=a*x+b*y;state[j]=c*x+d*y
def circuit(program,defect=False):
    s=[0j]*(1<<program.qubits);s[0]=1+0j;flipped=False
    for ins in program.instructions:
        if ins.op=="measure_all":continue
        q=ins.targets[0]
        if ins.op=="h":
            v=1/math.sqrt(2);pairs(s,q,v,v,v,-v)
        elif ins.op=="rz":
            theta=ins.params[0]
            if defect and not flipped:theta=-theta;flipped=True
            for i in range(len(s)):s[i]*=cmath.exp((.5j if i&(1<<q) else -.5j)*theta)
        elif ins.op=="cx":
            for i in range(len(s)):
                if i&(1<<ins.controls[0]) and not i&(1<<q):
                    j=i|(1<<q);s[i],s[j]=s[j],s[i]
        elif ins.op=="rx":
            c=math.cos(ins.params[0]/2);v=-1j*math.sin(ins.params[0]/2);pairs(s,q,c,v,v,c)
        else:raise ValueError(ins.op)
    return s
def packet(raw):
    manifest=json.loads(raw);rows=[]
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        edges=[tuple(e) for e in g["edges"]];enc=build_parity_encoding(g["vertex_count"],edges)
        costs=[-w for w in g["weights"]];penalty=2*sum(map(abs,costs))+1
        obj=parity_qaoa_objective(enc,costs,penalty_weight=penalty)
        p=parity_qaoa_program(obj,[GAMMA],[BETA]);n=p.qubits
        def bits(i):return tuple((i>>q)&1 for q in range(n))
        eb=[];bad=[]
        for i in range(1<<n):
            z=bits(i);v=sum(sum(z[q] for q in cy)%2 for cy in enc.cycle_constraints)
            energy=sum(c*zq for c,zq in zip(costs,z))+penalty*v
            require(abs(energy-obj.energy(z))<TOL,"energy mismatch")
            eb.append(energy);bad.append(v>0)
        # Independent reference: diagonal evolution of explicit energies,
        # then direct per-index product mixer (not portable instruction loop).
        ideal=[cmath.exp(-1j*GAMMA*e)/math.sqrt(1<<n) for e in eb]
        for q in range(n):
            ideal=[math.cos(BETA)*ideal[i]-1j*math.sin(BETA)*ideal[i^(1<<q)] for i in range(len(ideal))]
        phase=cmath.exp(-1j*GAMMA*obj.offset)
        out=[x*phase for x in circuit(p)]
        err=max(abs(a-b) for a,b in zip(ideal,out))
        norm=sum(abs(v)**2 for v in out);require(err<TOL and abs(norm-1)<TOL,"amplitude/norm")
        expected=sum(abs(v)**2*e for v,e in zip(ideal,eb));actual=sum(abs(v)**2*e for v,e in zip(out,eb))
        require(abs(expected-actual)<TOL,"expectation")
        defect=[x*phase for x in circuit(p,True)]
        require(max(abs(a-b) for a,b in zip(ideal,defect))>TOL,"wrong RZ sign not detected")
        rows.append({"id":g["id"],"split":g["split"],"edge_register_width":n,"basis_states":1<<n,
             "max_amplitude_abs_difference":err,"energy_expectation":actual,
             "infeasible_probability_diagnostic":sum(abs(v)**2 for v,b in zip(out,bad) if b)})
    return {"evidence_class":"SDK_FREE_PORTABLE_QAOA_ABSTRACT_STATEVECTOR_CONTROL",
            "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"angles_fixed_not_optimized":[GAMMA,BETA],
            "cases":rows,"test_split_touched":False,"negative_controls_detected":len(rows),
            "qpu_runs":0,"sdk_runs":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
