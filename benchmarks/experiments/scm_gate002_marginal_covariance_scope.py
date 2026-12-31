import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    sa,sb=F(1,4),F(3,4);rows=[]
    for w in (F(1,2),F(5,8),F(3,4)):
        d=(1-w)*sa+w*sb;r=(1-w)*a+w*b
        base=(1-w)*a*sa+w*b*sb
        between=w*(1-w)*(b-a)*(sb-sa)
        assert base-r*d==between
        low,high=-w/16,(1-w)/16
        for label,kind,cl,ch in (("unrestricted","within",-F(1),F(1)),("within zero","within",F(0),F(0)),("marginal zero","marginal",F(0),F(0)),("marginal band","marginal",-F(1,64),F(1,64)),("within positive band","within",F(1,64),F(1,32))):
            shift=between if kind=="marginal" else F(0)
            cmin=max(low,cl-shift);cmax=min(high,ch-shift)
            feasible=cmin<=cmax
            rows.append(dict(stipulated_source_weight=str(w),inclusion_mass=str(d),marginal_score=str(r),between_profile_covariance=str(between),case=label,within_covariance_bounds=list(map(str,(cmin,cmax))) if feasible else [None,None],marginal_covariance_bounds=list(map(str,(cmin+between,cmax+between))) if feasible else [None,None],selected_score_bounds=list(map(str,((base+cmin)/d,(base+cmax)/d))) if feasible else [None,None]))
    assert rows[2]["selected_score_bounds"]==rows[7]["selected_score_bounds"]==[None,None]
    assert rows[12]["selected_score_bounds"]==[rows[12]["marginal_score"]]*2
    assert all(rows[i]["marginal_covariance_bounds"][0]==rows[i]["between_profile_covariance"] for i in (1,6,11))
    return dict(evidence_class="ACTUAL_HOST_SCM_MARGINAL_COVARIANCE_SCOPE",rows=rows,profile_covariance_intervals=[["0","1/16"],["-1/16","0"]],actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
