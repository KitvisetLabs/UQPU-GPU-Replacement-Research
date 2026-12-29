#!/usr/bin/env python3
"""Abstract vertex-star parity mixer support test, not hardware or optimizer."""
import cmath
import hashlib
import json
import math
from pathlib import Path
from uqpu.parity_encoding import build_parity_encoding
GAMMA=.173; BETA=.291; TOL=1e-10
def require(x,msg):
    if not x:raise ValueError(msg)
def mix(s,mask):
    return [math.cos(BETA)*v-1j*math.sin(BETA)*s[i^mask] for i,v in enumerate(s)]
def packet(raw):
    manifest=json.loads(raw);results=[];defects=0
    for g in manifest["instances"]:
        if g["split"]=="test":continue
        edges=[tuple(e) for e in g["edges"]];n=g["vertex_count"];w=g["weights"];m=len(edges)
        enc=build_parity_encoding(n,edges)
        mapping=[];scores=[]
        for i in range(1<<n):
            z=tuple(((i>>a)^(i>>b))&1 for a,b in edges)
            require(enc.encode_logical(tuple((i>>a)&1 for a in range(n)))==z,"encoding")
            mapping.append(sum(v<<q for q,v in enumerate(z)))
            scores.append(sum(a*b for a,b in zip(w,z)))
        feasible=set(mapping); mult=len(mapping)//len(feasible)
        require(all(mapping.count(z)==mult for z in feasible),"quotient multiplicity")
        for z in range(1<<m):
            require(enc.is_valid_physical(tuple((z>>q)&1 for q in range(m)))==(z in feasible),"feasible set")
        masks=[sum(1<<q for q,(a,b) in enumerate(edges) if v in (a,b)) for v in range(n)]
        for v,mask in enumerate(masks):
            require(all(mapping[i^(1<<v)]==mapping[i]^mask for i in range(1<<n)),"star action")
            require(all(z^mask in feasible for z in feasible),"star preservation")
        logical=[cmath.exp(1j*GAMMA*x)/math.sqrt(1<<n) for x in scores]
        physical=[0j]*(1<<m)
        for i,z in enumerate(mapping):physical[z]+=logical[i]/math.sqrt(mult)
        for v,mask in enumerate(masks):
            logical=mix(logical,1<<v);physical=mix(physical,mask)
        reduced=[0j]*(1<<m)
        for i,z in enumerate(mapping):reduced[z]+=logical[i]/math.sqrt(mult)
        err=max(abs(a-b) for a,b in zip(reduced,physical))
        leak=sum(abs(a)**2 for i,a in enumerate(physical) if i not in feasible)
        require(err<TOL and leak<TOL and abs(sum(abs(a)**2 for a in physical)-1)<TOL,"quotient control")
        wrong_leak=None
        if enc.cycle_constraints:
            defect=mix(physical,1<<enc.cycle_constraints[0][0])
            wrong_leak=sum(abs(a)**2 for i,a in enumerate(defect) if i not in feasible)
            require(wrong_leak>TOL,"single-edge defect undetected");defects+=1
        results.append({"id":g["id"],"split":g["split"],"feasible_edge_states":len(feasible),
          "logical_quotient_multiplicity":mult,"star_masks":masks,"max_amplitude_discrepancy":err,
          "infeasible_probability":leak,"single_edge_defect_leakage":wrong_leak})
    return {"evidence_class":"ABSTRACT_FEASIBILITY_PRESERVING_STAR_MIXER_CONTROL_ONLY",
       "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(),"fixed_angles":[GAMMA,BETA],
       "cases":results,"single_edge_negative_controls_detected":defects,"test_split_touched":False,
       "qpu_runs":0,"sdk_runs":0,"performance_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    print(json.dumps(packet((root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json").read_text()),indent=2))
