import itertools,json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"])
    ws=(F(1,4),F(3,4))
    boxes=[("equal_fixed",(F(1,2),F(1,2)),(F(1,2),F(1,2))),
    ("overlap_ordered",(F(1,4),F(1,2)),(F(1,2),F(3,4))),
    ("symmetric",(F(1,4),F(3,4)),(F(1,4),F(3,4))),
    ("possibly_empty",(F(0),F(1,2)),(F(0),F(1,2))),
    ("invalid_order",(F(3,4),F(1,4)),(F(1,4),F(3,4)))]
    rows=[]
    for label,sa,sb in boxes:
        valid=all(F(0)<=x[0]<=x[1]<=F(1) for x in (sa,sb))
        corners=[]
        if valid:
            for w,x,y in itertools.product(ws,sa,sb):
                d=(1-w)*x+w*y
                corners.append(w*y/d if d else None)
        defined=bool(corners) and all(c is not None for c in corners)
        bounds=[min(corners),max(corners)] if defined else None
        scores=[(1-w)*a+w*b for w in bounds] if bounds else None
        rows.append(dict(scope=label,selected_weight_bounds=list(map(str,bounds)) if bounds else [None,None],score_bounds=list(map(str,scores)) if scores else [None,None],zero_denominator_possible=bool(corners) and any(c is None for c in corners),valid_box=valid))
    assert [(r["selected_weight_bounds"],r["score_bounds"]) for r in rows]==[
      (["1/4","3/4"],["2151/6320","3439/6320"]),
      (["1/4","9/10"],["2151/6320","19127/31600"]),
      (["1/10","9/10"],["8823/31600","19127/31600"]),
      ([None,None],[None,None]),([None,None],[None,None])]
    return dict(evidence_class="ACTUAL_HOST_SCM_SELECTION_INTERVAL_SCOPE",rows=rows,stipulated_source_weights=["1/4","3/4"],extra_filter_independent_within_profile=True,actual_selection_rates=None,measured_mixture_weights=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
