import itertools,json
from fractions import Fraction
def packet():
    rows=list(itertools.product((0,1),repeat=4)); out=[]
    cases=[(0,(2,2)),(0,(3,1)),(1,(2,1)),(2,(1,1))]
    for k,blocks in cases:
        for p in (1,2,3):
            num=den=0
            for candidates in itertools.product(rows,repeat=3):
                selected=max(candidates,key=sum)
                if sum(selected)<3:continue
                for bits in itertools.product((0,1),repeat=len(blocks)):
                    w=1
                    for bit in bits:w*=p if bit else 4-p
                    den+=w; num+=w*(sum(selected[:k])+sum(a*b for a,b in zip(blocks,bits))>=3)
            out.append(dict(overlap=k,blocks=list(blocks),stipulated_block_p=str(Fraction(p,4)),weighted_num=num,weighted_den=den,ratio=str(Fraction(num,den))))
    assert [r["weighted_num"] for r in out]==[2765,11060,24885,11060,22120,33180,9527,20076,31647,13223,25004,35343]
    assert all(r["weighted_den"]==44240 for r in out)
    assert [out[i]["ratio"] for i in (1,4,7,10)]==["1/4","1/2","717/1580","893/1580"]
    return dict(evidence_class="ACTUAL_HOST_SCM_BLOCK_BIAS_SENSITIVITY",rows=out,stipulated_synthetic_bits=True,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
