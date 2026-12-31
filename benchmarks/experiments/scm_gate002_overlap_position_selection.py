import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    for k in range(5):
        pre=post=den=0
        for candidates in itertools.product(rows,repeat=3):
            selected=max(candidates,key=sum)
            if sum(selected)<3:continue
            post_selected=tuple(sorted(selected,reverse=True))[:k]
            for fresh in itertools.product((0,1),repeat=4-k):
                den+=1; pre+=sum(selected[:k]+fresh)>=3; post+=sum(post_selected+fresh)>=3
        out.append(dict(overlap=k,predeclared=pre,posthoc=post,conditioned=den,pre_ratio=str(Fraction(pre,den)),post_ratio=str(Fraction(post,den))))
    assert [(r["predeclared"],r["posthoc"],r["conditioned"]) for r in out]==[(13825,13825,44240),(9527,11060,22120),(6251,8295,11060),(3997,5530,5530),(2765,2765,2765)]
    return dict(evidence_class="ACTUAL_HOST_SCM_OVERLAP_POSITION_SELECTION",rows=out,stipulated_independent_fair_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
