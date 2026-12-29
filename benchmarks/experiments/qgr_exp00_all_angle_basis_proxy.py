#!/usr/bin/env python3
"""All-angle synthetic basis count replay with independent SDK best-point checks."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import qiskit
from qiskit import transpile
from qiskit.quantum_info import Statevector
import qgr_exp00_synthetic_basis_control as basis
import qgr_exp00_qiskit_acceptance_contrast as acceptance
WEIGHTS=(1,5,10);OFFSETS=(0,7,16,23)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def replay(evals,costs,cap,order):
    used=0;seen=[]
    for i in order:
        if used+costs[i]>cap:break
        used+=costs[i];seen.append(i)
    require(seen and used<=cap,"budget")
    require(len(seen)==len(order) or used+costs[order[len(seen)]]>cap,"prefix")
    return {"evaluations":len(seen),"used":used,"best_accepted":max(evals[i]["accepted"] for i in seen)}
def packet(grid_raw,manifest_raw):
    require(qiskit.__version__=="2.5.2","SDK pin")
    grid=json.loads(grid_raw);manifest=json.loads(manifest_raw,parse_float=F)
    require(grid["manifest_sha256"]==hashlib.sha256(manifest_raw.encode()).hexdigest(),"manifest")
    graphs={r["id"]:r for r in manifest["instances"] if r["split"]!="test"};rows=[];best_checks=0;budget_checks=0
    for item in grid["cases"]:
        g=graphs[item["id"]];circuits=[];q=None
        o=item["ordinary_evaluations"];s=item["star_evaluations"]
        require(len(o)==len(s)==32,"angle grid")
        for a,b in zip(o,s):
            require((a["gamma"],a["beta"])==(b["gamma"],b["beta"]),"grid match")
            basis.GAMMA=basis.star.GAMMA=a["gamma"];basis.BETA=basis.star.BETA=a["beta"]
            ordinary=basis.ordinary(g);star=basis.star_circuit(g);q=star.num_qubits-ordinary.num_qubits
            circuits.extend((ordinary,star))
        translated=transpile(circuits,basis_gates=basis.BASIS,optimization_level=0,seed_transpiler=42,num_processes=1)
        require(len(translated)==64,"SDK count")
        counts=[]
        for raw,tc in zip(circuits,translated):
            require(tc.num_qubits==raw.num_qubits and set(tc.count_ops())<=set(basis.BASIS),"basis")
            counts.append({k:int(v) for k,v in tc.count_ops().items()})
        edges=[tuple(e) for e in g["edges"]];w=[F(x) for x in g["weights"]];scores={}
        for i in range(1<<g["vertex_count"]):
            z=tuple(((i>>a)^(i>>b))&1 for a,b in edges)
            scores[sum(v<<j for j,v in enumerate(z))]=sum((a*b for a,b in zip(w,z)),F(0))
        best=max(scores.values());norm=max(F(1),sum(map(abs,w),F(0)))
        for j,evals,scratch in ((0,o,0),(1,s,q)):
            i=max(range(32),key=lambda k:evals[k]["accepted"])
            orig=Statevector.from_instruction(circuits[2*i+j]);tr=Statevector.from_instruction(translated[2*i+j])
            require(orig.equiv(tr,rtol=1e-10,atol=1e-10),"best circuit equivalence")
            observed=acceptance.metrics(tr,scratch,scores,best,norm)
            require(abs(observed["accepted_quality_probability"]-evals[i]["accepted"])<1e-10,"SDK best score discrepancy")
            best_checks+=1
        comparisons=[]
        for wgt in WEIGHTS:
            oc=[sum(v*(wgt if k=="cx" else 1) for k,v in counts[i].items()) for i in range(0,64,2)]
            sc=[sum(v*(wgt if k=="cx" else 1) for k,v in counts[i].items()) for i in range(1,64,2)]
            cap=min(sum(oc),sum(sc))
            for offset in OFFSETS:
                order=[(13*i+offset)%32 for i in range(32)]
                a=replay(o,oc,cap,order);b=replay(s,sc,cap,order);budget_checks+=1
                comparisons.append({"cx_weight":wgt,"order_offset":offset,"cap":cap,"ordinary":a,"star":b,
                                    "star_quality_higher":b["best_accepted"]>a["best_accepted"]})
        rows.append({"id":item["id"],"split":item["split"],"per_angle_basis_counts":counts,
                     "comparisons":comparisons})
    return {"evidence_class":"ACTUAL_PINNED_QISKIT_ALL_ANGLE_SYNTHETIC_BASIS_PROXY_ONLY",
        "qiskit_version":qiskit.__version__,"basis":basis.BASIS,"coupling_map":None,
        "grid_sha256":hashlib.sha256(grid_raw.encode()).hexdigest(),"rows":rows,
        "translated_circuits":sum(len(r["per_angle_basis_counts"]) for r in rows),
        "sdk_best_point_equivalence_and_score_checks":best_checks,"prefix_budget_checks":budget_checks,
        "test_split_touched":False,"qpu_runs":0,"provider_jobs":0,"native_cost_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"results/qgr-exp00-matched-ideal-grid-2026-12-29.json").read_text(),
      (root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
