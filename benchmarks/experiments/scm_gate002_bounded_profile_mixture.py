import json
from fractions import Fraction as F
from scm_gate002_block_specific_bias import packet as prior
def packet():
    rows=prior()["rows"]; results=[]
    for k,blocks in ((0,[2,2]),(0,[3,1]),(1,[2,1]),(2,[1,1])):
        def find(ps):
            [r]=[r for r in rows if r["overlap"]==k and r["blocks"]==blocks and r["stipulated_ps"]==ps]
            return F(r["weighted_num"],r["weighted_den"])
        a,b=find(["1/4","3/4"]),find(["3/4","1/4"])
        def checked(lo,hi):
            if not F(0)<=lo<=hi<=F(1):return [None,None]
            v=[(1-w)*a+w*b for w in (lo,hi)]
            return [str(min(v)),str(max(v))]
        results.append(dict(overlap=k,blocks=blocks,unrestricted=checked(F(0),F(1)),conditional_bounded=checked(F(1,4),F(3,4)),invalid=checked(F(3,4),F(1,4))))
    assert [x["conditional_bounded"] for x in results]==[["3/16","3/16"],["3/8","5/8"],["2151/6320","3439/6320"],["735/1264","735/1264"]]
    assert all(x["invalid"]==[None,None] for x in results)
    return dict(evidence_class="ACTUAL_HOST_SCM_BOUNDED_PROFILE_MIXTURE",rows=results,stipulated_mixture_range=["1/4","3/4"],measured_mixture_weights=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
