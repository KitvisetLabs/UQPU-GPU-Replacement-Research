import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    for k in range(5):
        ind=ni=shared=ns=0
        for candidates in itertools.product(rows,repeat=3):
            selected=max(candidates,key=sum)
            if sum(selected)<3:continue
            pre=sum(selected[:k])
            for fresh in itertools.product((0,1),repeat=4-k):
                ni+=1; ind+=pre+sum(fresh)>=3
            for nuisance in ((0,1) if k<4 else (0,)):
                ns+=1; shared+=pre+(4-k)*nuisance>=3
        out.append(dict(overlap=k,independent_num=ind,independent_den=ni,shared_num=shared,shared_den=ns,independent_ratio=str(Fraction(ind,ni)),shared_ratio=str(Fraction(shared,ns))))
    assert [(r["independent_num"],r["independent_den"],r["shared_num"],r["shared_den"]) for r in out]==[(13825,44240,2765,5530),(9527,22120,2765,5530),(6251,11060,2765,5530),(3997,5530,3997,5530),(2765,2765,2765,2765)]
    return dict(evidence_class="ACTUAL_HOST_SCM_SHARED_NUISANCE_HOLDOUT",rows=out,stipulated_synthetic_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
