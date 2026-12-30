#!/usr/bin/env python3
"""Exact signed first moments certify selected coordinate error, not whole output."""
import json,time
from fractions import Fraction as F
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_sparse_group_wire import codec,decode
from qgr_exp05_manufactured_exact_bound import green,apply,sub
from qgr_exp05_groupwise_scalar_certificate import coefficient
def selected_moments(error,indices):
    n=len(error);left=right=F(0);saved={};wanted=set(indices)
    for j,e in enumerate(error):
        left+=(j+1)*e;right+=(n-j)*e
        if j in wanted:saved[j]=(left,right)
    return [((n-i)*saved[i][0]+(i+1)*(right-saved[i][1]))/(n+1) for i in indices]
def packet():
    rows=[];strict=F(1,10**12)
    for shape in PINS:
        b,_,indices,_=inputs(shape);n=len(b);ref=green(b)
        for bits in (8,32,56):
            w=codec(b,64,bits,64);q=decode(w,n,64,bits,64);expected=green(q);assert apply(expected)==q
            start=time.perf_counter_ns();errors=sub(q,b);mom=selected_moments(errors,indices);elapsed=time.perf_counter_ns()-start
            exact=[];bounds=[]
            for i,x in zip(indices,mom):
                assert x==expected[i]-ref[i]==sum(coefficient(n,i,j)*e for j,e in enumerate(errors))
                rounding=F.from_float(float(expected[i]))-expected[i]
                actual=abs(x+rounding);bound=abs(x)+abs(rounding)
                assert actual==abs(F.from_float(float(expected[i]))-ref[i])<=bound
                exact.append(actual);bounds.append(bound)
            rows.append(dict(shape=shape,bits=bits,coordinates=len(indices),wire_bytes=len(w),signed_certified=sum(v<=strict for v in bounds),exact_pass=sum(v<=strict for v in exact),max_bound=float(max(bounds)),max_error=float(max(exact)),reference_elements_read=n,certificate_compute_ns=elapsed))
    # Same max magnitude and zero signed sum but different placement; cannot substitute group sum.
    a=[F(1),F(-1)]+[F(0)]*62;b=[F(-1),F(1)]+[F(0)]*62
    assert sum(a)==sum(b)==0 and max(map(abs,a))==max(map(abs,b))
    aa,bb=selected_moments(a,[32])[0],selected_moments(b,[32])[0]
    assert aa!=bb and aa==-bb
    return dict(evidence_class="ACTUAL_HOST_SIGNED_MOMENT_CERTIFICATE",rows=rows,zero_sum_control=dict(sum_a=0,sum_b=0,value_a=str(aa),value_b=str(bb)),reference_input_required=True,full_inverse_certified=False,canonical_heldout_touched=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
