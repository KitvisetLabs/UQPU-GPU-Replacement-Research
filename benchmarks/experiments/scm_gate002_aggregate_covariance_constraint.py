import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4)
    pos=(F(0),F(1,16));neg=(-F(1,16),F(0))
    rows=[]
    def cov(r,s,band):return max(-r*s,r+s-1-r*s,band[0]),min(r,s)-r*s if min(r,s)-r*s<band[1] else band[1]
    aa,bb=cov(a,sa,pos),cov(b,sb,neg)
    assert aa==pos and bb==neg
    for minimum in (F(1,2),F(5,8),F(3,4)):
        lo,hi=max(F(1,4),(minimum-sa)/(sb-sa)),F(3,4)
        for cl,ch in ((-F(1),F(1)),(F(0),F(0)),(F(1,64),F(1,32)),(F(1,32),F(1,16)),(F(1,8),F(1,4))):
            candidates={lo,hi}
            for i in (0,1):
                slope=bb[i]-aa[i]
                if slope:
                    for c in (cl,ch):candidates.add((c-aa[i])/slope)
            vals=[];valid=[]
            for w in sorted(candidates):
                if not lo<=w<=hi:continue
                cmin=max(cl,(1-w)*aa[0]+w*bb[0]);cmax=min(ch,(1-w)*aa[1]+w*bb[1])
                if cmin>cmax:continue
                d=(1-w)*sa+w*sb
                base=(1-w)*a*sa+w*b*sb
                if d:vals.extend(((base+cmin)/d,(base+cmax)/d));valid.append(w)
            rows.append(dict(minimum_support=str(minimum),stipulated_aggregate_within_profile_covariance=[str(cl),str(ch)],feasible_weight_bounds=list(map(str,(min(valid),max(valid)))) if valid else [None,None],score_bounds=list(map(str,(min(vals),max(vals)))) if vals else [None,None]))
    assert rows[0]["score_bounds"]==["761/1580","19917/31600"]
    assert rows[1]["score_bounds"]==["3439/6320","19127/31600"]
    assert rows[3]["feasible_weight_bounds"]==["1/2","1/2"]
    assert rows[8]["score_bounds"]==[None,None]
    assert all(r["score_bounds"]==[None,None] for r in rows[10:])
    return dict(evidence_class="ACTUAL_HOST_SCM_AGGREGATE_COVARIANCE_CONSTRAINT",rows=rows,profile_covariance_intervals=[["0","1/16"],["-1/16","0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
