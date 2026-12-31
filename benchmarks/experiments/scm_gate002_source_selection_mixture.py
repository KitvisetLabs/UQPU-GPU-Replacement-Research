import json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    r=prior()["rows"][2]
    a,b=(F(x) for x in r["unrestricted"])
    assert (a,b)==(F(1507,6320),F(4083,6320))
    def conditional(w,sa,sb):
        d=(1-w)*sa+w*sb
        return w*sb/d if d else None
    rows=[]
    for sa,sb in ((F(1,2),F(1,2)),(F(1,4),F(3,4)),(F(3,4),F(1,4)),(F(0),F(0))):
        ws=[conditional(w,sa,sb) for w in (F(1,4),F(3,4))]
        scores=[(1-w)*a+w*b if w is not None else None for w in ws]
        rows.append(dict(stipulated_extra_selection=[str(sa),str(sb)],selected_weights=[str(w) if w is not None else None for w in ws],conditional_scores=[str(s) if s is not None else None for s in scores]))
    assert [(x["selected_weights"],x["conditional_scores"]) for x in rows]==[
       (["1/4","3/4"],["2151/6320","3439/6320"]),
       (["1/2","9/10"],["559/1264","19127/31600"]),
       (["1/10","1/2"],["8823/31600","559/1264"]),
       ([None,None],[None,None])]
    return dict(evidence_class="ACTUAL_HOST_SCM_SOURCE_SELECTION_MIXTURE",rows=rows,stipulated_source_weights=["1/4","3/4"],extra_filter_independent_within_profile=True,actual_selection_rates=None,measured_mixture_weights=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
