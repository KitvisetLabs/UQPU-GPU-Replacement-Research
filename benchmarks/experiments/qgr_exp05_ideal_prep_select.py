#!/usr/bin/env python3
"""Exact ideal PREP/SELECT block extraction for frozen EXP05.
Sparse amplitudes a+b sqrt(2); no SDK or native target."""
import json
from fractions import Fraction as F
SIZES=(16,32,64,128,256,512,1024)
ZERO=(F(0),F(0))
def require(x,msg):
    if not x:raise ValueError(msg)
def add(s,k,v,sign=1):
    a,b=s.get(k,ZERO); o=(a+sign*v[0],b+sign*v[1])
    if o==ZERO:s.pop(k,None)
    else:s[k]=o
def hadamard(s,bit,controlled=False):
    out={}
    for (label,j),(a,b) in s.items():
        if controlled and label&4:
            add(out,(label,j),(a,b));continue
        v=(b,a/2)
        add(out,(label&~(1<<bit),j),v)
        add(out,(label|(1<<bit),j),v,-1 if label&(1<<bit) else 1)
    return out
def prepare(s,inverse=False):
    seq=[(0,False),(1,False),(2,False),(0,True),(1,True)]
    for bit,cond in (reversed(seq) if inverse else seq):
        s=hadamard(s,bit,cond)
    return s
def select(s,n,wrong_wrap=False):
    out={}
    for (label,j),v in s.items():
        if label<4:
            add(out,(label,j),v);continue
        direction=1 if label in (4,6) else -1
        anti=label in (6,7) and not wrong_wrap
        raw=j+direction
        sign=1 if anti and not 0<=raw<n else -1
        add(out,(label,raw%n),v,sign)
    return out
def norm(s):
    return (sum(a*a+2*b*b for a,b in s.values()),sum(2*a*b for a,b in s.values()))
def block(n,j,wrong_wrap=False,omit_inverse=False):
    s=prepare({(0,j):(F(1),F(0))})
    require(norm(s)==(1,0),"PREP norm")
    require(set(q for q,_ in s)=={0,4,5,6,7},"PREP label support")
    require(s[(0,j)]==(0,F(1,2)) and all(s[(q,j)]==(0,F(1,4)) for q in (4,5,6,7)),"PREP exact weights")
    s=select(s,n,wrong_wrap)
    if not omit_inverse:s=prepare(s,True)
    require(norm(s)==(1,0),"unitary norm")
    return {k:v for (q,k),v in s.items() if q==0}
def ref(n,j):
    return {k:(F(1,2) if k==j else F(-1,4),F(0)) for k in range(max(0,j-1),min(n,j+2))}
def packet():
    cases=[]
    for n in SIZES:
        for j in range(n):require(block(n,j)==ref(n,j),"projected block mismatch")
        require(block(n,0,True)!=ref(n,0),"wrap defect not found")
        require(block(n,0,omit_inverse=True)!=ref(n,0),"omit inverse not found")
        cases.append({"N":n,"basis_columns":n,"label_register_bits":3,
            "index_register_bits":n.bit_length()-1,"abstract_controlled_operations_only":True})
    return {"evidence_class":"EXACT_IDEAL_ABSTRACT_PREP_SELECT_BLOCK_ONLY",
        "basis_columns":sum(x["basis_columns"] for x in cases),"negative_controls_detected":2*len(cases),
        "cases":cases,"physical_qubits":None,"native_gates":None,"routing":None,"energy":None,"cost":None,
        "qpu_runs":0,"sdk_runs":0,"performance_claim":False}
if __name__=="__main__":
    print(json.dumps(packet(),indent=2))
