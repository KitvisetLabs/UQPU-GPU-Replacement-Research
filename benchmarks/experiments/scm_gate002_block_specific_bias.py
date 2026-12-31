import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    cases=[(0,(2,2)),(0,(3,1)),(1,(2,1)),(2,(1,1))]
    for k,blocks in cases:
        for ps in itertools.product((1,3),repeat=2):
            num=den=0
            for candidates in itertools.product(rows,repeat=3):
                selected=max(candidates,key=sum)
                if sum(selected)<3:continue
                for bits in itertools.product((0,1),repeat=2):
                    w=1
                    for bit,p in zip(bits,ps):w*=p if bit else 4-p
                    den+=w; num+=w*(sum(selected[:k])+sum(a*b for a,b in zip(blocks,bits))>=3)
            out.append(dict(overlap=k,blocks=list(blocks),stipulated_ps=[str(Fraction(p,4)) for p in ps],weighted_num=num,weighted_den=den,ratio=str(Fraction(num,den))))
    assert [r["weighted_num"] for r in out]==[2765,8295,8295,24885,11060,11060,33180,33180,9527,10549,28581,31647,13223,25725,25725,35343]
    assert all(r["weighted_den"]==44240 for r in out)
    return dict(evidence_class="ACTUAL_HOST_SCM_BLOCK_SPECIFIC_BIAS",rows=out,unknown_mixture_weights=None,stipulated_synthetic_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
