#!/usr/bin/env python3
"""Equal allocated synthetic width, line and ring topology sensitivity."""
import json,hashlib
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.transpiler import CouplingMap
from qiskit.quantum_info import Statevector
import qgr_exp00_synthetic_basis_control as prior
def require(ok,msg):
    if not ok:raise ValueError(msg)
def legal(qc,edges):
    return all(tuple(qc.find_bit(q).index for q in i.qubits) in edges
               for i in qc.data if i.operation.name=="cx")
def graph(w,ring):
    e={(i,i+1) for i in range(w-1)}
    if ring:e.add((w-1,0))
    return e|{(b,a) for a,b in e}
def compare(qc,w,ring):
    padded=QuantumCircuit(w);padded.compose(qc,qubits=list(range(qc.num_qubits)),inplace=True)
    edges=graph(w,ring)
    out=transpile(padded,basis_gates=prior.BASIS,coupling_map=CouplingMap(sorted(edges)),
                  initial_layout=list(range(w)),optimization_level=0,seed_transpiler=42)
    require(out.num_qubits==w and set(out.count_ops())<=set(prior.BASIS) and legal(out,edges),"basis/topology")
    expected=Statevector.from_instruction(padded);actual=Statevector.from_circuit(out)
    require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"layout-aware equivalence")
    # Padding qubits must remain clean after logical reordering.
    require(sum(abs(v)**2 for v in actual.data[1<<qc.num_qubits:])<1e-18,"dirty padded ancilla")
    return {"input_width":qc.num_qubits,"allocated_width":w,"counts":{str(k):int(v) for k,v in out.count_ops().items()},
            "depth":out.depth(),"final_index_layout":out.layout.final_index_layout()}
def packet(raw):
    require(qiskit.__version__=="2.5.2","SDK version")
    edge=QuantumCircuit(4);edge.cx(0,3)
    require(not legal(edge,graph(4,False)) and legal(edge,graph(4,True)),"topology-specific defect")
    rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        ordinary,star=prior.ordinary(g),prior.star_circuit(g);w=max(ordinary.num_qubits,star.num_qubits)
        result={"id":g["id"],"split":g["split"],"allocated_width":w}
        for label,ring in (("line",False),("ring",True)):
            result[label]={"ordinary":compare(ordinary,w,ring),"star":compare(star,w,ring)}
        rows.append(result)
    return {"evidence_class":"PINNED_SDK_EQUAL_WIDTH_SYNTHETIC_TOPOLOGY_ONLY","qiskit_version":qiskit.__version__,
            "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"rows":rows,
            "layout_equivalence_and_padding_controls":4*len(rows),"topology_specific_negative":True,
            "physical_target":None,"provider_jobs":0,"qpu_runs":0,"test_split_touched":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
