#!/usr/bin/env python3
"""Toy ordered arithmetic digest: value equality does not bind index provenance."""
import hashlib,struct,json
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def pin(b):return hashlib.sha256(b).hexdigest()
def packet():
    c=[2,2,5,5,5,5,5];ordered=[2,3,4,5,6,0,1]
    swap=[3,2,4,5,6,0,1];dup=[2,2,4,5,6,0,1]
    def digest(idx,bind_index):
        h=hashlib.sha256()
        for i in idx:h.update(struct.pack("<HH",i,c[i]) if bind_index else struct.pack("<H",c[i]))
        return h.hexdigest()
    expected=digest(ordered,True);value_expected=digest(ordered,False)
    rows=[]
    for label,idx in (("original",ordered),("equal_value_swap",swap),("equal_value_duplicate",dup)):
        res=incremental((F(c[i]) for i in idx),3);assert F(*res[0])==2
        rows.append(dict(case=label,arithmetic_total=str(F(*res[0])),value_digest_matches=digest(idx,False)==value_expected,index_value_digest_matches=digest(idx,True)==expected,coverage_exact=sorted(idx)==list(range(len(c)))))
    assert all(r["value_digest_matches"] for r in rows)
    assert [r["index_value_digest_matches"] for r in rows]==[True,False,False]
    assert [r["coverage_exact"] for r in rows]==[True,True,False]
    return dict(evidence_class="ACTUAL_HOST_ORDERED_INDEX_VALUE_SCOPE",rows=rows,operator_bytes=14,value_transcript_bytes=14,index_value_transcript_bytes=28,expected_digest_independent_fixture_only=True,preparation_cost_not_bounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
