#!/usr/bin/env python3
"""Ideal dense SELECT block multiplication, independent vs reused labels; no synthesis."""
import json,numpy as np,qiskit
from qiskit import QuantumCircuit
from qiskit.circuit.library import UnitaryGate
from qiskit.quantum_info import Statevector
import qgr_exp05_clean_ancilla_select as clean
import qgr_exp05_ideal_prep_select as exact
import qgr_exp05_pinned_sdk_block as sdk
def require(ok,msg):
    if not ok:raise ValueError(msg)
def packet():
    require(qiskit.__version__=="2.5.2","SDK")
    mod=clean.load_select();n=16;m=4;d=m+3
    mat=np.zeros((8*n,8*n),complex)
    for label in range(8):
        for j in range(n):
            oq,oj,sign=mod.direct(n,label,j)
            mat[(oq<<m)|oj,(label<<m)|j]=sign
    require(np.max(np.abs(mat.conj().T@mat-np.eye(8*n)))<1e-15,"SELECT unitary")
    p=sdk.prep(d,m);s=QuantumCircuit(d);s.append(UnitaryGate(mat),range(d));u=sdk.compose(p,s)
    shared=u.compose(u)
    separate=QuantumCircuit(m+6)
    separate.compose(u,qubits=list(range(d)),inplace=True)
    separate.compose(u,qubits=list(range(m))+list(range(m+3,m+6)),inplace=True)
    b=np.zeros((n,n),complex)
    for j in range(n):
        for k,(a,beta) in exact.ref(n,j).items():b[k,j]=float(a)+float(beta)*np.sqrt(2)
    want=b@b;rows=[]
    for j in range(n):
        a=Statevector.from_int(j,2**shared.num_qubits).evolve(shared).data[:n]
        c=Statevector.from_int(j,2**separate.num_qubits).evolve(separate).data[:n]
        ea=float(np.max(np.abs(a-want[:,j])));ec=float(np.max(np.abs(c-want[:,j])))
        require(ec<1e-10 and ea>1e-4,"separate product or reused label defect")
        rows.append({"column":j,"independent_labels_error":ec,"shared_label_error":ea})
    return {"evidence_class":"PINNED_SDK_IDEAL_DENSE_SELECT_BLOCK_PRODUCT","qiskit_version":qiskit.__version__,
            "N":n,"rows":rows,"independent_label_columns":len(rows),"shared_label_defect_columns":len(rows),
            "independent_label_logical_width":m+6,"shared_label_logical_width":d,
            "physical_gate_synthesis":False,"qsvt_phase_sequence":None,"provider_jobs":0,"qpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
