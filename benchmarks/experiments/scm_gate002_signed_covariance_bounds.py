import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4)
    zero=(F(0),F(0));pos=(F(0),F(1,16));neg=(-F(1,16),F(0));strict=(F(1,8),F(1,4));impossible=(-F(1,4),-F(1,8))
    rows=[]
    for minimum in (F(1,2),F(5,8),F(3,4)):
        lo,hi=max(F(1,4),(minimum-sa)/(sb-sa)),F(3,4)
        def joint(r,s,band):return max(F(0),r+s-1,r*s+band[0]),min(r,s,r*s+band[1])
        for label,ca,cb in (("independent",zero,zero),("A positive B negative",pos,neg),("A negative B positive",neg,pos),("both positive",pos,pos),("both negative",neg,neg),("strict positive A",strict,zero),("infeasible negative A",impossible,zero)):
            vals=[]
            aa,bb=joint(a,sa,ca),joint(b,sb,cb)
            valid=aa[0]<=aa[1] and bb[0]<=bb[1]
            if lo<=hi and valid:
                for w in (lo,hi):
                    d=(1-w)*sa+w*sb
                    if d:vals.extend([((1-w)*aa[i]+w*bb[i])/d for i in (0,1)])
            interval=[min(vals),max(vals)] if vals else None
            rows.append(dict(minimum_support=str(minimum),case=label,profile_covariance_intervals=[list(map(str,ca)),list(map(str,cb))],joint_feasible=valid,support_feasible=lo<=hi,score_bounds=list(map(str,interval)) if interval else [None,None]))
    assert all(rows[i]["score_bounds"]==[None,None] for i in (6,13,*range(14,21)))
    assert all(rows[i]["joint_feasible"] for i in (5,12))
    for o in (0,7):
        ref=list(map(F,rows[o]["score_bounds"]))
        positive=list(map(F,rows[o+3]["score_bounds"]))
        negative=list(map(F,rows[o+4]["score_bounds"]))
        assert positive[0]==ref[0] and positive[1]>ref[1]
        assert negative[0]<ref[0] and negative[1]==ref[1]
    return dict(evidence_class="ACTUAL_HOST_SCM_SIGNED_COVARIANCE_BOUNDS",rows=rows,stipulated_selection=["1/4","3/4"],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
