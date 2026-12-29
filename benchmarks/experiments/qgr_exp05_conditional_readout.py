#!/usr/bin/env python3
"""Conditional ideal independent readout bound, not actual shot/resource count."""
from decimal import Decimal as D, localcontext, ROUND_CEILING
import json
from pathlib import Path
ALPHA=D("0.05"); REL=D("0.001")
def require(ok,msg):
    if not ok:raise ValueError(msg)
def bound(n,t):
    return 2*(-D(n)*t*t/2).exp()
def packet(inputs):
    with localcontext() as ctx:
        ctx.prec=80;rows=[]
        for family,source in inputs.items():
            for r in source["rows"]:
                n=r["N"];s=D(str(r["inverse_scale"]));z=D(n)/D(n+1)
                t=4*s*z*REL
                m=int((2*(2/ALPHA).ln()/(t*t)).to_integral_value(rounding=ROUND_CEILING))
                require(bound(m,t)<=ALPHA and bound(m-1,t)>ALPHA,"decimal threshold")
                require(bound(m//2,t)>ALPHA,"half count negative")
                # Systematic bias is not reduced by independent repetitions.
                require(abs(2*t)>t,"bias negative")
                rows.append({"candidate":family,"N":n,"scale_from_record":str(s),
                    "measurement_mean_absolute_tolerance":str(t),
                    "conditional_sufficient_independent_binary_trials":m,
                    "half_count_confidence_bound":str(bound(m//2,t)),
                    "hypothetical_bias_2t_meets_tolerance":False,
                    "observed_hardware_shots":None,"actual_elapsed_time":None,"energy":None,"cost":None})
        return {"evidence_class":"CONDITIONAL_IDEAL_INDEPENDENT_READOUT_BOUND_ONLY",
             "confidence_target":"0.95","measurement_relative_error_budget_separate_from_polynomial":"0.001",
             "rows":rows,"negative_controls_detected":2*len(rows),"qpu_runs":0,"sdk_runs":0,
             "shot_lower_bound_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]/"results"
    print(json.dumps(packet({name:json.loads((root/file).read_text()) for name,file in
      (("geometric","qgr-exp05-bounded-odd-inverse-2026-12-29.json"),
       ("chebyshev","qgr-exp05-bounded-odd-chebyshev-2026-12-29.json"))}),indent=2))
