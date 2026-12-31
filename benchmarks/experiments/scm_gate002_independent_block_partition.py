import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    cases=[(0,(1,1,1,1)),(0,(2,1,1)),(0,(2,2)),(0,(3,1)),(0,(4,)),(1,(1,1,1)),(1,(2,1)),(1,(3,)),(2,(1,1)),(2,(2,)),(3,(1,)),(4,())]
    for k,blocks in cases:
        num=den=0
        for candidates in itertools.product(rows,repeat=3):
            selected=max(candidates,key=sum)
            if sum(selected)<3:continue
            for bits in itertools.product((0,1),repeat=len(blocks)):
                den+=1; num+=sum(selected[:k])+sum(a*b for a,b in zip(blocks,bits))>=3
        out.append(dict(overlap=k,blocks=list(blocks),num=num,den=den,ratio=str(Fraction(num,den))))
    assert [(r["num"],r["den"]) for r in out]==[(13825,44240),(8295,22120),(2765,11060),(5530,11060),(2765,5530),(9527,22120),(5019,11060),(2765,5530),(6251,11060),(2765,5530),(3997,5530),(2765,2765)]
    return dict(evidence_class="ACTUAL_HOST_SCM_INDEPENDENT_BLOCK_PARTITION",rows=out,stipulated_synthetic_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
