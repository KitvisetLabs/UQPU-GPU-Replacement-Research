#!/usr/bin/env python3
"""Pinned Qiskit statevector verification of composed train/val star gadgets."""
import hashlib
import json
import math
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import qgr_exp00_clean_parity_prep as prep
import qgr_exp00_composed_star_gadgets as star
def require(ok,msg):
    if not ok:raise ValueError(msg)
def sdk_state(gates,width):
    qc=QuantumCircuit(width)
    for op,q,arg in gates:
        if op=="h":qc.h(q)
        elif op=="cx":qc.cx(q,arg)
        elif op=="rz":qc.rz(arg,q)
        else:raise ValueError(op)
    return Statevector.from_instruction(qc)
def packet(raw):
    require(qiskit.__version__=="2.5.2","unexpected SDK version")
    rows=[]
    for item in json.loads(raw)["instances"]:
        if item["split"]=="test":continue
        edges=[tuple(e) for e in item["edges"]];n=item["vertex_count"];m=len(edges)
        q,p,phase,mixer,defect=star.build(prep,n,edges,item["weights"]);gates=p+phase+mixer
        width=q+m;state=sdk_state(gates,width);reference=star.execute(gates)
        err=max(abs(complex(a)-reference.get(i,0j)) for i,a in enumerate(state.data))
        require(err<1e-10,"Qiskit versus portable amplitude")
        probs=state.probabilities_dict();feasible=set()
        for i in range(1<<n):
            z=sum((((i>>u)^(i>>v))&1)<<k for k,(u,v) in enumerate(edges));feasible.add(z)
        bad=0.0
        for key,prob in probs.items():
            require(len(key)==width and set(key)<={"0","1"},"invalid SDK key")
            idx=int(key,2)
            require(abs(float(prob)-abs(state.data[idx])**2)<1e-10,"SDK key index mismatch")
            if idx&((1<<q)-1) or idx>>q not in feasible:bad+=float(prob)
        require(bad<1e-10 and abs(sum(probs.values())-1)<1e-10,"SDK feasible/scratch")
        # Actual asymmetric basis-state readout fixes rightmost qubit-0 ordering.
        b=QuantumCircuit(width);b.x(0)
        key=next(iter(Statevector.from_instruction(b).probabilities_dict()))
        require(key=="0"*(width-1)+"1" and int(key[::-1],2)!=1,"basis order control")
        bad_state=sdk_state(gates[:defect]+gates[defect+1:],width)
        require(max(abs(a-b) for a,b in zip(state.data,bad_state.data))>1e-10,"inverse gadget defect")
        rows.append({"id":item["id"],"split":item["split"],"logical_register_width":width,
             "amplitude_max_abs_error":err,"infeasible_or_dirty_probability":bad,
             "actual_sdk_probability_keys":len(probs),"qubit0_basis_key":key})
    return {"evidence_class":"PINNED_QISKIT_IDEAL_STATEVECTOR_CONTROL_ONLY","qiskit_version":qiskit.__version__,
        "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"cases":rows,
        "negative_controls_detected":2*len(rows),"test_split_touched":False,
        "qpu_runs":0,"provider_jobs":0,"physical_measurements":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
