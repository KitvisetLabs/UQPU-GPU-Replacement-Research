#!/usr/bin/env python3
"""Construct and verify reversible abstract SELECT circuit, no native SDK."""
import json
import importlib.util
from pathlib import Path
SIZES=(16,32,64,128,256,512,1024)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def operations(n,wrong_direction_order=False,wrong_wrap=False):
    m=n.bit_length()-1; out=[]
    for q in (4,5,6,7):
        out.append(("phase",q,None,None))
        if q in (6,7):
            wrap=n-1 if q==6 else 0
            out.append(("phase",q,None,(wrap^1) if wrong_wrap else wrap))
        bits=list(range(m-1,-1,-1))
        if (q in (5,7))^wrong_direction_order:bits.reverse()
        out.extend(("x",q,k,(1<<k)-1) for k in bits)
    return out
def run(ops,q,j,sign=1):
    for kind,label,bit,pattern in ops:
        if q!=label:continue
        if kind=="phase":
            if pattern is None or j==pattern:sign=-sign
        elif j&pattern==pattern:j^=1<<bit
    return q,j,sign
def direct(n,q,j):
    if q<4:return q,j,1
    step=1 if q in (4,6) else -1
    raw=j+step
    return q,raw%n,1 if q in (6,7) and not 0<=raw<n else -1
def load_ideal():
    p=Path(__file__).resolve().with_name("qgr_exp05_ideal_prep_select.py")
    s=importlib.util.spec_from_file_location("ideal_fixture",p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def composed_block(ideal,n,j,ops):
    state=ideal.prepare({(0,j):(ideal.F(1),ideal.F(0))})
    new={}
    for (q,k),v in state.items():
        label,index,sign=run(ops,q,k)
        ideal.add(new,(label,index),v,sign)
    out=ideal.prepare(new,True)
    require(ideal.norm(out)==(1,0),"composed block norm")
    return {k:v for (q,k),v in out.items() if q==0}
def packet(ideal):
    rows=[]
    for n in SIZES:
        ops=operations(n); m=n.bit_length()-1
        for q in range(8):
            for j in range(n):
                out=run(ops,q,j)
                require(out==direct(n,q,j),"signed SELECT basis mismatch")
                require(run(reversed(ops),*out)==(q,j,1),"inverse mismatch")
        for j in range(n):require(composed_block(ideal,n,j,ops)==ideal.ref(n,j),"synthesized block mismatch")
        require(run(operations(n,wrong_direction_order=True),4,0)!=direct(n,4,0),"wrong increment order not detected")
        require(run(operations(n,wrong_wrap=True),6,n-1)!=direct(n,6,n-1),"wrong wrap not detected")
        rows.append({"N":n,"basis_inputs":8*n,"inverse_checks":8*n,"composed_block_columns":n,
            "abstract_label_conditioned_x":4*m,"abstract_all_branch_phase":4,
            "abstract_wrap_phase":2,"abstract_operation_count":len(ops),
            "maximum_condition_bits_on_abstract_wrap_phase":3+m,
            "native_gates":None,"routing":None,"depth":None,"physical_qubits":None})
    return {"evidence_class":"EXACT_REVERSIBLE_ABSTRACT_SELECT_SYNTHESIS",
            "rows":rows,"basis_inputs":sum(x["basis_inputs"] for x in rows),
            "inverse_checks":sum(x["inverse_checks"] for x in rows),"composed_block_columns":sum(x["composed_block_columns"] for x in rows),
            "negative_controls_detected":2*len(rows),"qpu_runs":0,"native_sdk_runs":0,
            "timing":None,"energy":None,"cost":None}
if __name__=="__main__":
    print(json.dumps(packet(load_ideal()),indent=2))
