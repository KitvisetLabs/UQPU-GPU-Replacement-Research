#!/usr/bin/env python3
"""Same exact selected receipt cannot prove unselected full-vector correctness."""
import json,hashlib
from fractions import Fraction as F
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
from qgr_exp05_two_pass_observed_pin_replication import ARCHIVE,load,digest
from qgr_exp05_batched_reference_receipt import bytes_output
from qgr_exp05_packed_reference_codec import STRICT
def packet():
    n=2048;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    w=codec(b,64,56,64);q=decode(w,n,64,56,64);exact=green(b);encoded=green(q)
    good=list(map(float,encoded));changed=good.copy();changed[1]+=0.01
    rows=[];pins=load(ARCHIVE.read_bytes());assert pins
    for count,pin in pins.items():
        idx=[i*n//count for i in range(count)];assert 1 not in idx
        cert=[abs(encoded[i]-exact[i])+abs(F.from_float(good[i])-encoded[i])<=STRICT for i in idx]
        a=bytes_output(([good[i] for i in idx],cert));c=bytes_output(([changed[i] for i in idx],cert))
        assert a==c and digest(a)==pin["output_sha256"] and digest(w)==pin["wire_sha256"]
        results=[]
        for kind,v in (("complete-good",good),("unselected-corrupt",changed)):
            vf=list(map(F.from_float,v));res=inf(sub(apply(vf),b));err=inf(sub(vf,exact))
            results.append(dict(kind=kind,full_residual_inf=float(res),full_forward_inf=float(err),canonical_residual_1e3_pass=res<=F(1,1000),separate_forward_1e12_pass=err<=STRICT))
        assert results[0]["canonical_residual_1e3_pass"] and not results[1]["canonical_residual_1e3_pass"]
        rows.append(dict(selected=count,selected_output_sha256=digest(a),same_selected_receipt=True,unselected_index_corrupted=1,full_vector_controls=results))
    return dict(evidence_class="ACTUAL_HOST_SELECTED_ONLY_FULL_VECTOR_FALSIFIER",rows=rows,strict_inverse_gate_relaxed=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
