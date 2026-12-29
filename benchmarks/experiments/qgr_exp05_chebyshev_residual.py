#!/usr/bin/env python3
"""Classical residual-polynomial candidate, not QSVT realizability."""
import math
import json
SIZES=(16,32,64,128,256,512,1024)
EPS=1e-3
def require(ok,msg):
    if not ok:raise ValueError(msg)
def certify(n,eps):
    # A_N spectrum from open-boundary sine eigenvectors.
    theta=math.pi/(n+1)
    lo=4*math.sin(theta/2)**2;hi=4*math.cos(theta/2)**2
    c=(hi+lo)/(hi-lo); eta=math.acosh(c)
    k=math.ceil(math.acosh(1/eps)/eta)
    bound=1/math.cosh(k*eta); prev=1/math.cosh((k-1)*eta)
    require(bound<=eps and prev>eps,"minimal degree for this bound")
    zref=n/(n+1); terms=[]; masses=[]; residuals=[]
    for j in range(1,n+1):
        t=j*theta; lam=4*math.sin(t/2)**2
        arg=(hi+lo-2*lam)/(hi-lo)
        require(-1-1e-12<=arg<=1+1e-12,"outside spectral interval")
        r=bound*math.cos(k*math.acos(max(-1,min(1,arg))))
        weight=2/(n+1)*math.sin(t)**2
        masses.append(weight);terms.append(weight*(1-r)/lam);residuals.append(abs(r))
    z=math.fsum(terms); err=abs(z-zref)/zref
    require(abs(math.fsum(masses)-1)<1e-12,"sine basis mass")
    require(max(residuals)<=bound+1e-13 and err<=eps+1e-12,"diagnostic bound")
    # Counterexample: degree k-1 violates the uniform residual target at
    # the eigenvalue endpoint, despite any smaller scalar error by luck.
    return {"N":n,"lambda_min":lo,"lambda_max":hi,"residual_degree":k,
            "inverse_polynomial_degree_at_most":k-1,"analytic_uniform_residual_bound_binary64":bound,
            "lower_degree_bound":prev,"spectral_diagnostic_max_residual":max(residuals),
            "approximate_scalar_binary64":z,"exact_scalar":f"{n}/{n+1}","scalar_relative_error":err,
            "qsvt_degree":None,"phase_sequence":None,"native_gate_count":None}
def packet():
    rows=[certify(n,EPS) for n in SIZES]
    return {"evidence_class":"ANALYTIC_RESIDUAL_POLYNOMIAL_AND_CLASSICAL_SPECTRAL_DIAGNOSTIC_ONLY",
            "relative_residual_target_diagnostic_not_comparison_contract":EPS,"rows":rows,
            "lower_degree_endpoint_falsifiers":len(rows),"qpu_runs":0,"sdk_runs":0,
            "timing":None,"energy":None,"cost":None}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
