#!/usr/bin/env python3
"""Fixed-angle accepted mass per synthetic basis-count proxy, not throughput."""
import hashlib
import json
from pathlib import Path
WEIGHTS=(1,5,10)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def packet(basis_raw,accept_raw):
    b=json.loads(basis_raw);a=json.loads(accept_raw)
    require(b["manifest_sha256"]==a["manifest_sha256"],"manifest mismatch")
    require(b["test_split_touched"] is a["test_split_touched"] is False,"test boundary")
    rows=[];counter=0
    byid={x["id"]:x for x in a["cases"]}
    for r in b["rows"]:
        quality=byid[r["id"]]
        metrics=[]
        for w in WEIGHTS:
            values={}
            for method in ("ordinary","star"):
                count=sum(v*(w if k=="cx" else 1) for k,v in r[method]["synthetic_basis_counts"].items())
                require(count>0,"zero count")
                aq=quality[method]["accepted_quality_probability"]
                values[method]={"synthetic_weighted_basis_count":count,"accepted_probability":aq,
                    "accepted_mass_per_proxy_unit":aq/count}
            star_higher=values["star"]["accepted_mass_per_proxy_unit"]>values["ordinary"]["accepted_mass_per_proxy_unit"]
            if quality["star"]["feasible_probability"]>quality["ordinary"]["feasible_probability"]+1e-10 and not star_higher:
                counter+=1
            metrics.append({"cx_weight":w,**values,"star_proxy_higher":star_higher})
        rows.append({"id":r["id"],"split":r["split"],"metrics":metrics})
    return {"evidence_class":"FIXED_ANGLE_SYNTHETIC_BASIS_QUALITY_PROXY_ONLY",
        "source_sha256":{"basis":hashlib.sha256(basis_raw.encode()).hexdigest(),"acceptance":hashlib.sha256(accept_raw.encode()).hexdigest()},
        "rows":rows,"higher_feasibility_not_higher_proxy_countercases":counter,"new_statevectors":0,"qpu_runs":0,
        "physical_cost_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]/"results"
    print(json.dumps(packet((root/"qgr-exp00-synthetic-basis-control-2026-12-29.json").read_text(),
        (root/"qgr-exp00-qiskit-acceptance-contrast-2026-12-29.json").read_text()),indent=2))
