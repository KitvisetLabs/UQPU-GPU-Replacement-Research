import itertools,json
from fractions import Fraction as F
from scm_gate002_bounded_profile_mixture import packet as prior
def packet():
    a,b=map(F,prior()["rows"][2]["unrestricted"]); ws=(F(1,4),F(3,4))
    boxes=[("both_optional",(F(0),F(1,2)),(F(0),F(1,2))),
           ("only_b_optional",(F(0),F(0)),(F(0),F(1,2))),
           ("only_b_guaranteed",(F(0),F(0)),(F(1,4),F(3,4))),
           ("only_a_guaranteed",(F(1,4),F(1,2)),(F(0),F(0))),
           ("neither_possible",(F(0),F(0)),(F(0),F(0)))]
    rows=[]
    for name,sa,sb in boxes:
        d=[((1-w)*x+w*y,w*y) for w,x,y in itertools.product(ws,sa,sb)]
        possible=max(x for x,_ in d)>0; guaranteed=min(x for x,_ in d)>0
        cond=[n/x for x,n in d if x]
        vals=[(1-w)*a+w*b for w in cond]
        def bd(v):return [str(min(v)),str(max(v))] if v else [None,None]
        rows.append(dict(scope=name,denominator_bounds=bd([x for x,_ in d]),possible_nonzero=possible,guaranteed_nonzero=guaranteed,positive_subset_score_bounds=bd(vals),unconditional_box_score_bounds=bd(vals) if guaranteed else [None,None]))
    assert [(r["denominator_bounds"],r["possible_nonzero"],r["guaranteed_nonzero"],r["positive_subset_score_bounds"]) for r in rows]==[
       (["0","1/2"],True,False,["1507/6320","4083/6320"]),
       (["0","3/8"],True,False,["4083/6320","4083/6320"]),
       (["1/16","9/16"],True,True,["4083/6320","4083/6320"]),
       (["1/16","3/8"],True,True,["1507/6320","1507/6320"]),
       (["0","0"],False,False,[None,None])]
    return dict(evidence_class="ACTUAL_HOST_SCM_NONZERO_SELECTION_ELIGIBILITY",rows=rows,stipulated_source_weights=["1/4","3/4"],extra_filter_independent_within_profile=True,actual_selection_rates=None,measured_mixture_weights=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
