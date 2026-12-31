import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    rows=[]
    for sa,sb,minimum in ((F(1,2),F(1,2),F(1,2)),(F(1,2),F(1,2),F(9,16)),(F(1,4),F(3,4),F(1,2)),(F(1,4),F(3,4),F(5,8)),(F(1,4),F(3,4),F(3,4))):
        lo,hi=F(1,4),F(3,4)
        if sb>sa:lo=max(lo,(minimum-sa)/(sb-sa))
        elif sa<minimum:lo,hi=F(1),F(0)
        def bounds(vals):return [str(min(vals)),str(max(vals))] if vals else [None,None]
        joint=[]; indep=[]
        if lo<=hi:
            for w in (lo,hi):
                d=(1-w)*sa+w*sb
                if d:
                    joint.extend([((1-w)*max(F(0),a+sa-1)+w*max(F(0),b+sb-1))/d,((1-w)*min(a,sa)+w*min(b,sb))/d])
                    indep.append(((1-w)*a*sa+w*b*sb)/d)
        rows.append(dict(stipulated_selection=[str(sa),str(sb)],minimum_support=str(minimum),feasible_source_range=[str(lo),str(hi)] if lo<=hi else [None,None],joint_score_bounds=bounds(joint),independent_score_bounds=bounds(indep)))
    assert [r["joint_score_bounds"] for r in rows]==[["923/12640","10987/12640"],[None,None],["2503/6320","559/632"],["7509/15800","3439/3950"],[None,None]]
    return dict(evidence_class="ACTUAL_HOST_SCM_JOINT_INCLUSION_SUPPORT",rows=rows,stipulated_source_weights=["1/4","3/4"],actual_selection_rates=None,actual_joint_dependency=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
