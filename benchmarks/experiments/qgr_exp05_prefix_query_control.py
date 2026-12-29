#!/usr/bin/env python3
"""Exact prefix/suffix coordinate queries versus matched rows, setup included."""
import json
from fractions import Fraction as F
from qgr_exp05_multiquery_budget import manifest,checked,measure
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_authenticated_task_budget import tag
from qgr_exp05_scoped_scalar_envelope import row
def prepare(q):
    n=len(q);a=[F(0)];b=[F(0)]*(n+1)
    for i,v in enumerate(q):a.append(a[-1]+(i+1)*v)
    for i in range(n-1,-1,-1):b[i]=b[i+1]+(n-i)*q[i]
    return a,b
def query(ab,n,j):
    a,b=ab;return ((n-j)*a[j+1]+(j+1)*b[j+1])/(n+1)
def packet():
    rows=[]
    for n in (512,1024):
        for shape in ("mixed-quarter","dense-alternating"):
            b=[F((-1)**i*(1+i%7),997) if shape=="dense-alternating" or n//4<=i<n//2 else F(0) for i in range(n)]
            w=codec(b,64,56,64)
            for count in (1,4,16):
                idx=[i*n//count for i in range(count)];m=manifest(w,n,shape,idx)
                q,loading=measure(lambda:checked(w,m,tag(m),n,shape,idx));assert q is not None
                ab,prep=measure(lambda:prepare(q))
                vals,qn=measure(lambda:[query(ab,n,j) for j in idx]);ref,rn=measure(lambda:[row(q,j) for j in idx])
                assert vals==ref and max(abs(v-row(b,j)) for v,j in zip(vals,idx))<=F(1,10**12)
                rows.append(dict(n=n,shape=shape,count=count,verified_load_median_ns=loading,prefix_prepare_median_ns=prep,prefix_batch_median_ns=qn,direct_batch_median_ns=rn,prefix_total_components_ns=loading+prep+qn,direct_total_components_ns=loading+rn,exact_equal=True))
    return dict(evidence_class="ACTUAL_HOST_PREFIX_QUERY_CONTROL",rows=rows,trials=3,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
