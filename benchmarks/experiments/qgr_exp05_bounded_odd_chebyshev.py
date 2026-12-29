#!/usr/bin/env python3
"""Bounded odd Chebyshev residual candidate, not phase synthesis."""
import json
import math
from pathlib import Path
SIZES=(16,32,64,128,256,512,1024)
EPS=1e-3
def require(ok,msg):
    if not ok:raise ValueError(msg)
def setup(delta):
    eta=2*math.atanh(delta);k=math.ceil(math.acosh(1/EPS)/eta)
    bound=1/math.cosh(k*eta)
    # |r'(y)|<=B on y in [0,1], via U_{k-1} bound on [-1,c].
    B=k*math.tanh(k*eta)/delta
    s=1/math.sqrt(B*(1+EPS))
    return eta,k,bound,B,s
def polynomial(x,delta,eta,k,bound,s):
    if x==0:return 0.0
    y=x*x; a=delta*delta
    if y<a:
        theta=2*math.asinh(math.sqrt((a-y)/(1-a)))
        # 1-r computed via ratio (cosh arguments <= 8).
        gain=1-math.cosh(k*theta)/math.cosh(k*eta)
    else:
        t=(1+a-2*y)/(1-a)
        require(-1-1e-12<=t<=1+1e-12,"domain")
        gain=1-bound*math.cos(k*math.acos(max(-1,min(1,t))))
    return s*gain/x
def packet(prior):
    old={r["N"]:r for r in prior["rows"]};rows=[]
    for n in SIZES:
        theta=math.pi/(n+1);delta=math.sin(theta/2)**2;eta,k,bound,B,s=setup(delta)
        require(bound<=EPS and 1/math.cosh((k-1)*eta)>EPS,"degree endpoint")
        xcrit=math.sqrt((1+EPS)/B)
        require(4*polynomial(xcrit,delta,eta,k,bound,s)>1,"unsafe scale not detected")
        samples=[i/100 for i in range(-100,101)]+[delta,-delta,delta/2,-delta/2,xcrit,-xcrit]
        vals=[polynomial(x,delta,eta,k,bound,s) for x in samples]
        require(max(map(abs,vals))<=1+1e-12,"bounded diagnostic")
        require(all(abs(polynomial(x,delta,eta,k,bound,s)+polynomial(-x,delta,eta,k,bound,s))<1e-12 for x in samples),"odd diagnostic")
        ts=[];res=[]
        for j in range(1,n+1):
            t=j*theta;x=math.sin(t/2)**2;w=2/(n+1)*math.sin(t)**2
            p=polynomial(x,delta,eta,k,bound,s);ts.append(w*p);res.append(abs(1-x*p/s))
        expect=math.fsum(ts);z=expect/(4*s);zref=n/(n+1)
        require(max(res)<=EPS+1e-12 and abs(z-zref)/zref<=EPS+1e-12,"scalar residual")
        degree=2*k-1
        require(degree<old[n]["odd_polynomial_degree"],"no candidate improvement")
        rows.append({"N":n,"odd_polynomial_degree":degree,"analytic_residual_bound_binary64":bound,
            "derivative_bound_B_binary64":B,"inverse_scale":s,
            "geometric_previous_degree":old[n]["odd_polynomial_degree"],
            "candidate_degree_reduction_ratio":old[n]["odd_polynomial_degree"]/degree,
            "sample_max_abs":max(map(abs,vals)),"scalar_expectation_binary64":expect,
            "scalar_relative_error":abs(z-zref)/zref,"realized_qsvt_degree":None,
            "phase_sequence":None,"native_gate_count":None})
    return {"evidence_class":"ANALYTIC_BOUNDED_ODD_CHEBYSHEV_AND_CLASSICAL_DIAGNOSTIC",
        "diagnostic_relative_residual_target":EPS,"rows":rows,"defect_controls_detected":2*len(rows),
        "qpu_runs":0,"sdk_runs":0,"timing":None,"energy":None,"cost":None}
if __name__=="__main__":
    prior=Path(__file__).resolve().parents[1]/"results/qgr-exp05-bounded-odd-inverse-2026-12-29.json"
    print(json.dumps(packet(json.loads(prior.read_text())),indent=2))
