#!/usr/bin/env python3
"""Matched number of ideal evaluations; not equal physical work or heldout."""
import cmath
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
from uqpu.parity_encoding import build_parity_encoding
from uqpu.parity_qaoa import parity_qaoa_objective,parity_qaoa_program
GRID=tuple((i/8,j*math.pi/8) for i in range(8) for j in range(4))
def require(ok,msg):
    if not ok:raise ValueError(msg)
def evolve(energy,width,gamma,beta):
    s=[cmath.exp(-1j*gamma*e)/math.sqrt(1<<width) for e in energy]
    for q in range(width):s=[math.cos(beta)*v-1j*math.sin(beta)*s[i^(1<<q)] for i,v in enumerate(s)]
    return s
def measure(state,scores,best,norm):
    feasible=quality=opt=0.
    for i,v in enumerate(state):
        if i not in scores:continue
        p=abs(v)**2;score=scores[i];feasible+=p
        if (best-score)/norm<=F(1,20):quality+=p
        if score==best:opt+=p
    require(quality<=feasible+1e-10 and opt<=quality+1e-10,"hierarchy")
    return {"feasible":feasible,"accepted":quality,"optimum":opt}
def budget(rows):
    require(len(rows)==len(GRID)==32 and [(r["gamma"],r["beta"]) for r in rows]==list(GRID),"budget/grid mismatch")
def packet(raw,rawref,gate_record):
    gadget_rows={r['id']:r for r in json.loads(gate_record)['cases']}
    manifest=json.loads(raw,parse_float=F);ref=json.loads(rawref,parse_float=F)
    require(ref["manifest_sha256"]==hashlib.sha256(raw.encode()).hexdigest(),"hash binding")
    refs={r["instance_id"]:r for r in ref["certificates"]};rows=[];negative=0
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        edges=[tuple(x) for x in g["edges"]];n=g["vertex_count"];m=len(edges);w=[F(x) for x in g["weights"]]
        enc=build_parity_encoding(n,edges);scores={};logical=[]
        for i in range(1<<n):
            z=tuple(((i>>a)^(i>>b))&1 for a,b in edges);score=sum((a*b for a,b in zip(w,z)),F(0))
            scores[sum(v<<j for j,v in enumerate(z))]=score;logical.append(score)
        best=max(scores.values());require(best==refs[g["id"]]["optimum_score"],"max")
        norm=max(F(1),sum(map(abs,w),F(0)));pen=2*sum(map(abs,w),F(0))+1
        obj=parity_qaoa_objective(enc,[-float(x) for x in w],penalty_weight=float(pen))
        oe=[]
        for i in range(1<<m):
            z=tuple((i>>q)&1 for q in range(m));oe.append(obj.energy(z))
        # Prior composed star list resource formulas: prep forest counts
        # are retained separately; no actual native comparison.
        ordinary=[];star=[]
        for gamma,beta in GRID:
            p=parity_qaoa_program(obj,[gamma],[beta])
            o=measure(evolve(oe,m,gamma,beta),scores,best,norm)
            s=measure(evolve([-float(e) for e in logical],n,gamma,beta),dict(enumerate(logical)),best,norm)
            ordinary.append({"gamma":gamma,"beta":beta,**o,"abstract_gate_list_count":sum(x.op!="measure_all" for x in p.instructions)})
            star.append({"gamma":gamma,"beta":beta,**s})
        for a in (ordinary,star):
            budget(a)
            try:budget(a[:-1])
            except ValueError:negative+=1
            else:raise AssertionError("short budget accepted")
        ob=max(ordinary,key=lambda r:r["accepted"]);sb=max(star,key=lambda r:r["accepted"])
        gadget=gadget_rows[g["id"]]
        star_count=sum(gadget["logical_prep_gate_counts"].values())+sum(gadget["logical_phase_mixer_gate_counts"].values())
        rows.append({"id":g["id"],"split":g["split"],"ordinary_evaluations":ordinary,"star_evaluations":star,
                     "star_abstract_gate_count_from_prior_verified_staged_gadgets":star_count,
                     "star_aggregate_abstract_gate_list_count":star_count*len(GRID),
                     "ordinary_aggregate_abstract_gate_list_count":sum(r["abstract_gate_list_count"] for r in ordinary),
                     "ordinary_best_grid_point":ob,"star_best_grid_point":sb})
    return {"evidence_class":"SDK_FREE_MATCHED_IDEAL_EVALUATION_GRID_NOT_EQUAL_WORK",
        "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"reference_sha256":hashlib.sha256(rawref.encode()).hexdigest(),
        "grid":[list(g) for g in GRID],"evaluations_per_method_per_case":len(GRID),
        "cases":rows,"negative_budget_controls":negative,"test_split_touched":False,
        "reference_optimum_used_for_training_validation_scoring":True,"qpu_runs":0,"sdk_runs":0,
        "timing":None,"hardware_cost":None,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text(),
        (root/"benchmarks/references/qaoa-parity-exact-references-2026-10-30.json").read_text(),
        (root/"benchmarks/results/qgr-exp00-composed-star-gadgets-2026-12-29.json").read_text()),indent=2))
