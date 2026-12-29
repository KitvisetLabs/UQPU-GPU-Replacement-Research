#!/usr/bin/env python3
"""Pinned SDK synthetic all-to-all gate basis, not hardware backend."""
import json
import hashlib
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.quantum_info import Statevector
from uqpu.parity_encoding import build_parity_encoding
from uqpu.parity_qaoa import parity_qaoa_objective,parity_qaoa_program
import qgr_exp00_clean_parity_prep as prep
import qgr_exp00_composed_star_gadgets as star
GAMMA=.173;BETA=.291;BASIS=["rz","sx","x","cx"]
def require(ok,msg):
    if not ok:raise ValueError(msg)
def ordinary(g):
    edges=[tuple(e) for e in g["edges"]];enc=build_parity_encoding(g["vertex_count"],edges)
    costs=[-float(w) for w in g["weights"]]
    obj=parity_qaoa_objective(enc,costs,penalty_weight=2*sum(map(abs,costs))+1)
    p=parity_qaoa_program(obj,[GAMMA],[BETA]);qc=QuantumCircuit(p.qubits)
    for ins in p.instructions:
        if ins.op=="measure_all":continue
        if ins.op=="h":qc.h(ins.targets[0])
        elif ins.op=="rx":qc.rx(ins.params[0],ins.targets[0])
        elif ins.op=="rz":qc.rz(ins.params[0],ins.targets[0])
        elif ins.op=="cx":qc.cx(ins.controls[0],ins.targets[0])
        else:raise ValueError(ins.op)
    return qc
def star_circuit(g):
    edges=[tuple(e) for e in g["edges"]];q,p,phase,mixer,_=star.build(prep,g["vertex_count"],edges,g["weights"])
    qc=QuantumCircuit(q+len(edges))
    for op,j,arg in p+phase+mixer:
        if op=="h":qc.h(j)
        elif op=="cx":qc.cx(j,arg)
        elif op=="rz":qc.rz(arg,j)
        else:raise ValueError(op)
    return qc
def check(qc):
    result=transpile(qc,basis_gates=BASIS,optimization_level=0,seed_transpiler=42)
    require(result.num_qubits==qc.num_qubits and set(result.count_ops())<=set(BASIS),"basis/width")
    expected=Statevector.from_instruction(qc);actual=Statevector.from_instruction(result)
    require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"state equivalence")
    bad=result.copy();idx=next(i for i,inst in enumerate(bad.data) if inst.operation.name=="sx")
    bad.data.pop(idx)
    require(not actual.equiv(Statevector.from_instruction(bad),rtol=1e-10,atol=1e-10),"missing sx defect")
    return {"width":result.num_qubits,"synthetic_basis_counts":{str(k):int(v) for k,v in result.count_ops().items()},
            "synthetic_unrouted_depth":result.depth()}
def packet(raw):
    require(qiskit.__version__=="2.5.2","SDK version")
    rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        rows.append({"id":g["id"],"split":g["split"],"ordinary":check(ordinary(g)),"star":check(star_circuit(g))})
    return {"evidence_class":"PINNED_SDK_SYNTHETIC_ALL_TO_ALL_BASIS_CONTROL_ONLY",
       "qiskit_version":qiskit.__version__,"basis":BASIS,"optimization_level":0,"coupling_map":None,
       "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"rows":rows,"missing_sx_defects_detected":2*len(rows),
       "test_split_touched":False,"provider_jobs":0,"qpu_runs":0,"physical_native_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
