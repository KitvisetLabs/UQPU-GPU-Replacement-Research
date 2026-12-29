#!/usr/bin/env python3
"""Predeclared synthetic nonuniform strata; exact one-witness diagnostic."""
import json,random
from fractions import Fraction as F
import qgr_graph_cpu_baseline as exact
import qgr_graph_branch_bound as bound
import qgr_graph_signed_consistency as signed
import qgr_graph_clique_structure as clique
# Fixed before CI. Not a heldout split, not selected by observed performance.
SEEDS=(17,29,43)
def packet():
    rows=[]
    for n in (8,10,12):
        for seed in SEEDS:
            rng=random.Random(seed)
            edges=[[a,b] for a in range(n) for b in range(a+1,n)]
            weights=[rng.choice((-3,-2,-1,1,2,3)) for _ in edges]
            g={"vertex_count":n,"split":"synthetic-control-only","edges":edges,"weights":weights}
            d=exact.prepare(g);s=signed.solve(d);assert clique.solve(d) is None
            out=bound.solve(d);score,argmax=exact.gray(d)
            assert F(out["optimum"])==score and out["witness"] in argmax
            gap=F(s["upper_bound"])-score
            assert gap>=0 and (gap==0)==s["consistent"]
            rows.append({"n":n,"seed":seed,"cycle_rank":len(edges)-n+1,"rank_states":2**(len(edges)-n+1),
                         "gray_assignments":2**(n-1),"branch_nodes":out["nodes"],"prunes":out["prunes"],
                         "preference_gap":str(gap),"optimum":str(score),"argmax_count":len(argmax),"sign_consistent":s["consistent"]})
    return {"evidence_class":"ACTUAL_HOST_NONUNIFORM_SYNTHETIC_STRATA_EXACT_CONTROL","rows":rows,
            "seeds":list(SEEDS),"test_split_touched":False,"qpu_runs":0,"gpu_runs":0,"complexity_lower_bound_claim":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
