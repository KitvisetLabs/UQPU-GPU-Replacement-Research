#!/usr/bin/env python3
"""Actual archived static CZ translation of all frozen train/validation grid points."""
import hashlib,json
from fractions import Fraction as F
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit,transpile
from qiskit.transpiler import CouplingMap
from qiskit.quantum_info import Statevector
import qgr_exp00_archived_cz_topology as archive
import qgr_exp00_synthetic_basis_control as prior
import qgr_exp00_qiskit_acceptance_contrast as accept
WEIGHTS=(1,5,10);OFFSETS=(0,7,16,23)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def replay(evals,costs,cap,order):
    used=0;seen=[]
    for i in order:
        if used+costs[i]>cap:break
        used+=costs[i];seen.append(i)
    require(used<=cap and (len(seen)==len(order) or used+costs[order[len(seen)]]>cap),"prefix cap")
    return {"evaluations":len(seen),"used":used,"best_accepted":max((evals[i]["accepted"] for i in seen),default=None)}
def packet(grid_raw,manifest_raw,snapshot):
    require(qiskit.__version__=="2.5.2","SDK")
    grid=json.loads(grid_raw);manifest=json.loads(manifest_raw,parse_float=F)
    require(grid["manifest_sha256"]==hashlib.sha256(manifest_raw.encode()).hexdigest(),"manifest")
    graphs={g["id"]:g for g in manifest["instances"] if g["split"]!="test"};edges=archive.graph(snapshot);rows=[]
    for item in grid["cases"]:
        g=graphs[item["id"]];o=item["ordinary_evaluations"];s=item["star_evaluations"];require(len(o)==len(s)==32,"grid")
        circuits=[];widths=[];w=None;nodes=None;local=None
        for a,b in zip(o,s):
            require((a["gamma"],a["beta"])==(b["gamma"],b["beta"]),"angle match")
            prior.GAMMA=prior.star.GAMMA=a["gamma"];prior.BETA=prior.star.BETA=a["beta"]
            cs=(prior.ordinary(g),prior.star_circuit(g));v=max(c.num_qubits for c in cs)
            if w is None:w=v;nodes,local=archive.subset(edges,w)
            require(w==v,"stable width")
            for c in cs:
                p=QuantumCircuit(w);p.compose(c,qubits=list(range(c.num_qubits)),inplace=True)
                circuits.append(p);widths.append(c.num_qubits)
        trans=transpile(circuits,basis_gates=archive.BASIS,coupling_map=CouplingMap(sorted(local)),
                        initial_layout=list(range(w)),optimization_level=0,seed_transpiler=42,num_processes=1)
        require(len(trans)==64,"translation")
        counts=[]
        for tc in trans:
            require(tc.num_qubits==w and set(tc.count_ops())<=set(archive.BASIS) and archive.legal(tc,local),"legal output")
            co=tc.count_ops();counts.append([sum(int(v) for k,v in co.items() if k!="cz"),int(co.get("cz",0)),tc.depth()])
        es=[tuple(e) for e in g["edges"]];weights=[F(x) for x in g["weights"]];scores={}
        for i in range(1<<g["vertex_count"]):
            z=tuple(((i>>a)^(i>>b))&1 for a,b in es)
            scores[sum(v<<j for j,v in enumerate(z))]=sum((a*b for a,b in zip(weights,z)),F(0))
        best=max(scores.values());norm=max(F(1),sum(map(abs,weights),F(0)))
        for j,evals,scratch in ((0,o,0),(1,s,widths[1]-widths[0])):
            i=max(range(32),key=lambda k:evals[k]["accepted"]);idx=2*i+j
            expected=Statevector.from_instruction(circuits[idx]);actual=Statevector.from_circuit(trans[idx])
            require(expected.equiv(actual,rtol=1e-10,atol=1e-10),"best-point layout equivalence")
            require(sum(abs(v)**2 for v in actual.data[1<<widths[idx]:])<1e-18,"clean padding")
            observed=accept.metrics(actual,scratch,scores,best,norm)
            require(abs(observed["accepted_quality_probability"]-evals[i]["accepted"])<1e-10,"score")
        comparisons=[]
        for weight in WEIGHTS:
            oc=[counts[i][0]+weight*counts[i][1] for i in range(0,64,2)]
            sc=[counts[i][0]+weight*counts[i][1] for i in range(1,64,2)]
            cap=min(sum(oc),sum(sc))
            for offset in OFFSETS:
                order=[(13*i+offset)%32 for i in range(32)]
                a=replay(o,oc,cap,order);b=replay(s,sc,cap,order)
                cmp="star-no-evaluation" if b["best_accepted"] is None else ("ordinary-no-evaluation" if a["best_accepted"] is None else
                    ("star-higher" if b["best_accepted"]>a["best_accepted"] else "ordinary-higher-or-tie"))
                comparisons.append({"cz_weight":weight,"offset":offset,"cap":cap,"ordinary":a,"star":b,"outcome":cmp})
        rows.append({"id":item["id"],"split":item["split"],"snapshot_node_ids":nodes,"count_columns":["non_cz","cz","depth"],
                     "per_angle_counts_interleaved_ordinary_star":counts,"comparisons":comparisons})
    # Explicit zero-evaluation prefix rather than invalid max of empty list.
    require(replay([{"accepted":.2}],[2],1,[0])["best_accepted"] is None,"no-evaluation negative")
    return {"evidence_class":"PINNED_SDK_ARCHIVED_STATIC_CZ_ALL_GRID_PROXY","qiskit_version":qiskit.__version__,
            "grid_sha256":hashlib.sha256(grid_raw.encode()).hexdigest(),"snapshot_sha256":hashlib.sha256(snapshot.encode()).hexdigest(),
            "rows":rows,"routed_circuits":sum(len(r["per_angle_counts_interleaved_ordinary_star"]) for r in rows),
            "selected_best_score_layout_padding_checks":2*len(rows),"prefix_comparisons":12*len(rows),"empty_prefix_control":True,
            "test_split_touched":False,"provider_jobs":0,"qpu_runs":0,"native_cost_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    print(json.dumps(packet((root/"results/qgr-exp00-matched-ideal-grid-2026-12-29.json").read_text(),
        (root/"manifests/qaoa-parity-heldout-2026-10-30.json").read_text(),
        (root/"results/cycle008-delta15-er6-qsvt-target-snapshot-identity.json").read_text()),indent=2))
