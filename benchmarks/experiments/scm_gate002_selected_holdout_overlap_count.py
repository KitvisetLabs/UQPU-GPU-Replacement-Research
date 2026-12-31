import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    for k in range(5):
        accepted=den=0
        for candidates in itertools.product(rows,repeat=3):
            selected=max(candidates,key=sum)
            if sum(selected)<3:continue
            for fresh in itertools.product((0,1),repeat=4-k):
                den+=1; accepted+=sum(selected[:k]+fresh)>=3
        out.append(dict(overlap=k,accepted=accepted,conditioned=den,ratio=str(Fraction(accepted,den))))
    assert [(r["accepted"],r["conditioned"]) for r in out]==[(13825,44240),(9527,22120),(6251,11060),(3997,5530),(2765,2765)]
    return dict(evidence_class="ACTUAL_HOST_SCM_SELECTED_HOLDOUT_OVERLAP_COUNT",rows=out,stipulated_independent_fair_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
