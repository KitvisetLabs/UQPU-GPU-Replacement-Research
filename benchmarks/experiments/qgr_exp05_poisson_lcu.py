#!/usr/bin/env python3
"""EXP05 exact algebra only: LCU signed-permutation identity, no circuit."""
import json
from fractions import Fraction as F
SIZES=(16,32,64,128,256,512,1024)
def require(x,msg):
    if not x: raise ValueError(msg)
def shift(n,j,direction,anti):
    raw=j+direction
    return raw%n, -1 if anti and not 0<=raw<n else 1
def column(n,j,anti=True,weight=F(-1,8)):
    out={j:F(1,2)}
    for direction in (-1,1):
        for twist in (False,anti):
            row,sign=shift(n,j,direction,twist)
            out[row]=out.get(row,F(0))+weight*sign
    return {k:v for k,v in out.items() if v}
def reference(n,j):
    return {k:(F(1,2) if k==j else F(-1,4)) for k in range(max(0,j-1),min(n,j+2))}
def packet():
    cases=[]
    for n in SIZES:
        for direction in (-1,1):
            for anti in (False,True):
                edges=[shift(n,j,direction,anti) for j in range(n)]
                require(len({r for r,_ in edges})==n and all(s in (-1,1) for _,s in edges),"signed permutation")
        for j in range(n):
            require(column(n,j)==reference(n,j),"A/4 column mismatch")
        require(column(n,0,False)!=reference(n,0),"periodic wrap defect undetected")
        require(column(n,n-1,True,F(-1,4))!=reference(n,n-1),"weight defect undetected")
        cases.append({"N":n,"columns_checked":n,"signed_permutations_verified":4,"lcu_terms":5,
          "algebraic_normalization_alpha":4,"coefficient_l1":str(F(1,2)+4*F(1,8)),
          "index_bits":n.bit_length()-1,"term_label_bits_for_five_labels":3,
          "actual_logical_qubits":None,"oracle_construction_cost":None,"qsvt_degree":None,
          "gate_count":None,"depth":None,"physical_qubits":None})
    return {"evidence_class":"EXACT_ALGEBRAIC_LCU_IDENTITY_ONLY",
            "cases":cases,"columns_checked":sum(x["columns_checked"] for x in cases),
            "negative_controls_detected":2*len(cases),"new_qpu_runs":0,"new_simulations":0}
if __name__=="__main__":
    print(json.dumps(packet(),indent=2))
