#!/usr/bin/env python3
"""Toy transcript digest versus declared arithmetic task scope."""
import json,hashlib,struct
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def pin(b):return hashlib.sha256(b).digest()
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1]
    op=struct.pack("<7H",*c);trans=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])))
    taskA=pin(b"toy-rhs-A");taskB=pin(b"toy-rhs-B")
    def capsule(task,domain,wire):
        return pin(struct.pack("<4s32s32sI",domain,pin(op),task,len(wire))+wire)
    raw=pin(trans);expected=capsule(taskA,b"QIT1",trans)
    rows=[]
    for label,task,domain,wire in (("A",taskA,b"QIT1",trans),("B",taskB,b"QIT1",trans),("other_domain",taskA,b"QIT2",trans),("trailing",taskA,b"QIT1",trans+b"x")):
        rows.append(dict(case=label,unscoped_digest=pin(wire)==raw,scoped_digest=capsule(task,domain,wire)==expected))
    assert [r["unscoped_digest"] for r in rows]==[True,True,True,False]
    assert [r["scoped_digest"] for r in rows]==[True,False,False,False]
    result=incremental((F(c[i]) for i in idx),3);assert F(*result[0])==2
    return dict(evidence_class="ACTUAL_HOST_ORDERED_TRANSCRIPT_TASK_SCOPE",rows=rows,operator_bytes=len(op),transcript_bytes=len(trans),scope_header_bytes=struct.calcsize("<4s32s32sI"),exact_resistance_total=str(F(*result[0])),operator_only_reuse_still_valid_for_T=True,task_identity_not_proof_of_candidate_quality=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
