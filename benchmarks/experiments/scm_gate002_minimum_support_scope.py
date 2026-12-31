import itertools,json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    grid=[(F(w,16),F(x,16),F(y,16)) for w,x,y in itertools.product(range(4,13),range(9),range(9))]
    rows=[]
    for minimum in (F(1,4),F(3,8),F(7,16),F(1,2),F(9,16)):
        qs=[]
        for w,x,y in grid:
            den=(1-w)*x+w*y
            if den>=minimum:
                qs.append(w*y/den)
        bounds=[max(F(0),1-F(3,8)/minimum),min(F(1),F(3,8)/minimum)] if minimum<=F(1,2) else None
        if bounds:
            assert min(qs)==bounds[0] and max(qs)==bounds[1]
        else:assert not qs
        rows.append(dict(stipulated_minimum_support=str(minimum),grid_feasible=len(qs),selected_weight_bounds=list(map(str,bounds)) if bounds else [None,None],score_bounds=[str((1-w)*a+w*b) for w in bounds] if bounds else [None,None]))
    assert [r["selected_weight_bounds"] for r in rows]==[["0","1"],["0","1"],["1/7","6/7"],["1/4","3/4"],[None,None]]
    assert rows[2]["score_bounds"]==["375/1264","743/1264"]
    return dict(evidence_class="ACTUAL_HOST_SCM_MINIMUM_SUPPORT_SCOPE",rows=rows,grid_denominator=16,stipulated_independent_extra_filter=True,actual_selection_rates=None,measured_mixture_weights=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
