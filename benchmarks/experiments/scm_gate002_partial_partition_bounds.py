import json
from fractions import Fraction
from scm_gate002_independent_block_partition import packet as prior
def packet():
    rows=prior()["rows"]
    def bound(label,predicate):
        possible=[Fraction(r["num"],r["den"]) for r in rows if predicate(r)]
        return dict(scope=label,candidates=len(possible),lower=str(min(possible)) if possible else None,upper=str(max(possible)) if possible else None)
    out=[bound("k0_any",lambda r:r["overlap"]==0),
         bound("k0_two_blocks",lambda r:r["overlap"]==0 and len(r["blocks"])==2),
         bound("k0_at_least_three",lambda r:r["overlap"]==0 and len(r["blocks"])>=3),
         bound("k1_any",lambda r:r["overlap"]==1),
         bound("k2_any",lambda r:r["overlap"]==2),
         bound("k0_or_k1_exactly_two",lambda r:r["overlap"] in (0,1) and len(r["blocks"])==2),
         bound("inconsistent_k3_two",lambda r:r["overlap"]==3 and len(r["blocks"])==2)]
    assert [(r["candidates"],r["lower"],r["upper"]) for r in out]==[(5,"1/4","1/2"),(2,"1/4","1/2"),(2,"5/16","3/8"),(3,"1361/3160","1/2"),(2,"1/2","893/1580"),(3,"1/4","1/2"),(0,None,None)]
    return dict(evidence_class="ACTUAL_HOST_SCM_PARTIAL_PARTITION_BOUNDS",rows=out,candidate_mixture_weights=None,stipulated_synthetic_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
