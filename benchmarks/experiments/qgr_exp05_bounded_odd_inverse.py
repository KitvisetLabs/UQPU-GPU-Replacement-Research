#!/usr/bin/env python3
"""Bounded odd inverse candidate; diagnostic of impractical degree."""
import math
import json
SIZES=(16,32,64,128,256,512,1024)
EPS=1e-3
def require(ok,msg):
    if not ok:raise ValueError(msg)
def polynomial(x,d):
    if x==0:return 0.0
    require(abs(x)<=1,"domain")
    gain=1.0 if abs(x)==1 else -math.expm1(d*math.log1p(-x*x))
    return gain/(math.sqrt(d)*x)
def packet():
    rows=[]
    for n in SIZES:
        theta=math.pi/(n+1); delta=math.sin(theta/2)**2
        logq=math.log1p(-delta*delta)
        d=math.ceil(math.log(EPS)/logq)
        c=1/math.sqrt(d); bound=math.exp(d*logq)
        require(bound<=EPS*(1+1e-12),"residual target")
        require(math.exp((d//2)*logq)>EPS,"half degree defect")
        xcrit=c
        require(2*polynomial(xcrit,d)>1,"bad scaling defect")
        xs=[i/100 for i in range(-100,101)]+[delta,-delta,c,-c]
        require(all(abs(polynomial(x,d))<=1+1e-12 for x in xs),"boundedness diagnostic")
        require(all(abs(polynomial(x,d)+polynomial(-x,d))<=1e-12 for x in xs),"odd diagnostic")
        weights=[]; terms=[]; residual=[]
        for k in range(1,n+1):
            t=k*theta;x=math.sin(t/2)**2
            w=2/(n+1)*math.sin(t)**2
            p=polynomial(x,d)
            weights.append(w);terms.append(w*p);residual.append(abs(1-x*p/c))
        expectation=math.fsum(terms);z=expectation/(4*c);zref=n/(n+1)
        require(abs(math.fsum(weights)-1)<1e-12,"spectral weights")
        require(max(residual)<=EPS+1e-12 and abs(z-zref)/zref<=EPS+1e-12,"scalar diagnostic")
        rows.append({"N":n,"delta_A_over_4":delta,"geometric_terms":d,"odd_polynomial_degree":2*d-1,
           "inverse_scale":c,"analytic_residual_bound_binary64":bound,
           "sampled_max_abs":max(abs(polynomial(x,d)) for x in xs),
           "scalar_expectation_binary64":expectation,"reconstructed_scalar":z,
           "scalar_relative_error":abs(z-zref)/zref,"max_spectral_residual":max(residual),
           "phase_sequence":None,"realized_qsvt_degree":None,"native_gate_count":None,"physical_qubits":None})
    return {"evidence_class":"BOUNDED_ODD_POLYNOMIAL_ANALYTIC_AND_CLASSICAL_DIAGNOSTIC_ONLY",
        "diagnostic_relative_residual_target":EPS,"rows":rows,
        "defect_controls_detected":2*len(rows),"qpu_runs":0,"sdk_runs":0,"timing":None,"energy":None,"cost":None}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
