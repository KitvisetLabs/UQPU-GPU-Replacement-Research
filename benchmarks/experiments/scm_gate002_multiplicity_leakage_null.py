#!/usr/bin/env python3
"""SCM-GATE-002 synthetic ordinary-label multiplicity and leakage controls."""
import json,math,random
from fractions import Fraction as F
def tail(n,k,m):
    p=F(1,k)
    return sum(F(math.comb(n,i))*p**i*(1-p)**(n-i) for i in range(m,n+1))
def packet():
    n,k,m,d=12,4,7,16;alpha=F(1,20);p=tail(n,k,m)
    independent=1-(1-p)**d;bonf=min(x for x in range(1,n+1) if d*tail(n,k,x)<=alpha)
    corrected=1-(1-tail(n,k,bonf))**d
    assert p<alpha and independent>alpha and d*tail(n,k,bonf)<=alpha
    trials=6000;rng=random.Random(91002);fixed=searched=corrected_hits=primed=leaked=0
    for _ in range(trials):
        targets=[rng.randrange(k) for _ in range(n)]
        scores=[sum(rng.randrange(k)==x for x in targets) for _ in range(d)]
        fixed+=scores[0]>=m;searched+=max(scores)>=m;corrected_hits+=max(scores)>=bonf
        primed+=sum(x==0 for x in targets)>=m
        leaked+=sum(x==x for x in targets)>=m
    rates={name:v/trials for name,v in (("fixed",fixed),("searched",searched),("corrected",corrected_hits),("primed",primed),("ordinary_target_leak",leaked))}
    assert abs(rates["fixed"]-float(p))<.015 and abs(rates["primed"]-float(p))<.015
    assert abs(rates["searched"]-float(independent))<.025 and abs(rates["corrected"]-float(corrected))<.015
    assert rates["ordinary_target_leak"]==1
    return dict(evidence_class="ACTUAL_HOST_SCM_SYNTHETIC_DECODER_MULTIPLICITY_NULL",trials=trials,seed=91002,n=n,labels=k,independent_decoders=d,unadjusted_hits=m,exact_single_tail=str(p),exact_single_probability=float(p),exact_independent_search_probability=float(independent),exact_perfectly_correlated_search_probability=float(p),bonferroni_hits=bonf,exact_corrected_independent_probability=float(corrected),bonferroni_upper=float(d*tail(n,k,bonf)),simulated_counts=dict(fixed=fixed,searched=searched,corrected=corrected_hits,primed=primed,ordinary_target_leak=leaked),simulated_rates=rates,scm_evidence_state="E0/E1_CONTROL_ONLY",actual_sensing=False,actual_communication=False,entity_identified=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
