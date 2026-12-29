#!/usr/bin/env python3
"""Static bidirectional synthetic line, not actual calibrated hardware."""
import hashlib,json
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.transpiler import CouplingMap
from qiskit.quantum_info import Statevector
import qgr_exp00_synthetic_basis_control as prior
def require(ok,msg):
    if not ok:raise ValueError(msg)
def adjacent(qc):
    return all(abs(qc.find_bit(i.qubits[0]).index-qc.find_bit(i.qubits[1]).index)==1
               for i in qc.data if i.operation.name=="cx")
def check(qc):
    w=qc.num_qubits
    result=transpile(qc,basis_gates=prior.BASIS,coupling_map=CouplingMap.from_line(w,bidirectional=True),
                     initial_layout=list(range(w)),optimization_level=0,seed_transpiler=42)
    require(result.num_qubits==w and set(result.count_ops())<=set(prior.BASIS) and adjacent(result),"static basis/map")
    expected=Statevector.from_instruction(qc);actual=Statevector.from_circuit(result)
    require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"layout-aware ideal equivalence")
    bad=result.copy();idx=next(i for i,ins in enumerate(bad.data) if ins.operation.name=="sx")
    bad.data.pop(idx)
    require(not actual.equiv(Statevector.from_circuit(bad),rtol=1e-10,atol=1e-10),"missing sx defect")
    unrouted=transpile(qc,basis_gates=prior.BASIS,optimization_level=0,seed_transpiler=42)
    cn=lambda c:{str(k):int(v) for k,v in c.count_ops().items()}
    return {"width":w,"line_counts":cn(result),"line_depth":result.depth(),
            "unrouted_counts":cn(unrouted),"unrouted_depth":unrouted.depth(),
            "final_index_layout":result.layout.final_index_layout(),
            "raw_statevector_matches":bool(expected.equiv(Statevector.from_instruction(result),rtol=1e-10,atol=1e-10))}
def packet(raw):
    require(qiskit.__version__=="2.5.2","SDK version")
    bad=QuantumCircuit(3);bad.cx(0,2);require(not adjacent(bad),"nonadjacent CX defect")
    rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        rows.append({"id":g["id"],"split":g["split"],"ordinary":check(prior.ordinary(g)),
                     "star":check(prior.star_circuit(g))})
    return {"evidence_class":"PINNED_SDK_SYNTHETIC_STATIC_LINE_ROUTING_ONLY","qiskit_version":qiskit.__version__,
        "basis":prior.BASIS,"coupling":"bidirectional line of each circuit width; identity initial layout",
        "optimization_level":0,"seed_transpiler":42,"manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),
        "rows":rows,"layout_aware_equivalence_checks":2*len(rows),"missing_sx_defects_detected":2*len(rows),
        "nonadjacent_CX_defect_detected":True,"test_split_touched":False,"provider_jobs":0,"qpu_runs":0,
        "actual_target":None,"physical_native_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
