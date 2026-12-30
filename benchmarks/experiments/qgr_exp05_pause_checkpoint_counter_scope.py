#!/usr/bin/env python3
"""Toy resumed pause counter: self-rehash is not independent checkpoint."""
import json,struct,hashlib
from fractions import Fraction as F
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec
    def consume(data,start):
        f=Pauses(data,{1,3});b=bytearray();count=start
        while len(b)<len(data):
            v=f.read(min(4,len(data)-len(b)))
            if v is None:
                count+=1
                if count>3:return None,count
            elif not v:return None,count
            else:b.extend(v)
        return bytes(b),count
    first,count=consume(wire[:50],0);assert count==2
    def cp(n):return struct.pack("<4sI32sI",b"QPC1",50,pin(first),n)
    expected=pin(cp(count))
    def resume(checkpoint,expected_pin):
        if pin(checkpoint)!=expected_pin:return None,None
        tag,offset,first_pin,n=struct.unpack("<4sI32sI",checkpoint)
        if (tag,offset,first_pin)!=(b"QPC1",50,pin(first)):return None,None
        last,end=consume(wire[50:],n)
        if last is None or pin(first+last)!=pin(wire):return None,end
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(first+last)[H.size:])),3)
        return str(F(*r[0])),end
    correct=resume(cp(2),expected);altered=resume(cp(0),expected);self_hash=resume(cp(0),pin(cp(0)))
    assert correct==(None,4) and altered==(None,None) and self_hash==("2",2)
    return dict(evidence_class="ACTUAL_HOST_PAUSE_CHECKPOINT_COUNTER_SCOPE",checkpoint_bytes=len(cp(2)),actual_first_pauses=count,correct_resume_cap3_denies=correct[0] is None,independent_expected_pin_denies_reset=altered[0] is None,self_rehashed_reset_false_accept=self_hash[0],actual_total_pauses_if_completed=4,protected_counter_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
