import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4)
    rows=[]
    for minimum in (F(1,2),F(5,8),F(3,4)):
        lo,hi=max(F(1,4),(minimum-sa)/(sb-sa)),F(3,4)
        def joint(r,s,e):return max(F(0),r+s-1,r*s-e),min(r,s,r*s+e)
        for ea,eb in ((F(0),F(0)),(F(1,16),F(0)),(F(0),F(1,16)),(F(1,16),F(1,16)),(F(1),F(0)),(F(0),F(1))):
            vals=[]
            aa,bb=joint(a,sa,ea),joint(b,sb,eb)
            if lo<=hi:
                for w in (lo,hi):
                    d=(1-w)*sa+w*sb
                    if d:vals.extend([((1-w)*aa[i]+w*bb[i])/d for i in (0,1)])
            interval=[min(vals),max(vals)] if vals else None
            rows.append(dict(minimum_support=str(minimum),profile_covariance_bands=[str(ea),str(eb)],score_bounds=list(map(str,interval)) if interval else [None,None]))
    for offset in (0,6):
        small=[list(map(F,rows[offset+i]["score_bounds"])) for i in range(4)]
        assert all(small[3][0]<=small[i][0]<=small[0][0]<=small[0][1]<=small[i][1]<=small[3][1] for i in (1,2))
        assert small[1]!=small[2]
    assert rows[3]["score_bounds"]==["10669/25280","22287/31600"]
    assert rows[9]["score_bounds"]==["32007/63200","22287/31600"]
    assert all(r["score_bounds"]==[None,None] for r in rows[12:])
    return dict(evidence_class="ACTUAL_HOST_SCM_PROFILE_COVARIANCE_BAND",rows=rows,stipulated_selection=["1/4","3/4"],stipulated_source_weight=["1/4","3/4"],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
