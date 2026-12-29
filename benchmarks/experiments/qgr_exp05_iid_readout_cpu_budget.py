#!/usr/bin/env python3
"""Conditional iid readout throughput needed to match measured host scalar latency."""
import hashlib,json
from decimal import Decimal as D,localcontext,ROUND_CEILING
from pathlib import Path
def require(ok,msg):
    if not ok:raise ValueError(msg)
def packet(necessary_raw,sufficient_raw,cpu_raw):
    with localcontext() as ctx:
        ctx.prec=80
        lower=json.loads(necessary_raw,parse_float=D);upper=json.loads(sufficient_raw,parse_float=D);cpu=json.loads(cpu_raw,parse_float=D)
        require(lower["confidence_per_hypothesis"]=="0.95" and upper["confidence_target"]=="0.95"
                and upper["measurement_relative_error_budget_separate_from_polynomial"]=="0.001","scope")
        require(cpu["evidence_class"]=="ACTUAL_SHARED_HOST_EXP05_CPU_SCALAR_DIAGNOSTIC_ONLY" and cpu["gpu_runs"]==cpu["qpu_runs"]==0,"CPU scope")
        ss={(x["candidate"],x["N"]):x for x in upper["rows"]};ct={x["N"]:x for x in cpu["rows"]};rows=[]
        for a in lower["rows"]:
            key=(a["candidate"],a["N"]);b=ss[key];c=ct[a["N"]]
            lo=a["conditional_necessary_iid_binary_trials"];hi=b["conditional_sufficient_independent_binary_trials"]
            require(type(lo) is int and type(hi) is int and 0<lo<=hi and hi==a["previous_conditional_sufficient_trials"],"exact bounds")
            accepted=D(c["accepted_thomas_task"]["median_ns"]);tail=D(c["accepted_thomas_task"]["p95_batch_mean_ns"])
            analytic=D(c["closed_form_accepted_scalar"]["median_ns"])
            def rate(trials,ns):
                require(ns>0,"positive latency")
                r=int((D(trials)*D(10)**9/ns).to_integral_value(rounding=ROUND_CEILING))
                require(D(r)*ns>=D(trials)*D(10)**9 and D(r-1)*ns<D(trials)*D(10)**9,"integer ceiling")
                return r
            ar=rate(lo,accepted);sr=rate(hi,accepted);tr=rate(lo,tail);cr=rate(lo,analytic)
            require(D(ar//2)*accepted<D(lo)*D(10)**9,"half throughput adverse")
            require(tr<=ar<=cr and ar<=sr,"baseline order")
            rows.append({"candidate":key[0],"N":key[1],"necessary_trials_exact":lo,"sufficient_trials_exact":hi,
                "actual_accepted_thomas_median_ns":str(accepted),"actual_accepted_thomas_p95_batch_mean_ns":str(tail),
                "actual_closed_form_median_ns":str(analytic),"minimum_aggregate_trials_per_second_for_thomas_median":str(ar),
                "minimum_aggregate_trials_per_second_for_thomas_p95":str(tr),
                "minimum_aggregate_trials_per_second_for_closed_form_median":str(cr),
                "sufficient_plan_trials_per_second_for_thomas_median":str(sr),
                "max_serial_ns_per_necessary_trial_zero_overhead":str(accepted/D(lo)),
                "hypothetical_1e9_aggregate_trials_per_second_necessary_seconds":str(D(lo)/D(10)**9)})
        return {"evidence_class":"CONDITIONAL_IID_READOUT_CPU_LATENCY_BREAK_EVEN_DIAGNOSTIC",
            "measurement_relative_budget_separate_from_polynomial":"0.001","confidence":"0.95","rows":rows,
            "necessary_sha256":hashlib.sha256(necessary_raw).hexdigest(),"sufficient_sha256":hashlib.sha256(sufficient_raw).hexdigest(),
            "cpu_raw_sha256":hashlib.sha256(cpu_raw).hexdigest(),"ceiling_checks":4*len(rows),
            "half_throughput_adverse_controls":len(rows),"actual_quantum_throughput":None,"actual_qpu_runs":0,
            "universal_quantum_query_lower_bound":False,"hardware_advantage_claim":False}
if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]/"results"
    print(json.dumps(packet((root/"qgr-exp05-iid-readout-lower-bound-2026-12-29.json").read_bytes(),
        (root/"qgr-exp05-conditional-readout-2026-12-29.json").read_bytes(),
        (root/"qgr-exp05-host-cpu-scalar-baseline-2026-12-29.json").read_bytes()),indent=2))
