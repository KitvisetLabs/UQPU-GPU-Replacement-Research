#!/usr/bin/env python3
"""Same archive-induced graph, explicit placement sensitivity, no native target."""
import hashlib,json
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.quantum_info import Statevector
from qiskit.transpiler import CouplingMap
import qgr_exp00_archived_cz_topology as archive
import qgr_exp00_synthetic_basis_control as prior
def require(ok,msg):
    if not ok:raise ValueError(msg)
def validate_layout(layout,w):
    require(sorted(layout)==list(range(w)),"layout must be permutation")
def compare(qc,w,edges,layout):
    validate_layout(layout,w)
    padded=QuantumCircuit(w);padded.compose(qc,qubits=list(range(qc.num_qubits)),inplace=True)
    out=transpile(padded,basis_gates=archive.BASIS,coupling_map=CouplingMap(sorted(edges)),initial_layout=layout,
                  optimization_level=0,seed_transpiler=42)
    require(out.num_qubits==w and set(out.count_ops())<=set(archive.BASIS) and archive.legal(out,edges),"basis/topology")
    expected=Statevector.from_instruction(padded);actual=Statevector.from_circuit(out)
    require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"layout-aware equivalence")
    require(sum(abs(v)**2 for v in actual.data[1<<qc.num_qubits:])<1e-18,"dirty padding")
    return {"cz":int(out.count_ops().get("cz",0)),"depth":out.depth(),"final_index_layout":out.layout.final_index_layout()}
def packet(raw,snapshot):
    require(qiskit.__version__=="2.5.2","SDK")
    try:validate_layout([0,0,2],3)
    except ValueError:pass
    else:raise AssertionError("duplicate layout accepted")
    edges=archive.graph(snapshot);rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        o,s=prior.ordinary(g),prior.star_circuit(g);w=max(o.num_qubits,s.num_qubits)
        nodes,local=archive.subset(edges,w)
        result={"id":g["id"],"split":g["split"],"snapshot_node_ids":nodes,"placements":{}}
        for label,layout in (("identity",list(range(w))),("reverse",list(range(w-1,-1,-1))),("rotate_one",list(range(1,w))+[0])):
            result["placements"][label]={"initial_layout":layout,"ordinary":compare(o,w,local,layout),"star":compare(s,w,local,layout)}
        rows.append(result)
    return {"evidence_class":"PINNED_SDK_ARCHIVED_SUBSET_PLACEMENT_SENSITIVITY","qiskit_version":qiskit.__version__,
            "snapshot_sha256":hashlib.sha256(snapshot.encode()).hexdigest(),"manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),
            "rows":rows,"equivalence_padding_checks":6*len(rows),"duplicate_layout_rejected_by_local_contract":True,
            "provider_jobs":0,"qpu_runs":0,"physical_target":None,"test_split_touched":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text(),
        (root/"benchmarks/results/cycle008-delta15-er6-qsvt-target-snapshot-identity.json").read_text()),indent=2))
