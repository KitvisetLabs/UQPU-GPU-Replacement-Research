#!/usr/bin/env python3
"""Bounded cubic ideal LCU block, not QSVT phase synthesis."""
import json,numpy as np,qiskit
from qiskit import QuantumCircuit
from qiskit.circuit.library import UnitaryGate
from qiskit.quantum_info import Statevector,Operator
import qgr_exp05_clean_ancilla_select as clean
import qgr_exp05_ideal_prep_select as exact
import qgr_exp05_pinned_sdk_block as sdk
def require(ok,msg):
    if not ok:raise ValueError(msg)
def block(n,m):
    mod=clean.load_select();d=m+3;mat=np.zeros((8*n,8*n),complex)
    for label in range(8):
        for j in range(n):
            oq,oj,sign=mod.direct(n,label,j);mat[(oq<<m)|oj,(label<<m)|j]=sign
    require(np.max(np.abs(mat.conj().T@mat-np.eye(8*n)))<1e-15,"SELECT unitary")
    s=QuantumCircuit(d);s.append(UnitaryGate(mat),range(d))
    return sdk.compose(sdk.prep(d,m),s)
def branch_controlled(u):
    # Control is the least-significant local bit; explicit ideal matrix.
    a=Operator(u).data;d=a.shape[0];c=np.zeros((2*d,2*d),complex)
    c[0::2,0::2]=np.eye(d);c[1::2,1::2]=a
    return UnitaryGate(c)
def circuit(u,m,sign=True):
    selector=m+9;q=QuantumCircuit(selector+1)
    q.ry(np.pi/3,selector) # amplitudes sqrt(3)/2 and 1/2
    q.compose(u,qubits=list(range(m+3)),inplace=True)
    cg=branch_controlled(u)
    for group in (1,2):
        q.append(cg,[selector]+list(range(m))+list(range(m+3*group,m+3*group+3)))
    if sign:q.z(selector)
    q.ry(-np.pi/3,selector)
    return q
def packet():
    require(qiskit.__version__=="2.5.2","SDK")
    n=16;m=4;u=block(n,m);good=circuit(u,m);bad=circuit(u,m,False)
    b=np.zeros((n,n),complex)
    for j in range(n):
        for k,(a,beta) in exact.ref(n,j).items():b[k,j]=float(a)+float(beta)*np.sqrt(2)
    wanted=(3*b-b@b@b)/4;unscaled=2*wanted;plus=(3*b+b@b@b)/4
    rows=[]
    for j in range(n):
        s=Statevector.from_int(j,2**good.num_qubits).evolve(good).data[:n]
        t=Statevector.from_int(j,2**bad.num_qubits).evolve(bad).data[:n]
        e=float(np.max(np.abs(s-wanted[:,j])));sign_error=float(np.max(np.abs(t-wanted[:,j])))
        scale_error=float(np.max(np.abs(s-unscaled[:,j])))
        require(e<1e-10 and np.max(np.abs(t-plus[:,j]))<1e-10 and sign_error>1e-4 and scale_error>1e-4,"LCU signs/scale")
        rows.append({"column":j,"projected_error":e,"missing_sign_error":sign_error,"unscaled_target_error":scale_error})
    return {"evidence_class":"PINNED_SDK_IDEAL_CUBIC_LCU_CONTROL_ONLY","qiskit_version":qiskit.__version__,
            "N":n,"rows":rows,"logical_ideal_width":good.num_qubits,"polynomial":"p(x)=(3x-x^3)/2",
            "implemented_block":"p(B)/2=(3B-B^3)/4","projected_columns":len(rows),
            "missing_sign_defects":len(rows),"unscaled_target_defects":len(rows),"dense_unitary_representation":True,
            "physical_gate_synthesis":False,"qsvt_phase_sequence":None,"provider_jobs":0,"qpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
