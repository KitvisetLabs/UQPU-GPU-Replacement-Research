#!/usr/bin/env python3
"""Balanced complete uniform weight graph: certificate-specific one witness."""
import json,math
from fractions import Fraction as F
import qgr_graph_cpu_baseline as exact
def solve(d):
    n,edges,w,den,adj=d
    # Reject missing/duplicate edges, unequal or nonpositive weights.
    expected={(a,b) for a in range(n) for b in range(a+1,n)}
    if n<2 or len(edges)!=len(expected) or set(edges)!=expected or not w or len(set(w))!=1 or w[0]<=0:return None
    # k(n-k)<=floor(n^2/4), equality on balanced partition.
    k=n//2;value=F(w[0]*k*(n-k),den)
    witness="0"*k+"1"*(n-k);count=math.comb(n,k)*(1 if n%2==0 else 2)
    assert sum(v*(int(witness[a])^int(witness[b])) for (a,b),v in zip(edges,w))==value*den
    return {"optimum":str(value),"one_witness":witness,"argmax_count_analytic":count}
def fixture(n):
    return {"vertex_count":n,"split":"synthetic-control-only","edges":[[a,b] for a in range(n) for b in range(a+1,n)],"weights":[3]*(n*(n-1)//2)}
def packet():
    rows=[]
    for n in (5,6,8,10,12,20,64):
        g=fixture(n);d=exact.prepare(g)
        out,timing=exact.measure(lambda:solve(d));assert out
        if n<=12:
            v,all_=exact.gray(d)
            assert F(out["optimum"])==v and out["one_witness"] in all_ and out["argmax_count_analytic"]==len(all_)
        rows.append({"n":n,"cycle_rank":len(d[1])-n+1,**out,"resident_ns":timing,"independent_gray_checked":n<=12})
    bad=[]
    for defect in ("missing","duplicate","unequal","negative","zero"):
        g=fixture(6)
        if defect=="missing":g["edges"].pop();g["weights"].pop()
        elif defect=="duplicate":g["edges"][-1]=g["edges"][0]
        elif defect=="unequal":g["weights"][0]=2
        elif defect=="negative":g["weights"]=[-1]*len(g["edges"])
        else:g["weights"]=[0]*len(g["edges"])
        assert solve(exact.prepare(g)) is None;bad.append(defect)
    return {"evidence_class":"ACTUAL_SHARED_HOST_UNIFORM_CLIQUE_CERTIFICATE_CONTROL","rows":rows,"rejected_structure_defects":bad,
            "test_split_touched":False,"qpu_runs":0,"gpu_runs":0,"all_optima_materialized":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
