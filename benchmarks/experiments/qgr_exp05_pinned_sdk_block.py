#!/usr/bin/env python3
"""Pinned Qiskit ideal PREP/SELECT/inverse block on bounded EXP05 columns."""
import json
import numpy as np
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.quantum_info import Statevector
import qgr_exp05_clean_ancilla_select as clean
import qgr_exp05_ideal_prep_select as exact
def require(ok,msg):
    if not ok:raise ValueError(msg)
def prep(width,m):
    q=QuantumCircuit(width)
    for i in range(3):q.h(m+i)
    q.x(m+2);q.ch(m+2,m);q.ch(m+2,m+1);q.x(m+2)
    return q
def select(width,gates):
    q=QuantumCircuit(width)
    for g in gates:
        if g[0]=="x":q.x(g[1])
        elif g[0]=="z":q.z(g[1])
        elif g[0]=="ccx":q.ccx(*g[1:])
        else:raise ValueError(g)
    return q
def compose(p,s,inverse=True):
    q=p.compose(s)
    return q.compose(p.inverse()) if inverse else q
def state(q,j):return Statevector.from_int(j,2**q.num_qubits).evolve(q)
def error(s,n,j):
    wanted=np.zeros(n,dtype=complex)
    for k,(a,b) in exact.ref(n,j).items():wanted[k]=float(a)+float(b)*np.sqrt(2)
    return float(np.max(np.abs(s.data[:n]-wanted)))
def packet():
    require(qiskit.__version__=="2.5.2","SDK")
    mod=clean.load_select();rows=[]
    for n,cols in ((16,list(range(16))),(32,[0,1,15,16,30,31])):
        m=n.bit_length()-1;gates,anc=clean.decompose(mod.operations(n),m);width=m+3+anc
        p=prep(width,m);s=select(width,gates);q=compose(p,s);maxerr=0.;maxdirty=0.
        for j in cols:
            v=state(q,j);err=error(v,n,j);dirty=float(np.sum(np.abs(v.data[1<<(m+3):])**2))
            require(err<1e-10 and dirty<1e-18,"block/scratch");maxerr=max(maxerr,err);maxdirty=max(maxdirty,dirty)
        bad=compose(p,s,False);require(error(state(bad,0),n,0)>1e-4,"missing inverse")
        first,_=clean.decompose([mod.operations(n)[0]],m);z=next(i for i,g in enumerate(first) if g[0]=="z")
        bad_select=select(width,first[:z+1]+first[z+2:]);v=state(bad_select,4<<m)
        require(float(np.sum(np.abs(v.data[1<<(m+3):])**2))>.99,"missing uncompute")
        tc=transpile(q,basis_gates=["rz","sx","x","cx"],optimization_level=0,seed_transpiler=42)
        require(tc.num_qubits==width and set(tc.count_ops())<={"rz","sx","x","cx"},"synthetic basis")
        require(state(q,0).equiv(state(tc,0),rtol=1e-10,atol=1e-10),"synthetic basis selected state")
        rows.append({"N":n,"columns":cols,"logical_width":width,"clean_ancillas":anc,"max_projected_error":maxerr,
                     "max_dirty_scratch_probability":maxdirty,"abstract_counts":{k:int(v) for k,v in q.count_ops().items()},
                     "synthetic_unrouted_basis_counts":{k:int(v) for k,v in tc.count_ops().items()},"synthetic_unrouted_depth":tc.depth()})
    return {"evidence_class":"PINNED_SDK_IDEAL_EXP05_BLOCK_CONTROL","qiskit_version":qiskit.__version__,
            "rows":rows,"projected_columns_checked":sum(len(x["columns"]) for x in rows),
            "negative_controls":2*len(rows),"selected_decomposition_equivalence":len(rows),
            "physical_target":None,"native_cost_claim":False,"qsvt_phase_sequence":None,"provider_jobs":0,"qpu_runs":0}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
