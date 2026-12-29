#!/usr/bin/env python3
"""Exact clean-ancilla X/Z/CCX decomposition, not native hardware."""
import importlib.util
import json
from pathlib import Path
def load_select():
    p=Path(__file__).resolve().with_name("qgr_exp05_reversible_select.py")
    s=importlib.util.spec_from_file_location("select_fixture",p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def require(ok,msg):
    if not ok:raise ValueError(msg)
def chain(controls,anc):
    return [("ccx",controls[0],controls[1],anc[0])]+[
        ("ccx",anc[i-1],controls[i+1],anc[i]) for i in range(1,len(anc))]
def decompose(ops,m):
    gates=[]; originals=m+3; maximum=0
    for kind,label,bit,pattern in ops:
        ctl=list(range(m,m+3))
        zeros=[m+i for i in range(3) if not (label>>i)&1]
        if kind=="x":
            ctl+=list(range(bit)); target=bit
        elif pattern is not None:
            ctl+=list(range(m)); zeros += [i for i in range(m) if not (pattern>>i)&1]
        count=len(ctl)-(2 if kind=="x" else 1);maximum=max(maximum,count)
        anc=list(range(originals,originals+count))
        pre=[("x",i) for i in zeros]; steps=chain(ctl,anc)
        mid=("ccx",anc[-1],ctl[-1],target) if kind=="x" else ("z",anc[-1])
        gates+=pre+steps+[mid]+list(reversed(steps))+list(reversed(pre))
    return gates,maximum
def run(gates,state,sign=1):
    for g in gates:
        if g[0]=="x":state^=1<<g[1]
        elif g[0]=="z":
            if state>>g[1]&1:sign=-sign
        elif state>>g[1]&1 and state>>g[2]&1:state^=1<<g[3]
    return state,sign
def packet(mod):
    rows=[]
    for n in mod.SIZES:
        m=n.bit_length()-1; gates,anc=decompose(mod.operations(n),m)
        for q in range(8):
            for j in range(n):
                initial=(q<<m)|j; result,sign=run(gates,initial)
                oq,oj,os=mod.direct(n,q,j)
                require((result,sign)==((oq<<m)|oj,os),"basis/clean ancilla mismatch")
                require(run(reversed(gates),result,sign)==(initial,1),"inverse mismatch")
        first,_=decompose([mod.operations(n)[0]],m)
        z=next(i for i,g in enumerate(first) if g[0]=="z")
        bad=first[:z+1]+first[z+2:]
        require(run(bad,4<<m)[0]>>(m+3)!=0,"missing uncompute not detected")
        counts={x:sum(g[0]==x for g in gates) for x in ("x","z","ccx")}
        rows.append({"N":n,"basis_inputs":8*n,"inverse_checks":8*n,"clean_ancilla_workspace":anc,
                     "logical_X_Z_CCX_counts":counts,"explicit_abstract_op_count":len(gates),
                     "native_gate_count":None,"physical_qubits":None,"routing":None,"depth":None})
    return {"evidence_class":"EXACT_CLEAN_ANCILLA_LOGICAL_X_Z_CCX_DECOMPOSITION",
        "rows":rows,"basis_inputs":sum(r["basis_inputs"] for r in rows),
        "inverse_checks":sum(r["inverse_checks"] for r in rows),"negative_controls_detected":len(rows),
        "native_sdk_runs":0,"qpu_runs":0,"energy":None,"cost":None}
if __name__=="__main__":print(json.dumps(packet(load_select()),indent=2))
