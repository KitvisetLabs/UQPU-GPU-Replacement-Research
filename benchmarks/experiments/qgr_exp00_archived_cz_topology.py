#!/usr/bin/env python3
"""Archived FakeKingston topology subset plus abstract CZ basis; no live backend."""
import hashlib,json
from collections import deque
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.quantum_info import Statevector
from qiskit.transpiler import CouplingMap
import qgr_exp00_synthetic_basis_control as prior
BASIS=["rz","sx","x","cz"]
def require(ok,msg):
    if not ok:raise ValueError(msg)
def graph(raw):
    a=json.loads(raw);t=a["target"];edges={tuple(e) for e in t["coupling_edges"]}
    require(a["evidence_class"]=="CALIBRATION_SNAPSHOT_IDENTITY_ONLY" and t["class"]=="FakeKingston"
            and t["num_qubits"]==156 and len(edges)==352 and set(BASIS)<=set(t["operation_names"]),"archive identity")
    require(all(a!=b and 0<=a<156 and 0<=b<156 and (b,a) in edges for a,b in edges),"archive edges")
    return edges
def subset(edges,w):
    q=deque([3]);seen={3};nodes=[]
    while q and len(nodes)<w:
        a=q.popleft();nodes.append(a)
        for b in sorted(b for x,b in edges if x==a):
            if b not in seen:seen.add(b);q.append(b)
    require(len(nodes)==w,"subset connectivity")
    mapping={p:i for i,p in enumerate(nodes)}
    local={(mapping[a],mapping[b]) for a,b in edges if a in mapping and b in mapping}
    return nodes,local
def legal(qc,edges):
    return all(tuple(qc.find_bit(q).index for q in i.qubits) in edges for i in qc.data if i.operation.name=="cz")
def compare(qc,w,edges):
    padded=QuantumCircuit(w);padded.compose(qc,qubits=list(range(qc.num_qubits)),inplace=True)
    out=transpile(padded,basis_gates=BASIS,coupling_map=CouplingMap(sorted(edges)),initial_layout=list(range(w)),
                  optimization_level=0,seed_transpiler=42)
    require(out.num_qubits==w and set(out.count_ops())<=set(BASIS) and legal(out,edges),"basis/topology")
    expected=Statevector.from_instruction(padded);actual=Statevector.from_circuit(out)
    require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"layout-aware equivalence")
    require(sum(abs(v)**2 for v in actual.data[1<<qc.num_qubits:])<1e-18,"dirty padding")
    bad=out.copy();idx=next(i for i,inst in enumerate(bad.data) if inst.operation.name=="sx");bad.data.pop(idx)
    require(not actual.equiv(Statevector.from_circuit(bad),rtol=1e-10,atol=1e-10),"missing SX")
    baseline=transpile(padded,basis_gates=BASIS,optimization_level=0,seed_transpiler=42)
    counts=lambda c:{k:int(v) for k,v in c.count_ops().items()}
    return {"input_width":qc.num_qubits,"routed_counts":counts(out),"routed_depth":out.depth(),
            "unrouted_counts":counts(baseline),"unrouted_depth":baseline.depth(),"final_index_layout":out.layout.final_index_layout()}
def packet(raw,archive):
    require(qiskit.__version__=="2.5.2","SDK")
    edges=graph(archive);rows=[]
    for g in json.loads(raw)["instances"]:
        if g["split"]=="test":continue
        o,s=prior.ordinary(g),prior.star_circuit(g);w=max(o.num_qubits,s.num_qubits)
        nodes,local=subset(edges,w)
        a,b=next((a,b) for a in range(w) for b in range(w) if a!=b and (a,b) not in local)
        bad=QuantumCircuit(w);bad.cz(a,b);require(not legal(bad,local),"forbidden edge")
        rows.append({"id":g["id"],"split":g["split"],"snapshot_node_ids":nodes,
                     "induced_directed_edges":sorted(local),"ordinary":compare(o,w,local),"star":compare(s,w,local)})
    return {"evidence_class":"PINNED_SDK_ARCHIVED_STATIC_CZ_SUBSET_ONLY","qiskit_version":qiskit.__version__,
            "archive_sha256":hashlib.sha256(archive.encode()).hexdigest(),"manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),
            "basis":BASIS,"start_snapshot_node":3,"rows":rows,"equivalence_padding_checks":2*len(rows),
            "missing_sx_defects":2*len(rows),"illegal_cz_defects":len(rows),"physical_target":None,
            "provider_jobs":0,"qpu_runs":0,"test_split_touched":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text(),
        (root/"benchmarks/results/cycle008-delta15-er6-qsvt-target-snapshot-identity.json").read_text()),indent=2))
