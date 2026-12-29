#!/usr/bin/env python3
"""Read-only audit of archived ER6 saved target and routed probe evidence."""
import hashlib
import json
from collections import deque
from pathlib import Path

NAMES=("cycle008-delta15-er6-qsvt-target-snapshot-identity.json",
       "cycle008-delta16-er6-qsvt-target-transpile.json",
       "cycle008-delta18-er6-qsvt-routed-probe.json",
       "cycle008-delta20-er6-qsvt-independent-routed-probe.json")

def check(x,msg):
    if not x: raise ValueError(msg)

def paths(vertices, edges):
    adj={v:set() for v in vertices}
    for a,b in edges:
        if a in adj and b in adj: adj[a].add(b)
    reachable=0; diameter=0
    for a in adj:
        dist={a:0}; q=deque([a])
        while q:
            v=q.popleft()
            for w in adj[v]:
                if w not in dist: dist[w]=dist[v]+1; q.append(w)
        reachable+=len(dist)-1
        diameter=max(diameter,max(dist.values()))
    return {"vertices":len(adj),"directed_reachable_pairs":reachable,"diameter_over_reachable_pairs":diameter,
            "strongly_connected":reachable==len(adj)*(len(adj)-1),
            "induced_directed_edges":sum(map(len,adj.values()))}

def audit(raw):
    ident,route,same,ind=map(json.loads,raw)
    identity=dict(ident); identity.pop("provenance",None); digest=identity.pop("target_identity_sha256")
    check(hashlib.sha256(json.dumps(identity,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()==digest,"identity digest")
    check(all(x["target_identity_sha256"]==digest for x in (route,same,ind)),"cross-target mismatch")
    t=ident["target"]; r=route["resources"]; s=same["resources"]; d=ind["resources"]
    check(t["kind"]=="SAVED_FAKE_BACKEND_SNAPSHOT","not archived")
    for a in (ident["authorization"],r["authorization"],s["authorization"],d["authorization"]):
        check(all(a[k] is False for k in ("credentials_used","live_service_initialized","network_submission_attempted","paid_execution_authorized"))
              and all(type(a[k]) is int and a[k]==0 for k in ("provider_jobs","shots")),"nonzero/unknown authorization")
    n=t["num_qubits"]; e=[tuple(x) for x in t["coupling_edges"]]
    check(len(e)==len(set(e)) and all(type(a) is int and type(b) is int and 0<=a<n and 0<=b<n and a!=b for a,b in e),"edge contract")
    active=r["active_physical_qubits"]; counts=r["routed_operation_counts"]
    check(len(active)==len(set(active))==r["logical_qubits"] and set(active)<=set(range(n)),"active map")
    check(n==r["target_width_qubits"] and r["routed_size"]==sum(counts.values()),"route count")
    check(counts["cz"]==r["two_qubit_operations"] and set(counts)<=set(t["operation_names"]),"gate metadata")
    check(s["compact_routed_size"]==d["compact_routed_size"]==r["routed_size"] and s["compact_routed_qubits"]==d["compact_routed_qubits"]==len(active),"probe/route mismatch")
    check(set(s["observed_final_index_layout"])==set(active) and s["observed_final_index_layout"]==d["observed_final_index_layout"],"layout mismatch")
    check(s["completed_probe_count"]==d["completed_probe_count"]==len(s["probes"])==len(d["probes"])==4,"probe count")
    check(all(x["evaluation"]["useful_output_quality_accepted"] is False for x in (route,same,ind)),"unsupported accepted output")
    check(all(x["provider_cost"] is None and x["energy_j"] is None for x in (r,s,d)),"unsupported cost/energy")
    graph=paths(range(n),e); sub=paths(active,e)
    check(graph["strongly_connected"] and sub["strongly_connected"],"disconnected archive")
    return {"evidence_class":"DERIVED_ARCHIVED_TARGET_GEOMETRY_AND_RESOURCE_CONSISTENCY_ONLY",
            "artifact_sha256":dict(zip(NAMES,[hashlib.sha256(x.encode()).hexdigest() for x in raw])),
            "target_identity":digest,"graph":graph,"induced_active_graph":sub,
            "active_width":len(active),"route_size":r["routed_size"],"two_qubit_count":r["two_qubit_operations"],
            "two_qubit_fraction":r["two_qubit_operations"]/r["routed_size"],
            "route_depth":r["routed_depth"],"historical_probes_per_sdk":4,
            "new_qpu_runs":0,"new_simulations":0,"hardware_fidelity":None,"cost":None,"energy":None}

def packet(raw):
    result=audit(raw)
    for i,path,value in [(0,("target","num_qubits"),155),(1,("resources","routed_size"),1),
                         (2,("resources","observed_final_index_layout"),list(range(10))),
                         (3,("evaluation","useful_output_quality_accepted"),True),
                         (3,("resources","energy_j"),0)]:
        changed=list(raw); obj=json.loads(changed[i]); obj[path[0]][path[1]]=value; changed[i]=json.dumps(obj)
        try: audit(changed)
        except ValueError: continue
        raise AssertionError("tamper passed")
    result["negative_controls_rejected"]=5
    return result

if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]/"results"
    print(json.dumps(packet([(root/n).read_text() for n in NAMES]),indent=2))
