#!/usr/bin/env python3
"""Necessary two-point bound for restricted unknown-mean iid binary estimator."""
import json
from decimal import Decimal as D,localcontext,ROUND_CEILING
from pathlib import Path
ALPHA=D("0.05")
def require(x,msg):
    if not x:raise ValueError(msg)
def affinity(p,q):
    return (p*q).sqrt()+((1-p)*(1-q)).sqrt()
def required(mu,t):
    # Both hypotheses must be possible and disjoint target intervals.
    lower=mu-2*t;upper=mu+2*t
    require(-1<lower<upper<1 and upper-lower>2*t and t>0,"invalid hypotheses")
    p=(1+lower)/2;q=(1+upper)/2
    rho=affinity(p,q);require(0<rho<1,"affinity")
    target=1-(1-2*ALPHA)**2
    n=int((target.ln()/(2*rho.ln())).to_integral_value(rounding=ROUND_CEILING))
    require((2*n*rho.ln()).exp()<=target and (2*(n-1)*rho.ln()).exp()>target,"necessary threshold")
    return n,rho
def packet(prior):
    with localcontext() as ctx:
        ctx.prec=100;rows=[]
        for r in prior["rows"]:
            n=r["N"];s=D(r["scale_from_record"]);z=D(n)/D(n+1);t=D(r["measurement_mean_absolute_tolerance"])
            mu=4*s*z;minimum,rho=required(mu,t)
            upper=r["conditional_sufficient_independent_binary_trials"]
            require(minimum<=upper,"inconsistent same-model bounds")
            # For overlapping target intervals successful estimation need
            # not distinguish hypotheses; never apply the same proof.
            close_lo=mu-t/2;close_hi=mu+t/2
            require(close_hi-close_lo<=2*t,"overlap counterexample")
            rows.append({"candidate":r["candidate"],"N":n,"center_mean":str(mu),"absolute_tolerance":str(t),
                "conditional_necessary_iid_binary_trials":minimum,
                "previous_conditional_sufficient_trials":upper,
                "affinity":str(rho),"observed_hardware_shots":None,"cost":None,"energy":None})
        return {"evidence_class":"CONDITIONAL_IID_UNKNOWN_MEAN_TWO_POINT_NECESSARY_BOUND",
            "confidence_per_hypothesis":"0.95","rows":rows,
            "previous_integer_falsifiers":len(rows),"overlap_hypothesis_counterexamples":len(rows),
            "universal_quantum_query_lower_bound":False,"qpu_runs":0}
if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/"results/qgr-exp05-conditional-readout-2026-12-29.json"
    print(json.dumps(packet(json.loads(path.read_text())),indent=2))
