#!/usr/bin/env python3
"""Observable-specific residual budget with bounded odd Chebyshev candidate."""
import json,math
import qgr_exp05_bounded_odd_chebyshev as prior
SIZES=(16,32,64,128,256,512,1024)
TARGETS=(.001,.01,.05)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def params(delta,eps):
    eta=2*math.atanh(delta);k=math.ceil(math.acosh(1/eps)/eta)
    bound=1/math.cosh(k*eta);B=k*math.tanh(k*eta)/delta;s=1/math.sqrt(B*(1+eps))
    require(bound<=eps+1e-14,"degree bound")
    return eta,k,bound,B,s
def packet():
    rows=[]
    for n in SIZES:
        theta=math.pi/(n+1);x=[math.sin(j*theta/2)**2 for j in range(1,n+1)]
        w=[2/(n+1)*math.sin(j*theta)**2 for j in range(1,n+1)]
        contributions=[2/(n+1)*math.cos(j*theta/2)**2 for j in range(1,n+1)]
        zref=n/(n+1)
        require(abs(math.fsum(contributions)-zref)<1e-12 and
                max(abs(a/(4*b)-c) for a,b,c in zip(w,x,contributions))<1e-12,"observable eigenweight identity")
        excluded=0.
        prefix=[0.]
        for c in contributions:excluded+=c/zref;prefix.append(excluded)
        require(prefix[1]>.001,"one omitted mode strict target adverse")
        for target in TARGETS:
            candidates=[]
            for q in range(n):
                mass=prefix[q]
                if mass>=target:break
                eps=(target-mass)/(1-mass)
                eta,k,bound,B,s=params(x[q],eps)
                candidates.append((2*k-1,q,eps,eta,k,bound,B,s))
            deg,q,eps,eta,k,bound,B,s=min(candidates,key=lambda c:(c[0],-c[-1],c[1]))
            delta=x[q];mass=prefix[q];analytic=mass+(1-mass)*bound
            require(analytic<=target+1e-13,"observable budget")
            vals=[prior.polynomial(t,delta,eta,k,bound,s) for t in x]
            residual=[1-t*p/s for t,p in zip(x,vals)]
            require(all(-1e-12<=v<=1+1e-12 for v in residual[:q]),"below-cutoff bounded gain")
            require(max(map(abs,residual[q:]))<=bound+1e-10,"above-cutoff residual")
            scalar=math.fsum(a*p for a,p in zip(w,vals))/(4*s)
            observed=abs(scalar-zref)/zref
            require(observed<=analytic+1e-10,"observable proof vs diagnostic")
            xx=[i/100 for i in range(-100,101)]+[delta,-delta,delta/2,-delta/2,math.sqrt((1+eps)/B)]
            sample=max(abs(prior.polynomial(t,delta,eta,k,bound,s)) for t in xx)
            require(sample<=1+1e-12,"bounded diagnostic")
            uniform=candidates[0][0]
            require(deg<=uniform,"candidate not worse")
            if target==.001:require(q==0 and deg==uniform,"strict budget cannot omit")
            rows.append({"N":n,"relative_observable_target":target,"low_modes_budgeted":q,"low_mode_relative_mass":mass,
                "higher_mode_residual_budget":eps,"analytic_observable_error_bound":analytic,"observed_relative_scalar_error":observed,
                "uniform_degree_same_target":uniform,"cutoff_candidate_degree":deg,"degree_reduction_ratio":uniform/deg,
                "inverse_scale":s,"sampled_max_abs":sample,"phase_sequence":None})
    return {"evidence_class":"ANALYTIC_OBSERVABLE_SPECIFIC_CUTOFF_BUDGET","strict_target_unchanged":.001,
        "relaxed_targets_sensitivity_only":[.01,.05],"rows":rows,"spectral_eigenvalues_per_target":sum(SIZES),
        "strict_single_mode_omission_adverse_controls":len(SIZES),"physical_target":None,"qsvt_phases":None,
        "provider_jobs":0,"qpu_runs":0,"actual_solver_performance_claim":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
