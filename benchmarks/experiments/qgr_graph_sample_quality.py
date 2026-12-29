#!/usr/bin/env python3
"""Exact logical uniform mass vs stored ideal grid-best sample quality, no sampling."""
import hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
def require(ok,msg):
    if not ok:raise ValueError(msg)
def chance(p,n):
    if n==0 or p==0:return 0.
    if p==1:return 1.
    return -math.expm1(n*math.log1p(-p))
def draws95(p):
    require(0<=p<=1,"probability")
    if p==0:return None
    if p==1:return 1
    n=max(1,math.ceil(math.log(.05)/math.log1p(-p)))
    require(chance(p,n)>=.95-1e-12 and chance(p,n-1)<.95+1e-12,"threshold")
    return n
def stats(accepted,optimal):
    require(0<=optimal<=accepted+1e-12 and accepted<=1+1e-12,"quality hierarchy")
    a=max(0.,min(1.,float(accepted)));o=max(0.,min(1.,float(optimal)))
    return {"accepted_probability":a,"optimal_probability":o,"accepted_nonoptimal_mass":max(0.,a-o),
        "ideal_independent_draws95_one_accepted":draws95(a),"ideal_independent_draws95_one_optimum":draws95(o),
        "ideal_8192_draws_one_accepted_probability":chance(a,8192),"ideal_8192_draws_one_optimum_probability":chance(o,8192)}
def packet(mb,rb,gb,cb):
    manifest=json.loads(mb,parse_float=F);refs=json.loads(rb,parse_float=F);grid=json.loads(gb);cpu=json.loads(cb)
    mh=hashlib.sha256(mb).hexdigest();rh=hashlib.sha256(rb).hexdigest()
    require(refs["manifest_sha256"]==grid["manifest_sha256"]==cpu["manifest_sha256"]==mh and grid["reference_sha256"]==cpu["reference_sha256"]==rh,"source binding")
    graphs={g["id"]:g for g in manifest["instances"] if g["split"]!="test"}
    certs={r["instance_id"]:r for r in refs["certificates"] if r["instance_id"] in graphs}
    cr={r["id"]:r for r in cpu["rows"]};rows=[]
    for item in grid["cases"]:
        rid=item["id"];g=graphs[rid];cert=certs[rid];n=g["vertex_count"];w=[F(x) for x in g["weights"]];edges=g["edges"]
        optimum=F(cert["optimum_score"]);norm=max(F(1),sum(map(abs,w),F(0)))
        vals=[sum((a*((m>>i^m>>j)&1) for (i,j),a in zip(edges,w)),F(0)) for m in range(1<<n)]
        require(max(vals)==optimum and sum(v==optimum for v in vals)==len(cert["optimal_assignments"])==cr[rid]["full_argmax_count"],"known optimum")
        accepted=sum((optimum-v)/norm<=F(1,20) for v in vals)
        row={"id":rid,"split":g["split"],"full_argmax_count":len(cert["optimal_assignments"]),
             "exact_uniform_logical_accepted_count":accepted,"exact_uniform_logical_optimum_count":sum(v==optimum for v in vals),
             "uniform_logical":stats(F(accepted,len(vals)),F(sum(v==optimum for v in vals),len(vals))),
             "actual_cpu_exact_full_argmax_median_ns":cr[rid]["accepted_gray_prepare_validate"]["median_ns"]}
        for label in ("ordinary","star"):
            evals=item[label+"_evaluations"];require(len(evals)==32,"grid")
            i=max(range(32),key=lambda j:evals[j]["accepted"]);v=evals[i]
            require(v["accepted"]<=v["feasible"]+1e-12,"feasible hierarchy")
            row[label+"_stored_grid_best_accepted"]={"angle_index":i,"gamma":v["gamma"],"beta":v["beta"],**stats(v["accepted"],v["optimum"])}
        rows.append(row)
    # Same total optimal mass, different coverage: distributions over two
    # optimal assignments and remainder; no full-coverage claim from aggregate.
    concentrated=(F(1,2),F(0));spread=(F(1,4),F(1,4))
    require(sum(concentrated)==sum(spread)==F(1,2),"equal aggregate")
    require(2*concentrated[0]*concentrated[1]==0 and 2*spread[0]*spread[1]==F(1,8),"coverage counterexample")
    require(draws95(0) is None and draws95(1)==1,"edge probability controls")
    return {"evidence_class":"EXACT_LOGICAL_AND_STORED_IDEAL_SAMPLE_QUALITY_ONLY","rows":rows,
        "aggregate_optimal_mass_two_draw_full_coverage_counterexample":{"concentrated":"0","spread":"1/8","same_optimal_mass":"1/2"},
        "zero_one_probability_controls":2,"test_split_touched":False,"actual_sample_runs":0,"qpu_runs":0,
        "hardware_speed_claim":False,"full_argmax_coverage_from_aggregate_probability":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_bytes(),
        (root/"references/qaoa-parity-exact-references-2026-10-30.json").read_bytes(),
        (root/"results/qgr-exp00-matched-ideal-grid-2026-12-29.json").read_bytes(),
        (root/"results/qgr-exp00-host-cpu-graph-baseline-2026-12-29.json").read_bytes()),indent=2))
