#!/usr/bin/env python3
"""Snapshot-specific evidence gate: no new physics, hardware or performance."""
import copy
import hashlib
import json
from pathlib import Path
SOURCES=["benchmarks/results/qgr-exp00-exact-packet-2026-12-29.json","benchmarks/results/qgr-exp05-poisson-reference-2026-12-29.json","benchmarks/results/er6-archived-target-geometry-2026-12-29.json"]
def require(ok,why):
    if not ok: raise ValueError(why)
def gate(raw):
    require(len(raw)==3,"missing source")
    a,b,c=map(json.loads,raw)
    x=a["packet"]
    require(x["evidence_class"]=="SOFTWARE_CONTRACT_AND_MODEL_ONLY_EXACT_SMALL_INSTANCE_REFERENCE"
            and x["logical_assignments"]==688 and x["physical_strings"]==7072
            and x["qpu_runs"]==0 and x["performance_claim"] is False
            and a["full_exp00_pass_claimed"] is False,"EXP00 evidence boundary")
    require(b["evidence_class"]=="SOFTWARE_CONTRACT_AND_MODEL_ONLY_CLASSICAL_REFERENCE"
            and b["size_controls_passed"]==7 and b["timing"] is None
            and b["qpu_runs"]==b["gpu_runs"]==0,"EXP05 evidence boundary")
    require(len(b["rows"])==7 and all(row["logical_qubits_total"] is None and row["physical_qubits"] is None
            and row["energy"] is None and row["cost"] is None and row["oracle_construction"] is None
            for row in b["rows"]),"unsupported quantum or cost resource")
    require(c["evidence_class"]=="DERIVED_ARCHIVED_TARGET_GEOMETRY_AND_RESOURCE_CONSISTENCY_ONLY"
            and c["negative_controls_rejected"]==5 and c["new_qpu_runs"]==c["new_simulations"]==0
            and c["hardware_fidelity"] is None and c["cost"] is None and c["energy"] is None,"archived ER6 boundary")
    grounded={"exp00_exact_software_controls":True,"exp05_classical_reference":True,"er6_archived_topology":True,
              "exp00_actual_sdk_qaoa":False,"exp01_matched_physical_baseline":False,
              "exp05_verified_quantum_access_model":False,"fresh_target_calibration":False,
              "measured_accepted_quantum_task":False,"measured_full_energy_cost":False,
              "verified_physical_compression":False}
    relations={
       "complete_exp00":["exp00_exact_software_controls","exp00_actual_sdk_qaoa"],
       "poisson_quantum_comparison":["exp05_classical_reference","exp05_verified_quantum_access_model",
                                   "exp01_matched_physical_baseline","measured_accepted_quantum_task"],
       "current_provider_ready":["fresh_target_calibration","exp00_actual_sdk_qaoa"],
       "quantum_cost_advantage":["exp01_matched_physical_baseline","measured_accepted_quantum_task","measured_full_energy_cost"],
       "phone_replacement":["verified_physical_compression","measured_accepted_quantum_task","measured_full_energy_cost"]}
    return {"evidence_class":"SNAPSHOT_EVIDENCE_DEPENDENCY_SOFTWARE_TEST",
            "source_sha256":dict(zip(SOURCES,[hashlib.sha256(x.encode()).hexdigest() for x in raw])),
            "grounded_snapshot":grounded,
            "claims":{k:{"ready":all(grounded[p] for p in v),"missing":[p for p in v if not grounded[p]]}
                       for k,v in relations.items()}}
def packet(raw):
    out=gate(raw)
    require(not any(x["ready"] for x in out["claims"].values()),"unsupported promotion")
    negative=[]
    for label,index,path,new in [("EXP00 full falsely promoted",0,["full_exp00_pass_claimed"],True),
        ("EXP00 performance falsely promoted",0,["packet","performance_claim"],True),
        ("Poisson zero fabricated cost",1,["rows",0,"cost"],0),
        ("Poisson GPU run falsely counted",1,["gpu_runs"],1),
        ("archive promoted to hardware",2,["hardware_fidelity"],1.0),
        ("archive energy fabricated",2,["energy"],0)]:
        changed=list(raw); obj=json.loads(changed[index]); target=obj
        for p in path[:-1]: target=target[p]
        target[path[-1]]=new; changed[index]=json.dumps(obj)
        try:gate(changed)
        except ValueError:negative.append(label);continue
        raise AssertionError("negative accepted: "+label)
    out.update({"negative_controls_rejected":negative,"new_hardware_runs":0,"new_simulations":0})
    return out
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet([(root/x).read_text() for x in SOURCES]),indent=2))
