import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    rows=[]
    for sa,sb,minimum in ((F(1,2),F(1,2),F(1,2)),(F(1,4),F(3,4),F(1,2)),(F(1,4),F(3,4),F(5,8)),(F(1,4),F(3,4),F(3,4))):
        lo,hi=F(1,4),F(3,4)
        if sb>sa:lo=max(lo,(minimum-sa)/(sb-sa))
        def joint(r,s,e):
            return max(F(0),r+s-1,r*s-e),min(r,s,r*s+e)
        prev=None
        for eps in (F(0),F(1,64),F(1,16),F(1)):
            vals=[]
            aa,bb=joint(a,sa,eps),joint(b,sb,eps)
            if lo<=hi:
                for w in (lo,hi):
                    d=(1-w)*sa+w*sb
                    if d:vals.extend([((1-w)*aa[i]+w*bb[i])/d for i in (0,1)])
            interval=[min(vals),max(vals)] if vals else None
            if interval and prev:assert interval[0]<=prev[0]<=prev[1]<=interval[1]
            if interval and eps==0 and lo==hi:assert interval[0]==interval[1]
            prev=interval
            rows.append(dict(stipulated_selection=[str(sa),str(sb)],minimum_support=str(minimum),covariance_band=str(eps),score_bounds=list(map(str,interval)) if interval else [None,None]))
    assert rows[3]["score_bounds"]==["923/12640","10987/12640"]
    assert rows[7]["score_bounds"]==["2503/6320","559/632"]
    assert rows[11]["score_bounds"]==["7509/15800","3439/3950"]
    assert all(r["score_bounds"]==[None,None] for r in rows[12:])
    return dict(evidence_class="ACTUAL_HOST_SCM_JOINT_COVARIANCE_BAND",rows=rows,actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
