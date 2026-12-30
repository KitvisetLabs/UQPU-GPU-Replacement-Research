#!/usr/bin/env python3
"""Toy checkpoint semantic lower bound insufficient for authentic counters."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from fractions import Fraction as F
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec;first=wire[:50]
    def cp(b,p):return struct.pack("<4sIII32s32sII",b"QDC1",50,117,3,pin(wire),pin(first),b,p)
    expected=pin(cp(59,2))
    def resume(checkpoint,expect):
        if pin(checkpoint)!=expect:return None,"pin"
        domain,offset,cap,pauses,full,prev,b,p=struct.unpack("<4sIII32s32sII",checkpoint)
        if (domain,offset,cap,pauses,full,prev)!=(b"QDC1",50,117,3,pin(wire),pin(first)):return None,"scope"
        if b<offset+1 or b>cap or p>pauses:return None,"semantic"
        f=Pauses(wire[50:],{1,3});buf=bytearray()
        while True:
            k=1 if len(buf)==50 else min(4,50-len(buf))
            if b+k>cap:return None,"byte"
            b+=k;x=f.read(k)
            if x is None:
                p+=1
                if p>pauses:return None,"pause"
            elif not x:break
            else:buf.extend(x)
        if pin(first+buf)!=pin(wire):return None,"digest"
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(first+buf)[H.size:])),3)
        return str(F(*r[0])),"complete"
    rows={}
    for n,b,p in (("correct",59,2),("zero",0,0),("offset_only",50,0),("plausible_lower",51,0)):
        d=cp(b,p);rows[n]=dict(self_rehash=resume(d,pin(d)),independent_pin=resume(d,expected))
    assert rows["correct"]["self_rehash"]==(None,"pause")
    assert rows["zero"]["self_rehash"]==rows["offset_only"]["self_rehash"]==(None,"semantic")
    assert rows["plausible_lower"]["self_rehash"]==("2","complete") and rows["plausible_lower"]["independent_pin"]==(None,"pin")
    return dict(evidence_class="ACTUAL_HOST_CHECKPOINT_SEMANTIC_COUNTER_SCOPE",rows=rows,lower_bound_not_provenance=True,protected_counters=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
