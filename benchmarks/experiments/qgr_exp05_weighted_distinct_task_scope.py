#!/usr/bin/env python3
"""Same weighted operator is not a reusable RHS/candidate quality receipt."""
import json,tempfile,hashlib
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_weighted_full_candidate_certificate import certify
from qgr_exp05_streamed_resistance_coordinate import pack,pin
from qgr_exp05_streamed_full_residual import encode,STRICT
from qgr_exp05_weighted_maximum_principle_boundary import weighted,apply,solve
def scope(cp,bp,zp,n):
    return {"operator_sha256":cp,"rhs_sha256":bp,"candidate_sha256":zp,"n":n,"scope":"positive-conductance-zero-reaction","residual_gate":"1/1000","forward_gate":"1/1000000000000"}
def receipt(s,r,e):
    return hashlib.sha256(json.dumps({"scope":s,"residual":str(r),"forward":str(e)},sort_keys=True,separators=(",",":")).encode()).hexdigest()
def packet():
    cv=list(map(F,[1,2,5,3,7,2,1]));n=6;diag,off,_=weighted(cv,[F(0)]*n,[F(0)]*n)
    xs=[[F(1,256)]*n,[F((-1)**i,256) for i in range(n)]]
    rhs=[apply(diag,off,x) for x in xs];assert all(solve(diag,off,b)[0]==x for b,x in zip(rhs,xs))
    cb=pack(b"WOP1",cv);bs=[pack(b"R161",b) for b in rhs];zs=[encode(list(map(float,x))) for x in xs]
    cp=pin(cb);bps=list(map(pin,bs));zps=list(map(pin,zs));rows=[];receipts=[]
    with tempfile.TemporaryDirectory() as tmp:
        c=Path(tmp)/"c";b=Path(tmp)/"b";z=Path(tmp)/"z";c.write_bytes(cb)
        for i,j in [(0,0),(1,1),(0,1),(1,0)]:
            b.write_bytes(bs[i]);z.write_bytes(zs[j]);s=scope(cp,bps[i],zps[j],n)
            got=certify(c,cp,b,bps[i],z,zps[j],n);assert got
            expected=max(abs(a-q) for a,q in zip(xs[i],xs[j]));assert got[1]==expected
            quality=got[0]<=F(1,1000) and got[1]<=STRICT;assert quality==(i==j)
            rec=receipt(s,got[0],got[1]);receipts.append(rec)
            if i!=j:assert certify(c,cp,b,bps[i],z,zps[i],n) is None
            rows.append(dict(rhs_case=i,candidate_case=j,scope=s,receipt_sha256=rec,exact_residual_inf=str(got[0]),exact_forward_inf=str(got[1]),joint_quality_pass=quality,all_read_bytes=got[3]["bytes"],wrong_candidate_expected_pin_denied=(i!=j)))
        assert len(set(receipts))==4
    return dict(evidence_class="ACTUAL_HOST_WEIGHTED_DISTINCT_TASK_SCOPE",rows=rows,same_operator_pin=True,all_task_receipts_distinct=True,receipt_is_fixture_not_external_authority=True,operator_precomputation_not_tested=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
