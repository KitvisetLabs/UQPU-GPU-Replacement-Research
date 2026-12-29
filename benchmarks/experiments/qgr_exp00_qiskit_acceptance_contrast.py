#!/usr/bin/env python3
"""Fixed-angle pinned SDK feasibility/quality accounting, not equal-budget winner."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import qiskit
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from uqpu.parity_encoding import build_parity_encoding
from uqpu.parity_qaoa import parity_qaoa_objective,parity_qaoa_program
import qgr_exp00_portable_qaoa_control as ordinary
import qgr_exp00_composed_star_gadgets as star
import qgr_exp00_clean_parity_prep as prep
import qgr_exp00_qiskit_crosscheck as sdk
TOL=1e-10
def require(x,msg):
    if not x:raise ValueError(msg)
def sdk_ordinary(p):
    c=QuantumCircuit(p.qubits)
    for ins in p.instructions:
        if ins.op=="measure_all":continue
        q=ins.targets[0]
        if ins.op=="h":c.h(q)
        elif ins.op=="cx":c.cx(ins.controls[0],q)
        elif ins.op=="rz":c.rz(ins.params[0],q)
        elif ins.op=="rx":c.rx(ins.params[0],q)
        else:raise ValueError(ins.op)
    return Statevector.from_instruction(c)
def classify(idx,scratch,scores,best,norm):
    if idx&((1<<scratch)-1):return None
    score=scores.get(idx>>scratch)
    if score is None:return None
    regret=max(F(0),best-score)/norm
    return score,regret<=F(1,20)
def metrics(state,scratch,scores,best,norm):
    feasible=accepted=optimal=weighted=0.0
    probs=state.probabilities_dict();require(abs(sum(probs.values())-1)<TOL,"prob norm")
    for key,prob in probs.items():
        outcome=classify(int(key,2),scratch,scores,best,norm)
        if outcome is None:continue
        score,ok=outcome;feasible+=float(prob);weighted+=float(prob)*float(score)
        if ok:accepted+=float(prob)
        if score==best:optimal+=float(prob)
    require(accepted<=feasible+TOL and optimal<=accepted+TOL,"acceptance hierarchy")
    return {"feasible_probability":feasible,"accepted_quality_probability":accepted,"optimal_probability":optimal,
            "conditional_quality_given_feasible":accepted/feasible if feasible else None,
            "conditional_score_given_feasible":weighted/feasible if feasible else None}
def packet(raw,rawref):
    require(qiskit.__version__=="2.5.2","SDK version")
    manifest=json.loads(raw,parse_float=F);ref=json.loads(rawref,parse_float=F)
    require(ref["manifest_sha256"]==hashlib.sha256(raw.encode()).hexdigest(),"manifest binding")
    refs={r["instance_id"]:r for r in ref["certificates"]};rows=[];negative=0
    for item in manifest["instances"]:
        if item["split"]=="test":continue
        edges=[tuple(e) for e in item["edges"]];w=[F(x) for x in item["weights"]];n=item["vertex_count"];m=len(edges)
        enc=build_parity_encoding(n,edges);scores={}
        for i in range(1<<n):
            z=tuple(((i>>a)^(i>>b))&1 for a,b in edges)
            k=sum(v<<j for j,v in enumerate(z));score=sum((a*b for a,b in zip(w,z)),F(0))
            decoded=enc.decode_physical(z)
            require(sum((a*(decoded[u]^decoded[v]) for a,(u,v) in zip(w,edges)),F(0))==score,"decode score")
            scores[k]=score
        best=max(scores.values());require(best==refs[item["id"]]["optimum_score"],"reference max")
        norm=max(F(1),sum(map(abs,w),F(0)))
        costs=[-float(x) for x in w];pen=2*sum(map(abs,costs))+1
        obj=parity_qaoa_objective(enc,costs,penalty_weight=pen)
        p=parity_qaoa_program(obj,[ordinary.GAMMA],[ordinary.BETA]);o=sdk_ordinary(p);refstate=ordinary.circuit(p)
        require(max(abs(complex(a)-b) for a,b in zip(o.data,refstate))<TOL,"SDK ordinary state")
        q,pr,phase,mix,_=star.build(prep,n,edges,[float(x) for x in w]);s=sdk.sdk_state(pr+phase+mix,q+m)
        om=metrics(o,0,scores,best,norm);sm=metrics(s,q,scores,best,norm)
        require(classify(1,q,scores,best,norm) is None,"dirty reject");negative+=1
        bad=next((z for z in range(1<<m) if z not in scores),None)
        if bad is not None:require(classify(bad,0,scores,best,norm) is None,"infeasible reject");negative+=1
        poor=next((z for z in scores if (best-scores[z])/norm>F(1,20)),None)
        if poor is not None:require(classify(poor,0,scores,best,norm)[1] is False,"quality reject");negative+=1
        rows.append({"id":item["id"],"split":item["split"],"ordinary":om,"star":sm,
            "ordinary_portable_state_max_error":max(abs(complex(a)-b) for a,b in zip(o.data,refstate))})
    return {"evidence_class":"PINNED_SDK_FIXED_ANGLE_ACCEPTANCE_DIAGNOSTIC_NOT_FAIR_COMPARISON",
        "qiskit_version":qiskit.__version__,"manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),
        "reference_sha256":hashlib.sha256(rawref.encode()).hexdigest(),"cases":rows,
        "negative_controls_detected":negative,"test_split_touched":False,
        "qpu_runs":0,"provider_jobs":0,"hardware_measurements":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text(),
      (root/"benchmarks/references/qaoa-parity-exact-references-2026-10-30.json").read_text()),indent=2))
