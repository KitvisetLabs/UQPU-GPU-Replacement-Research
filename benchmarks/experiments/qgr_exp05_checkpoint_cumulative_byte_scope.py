#!/usr/bin/env python3
"""Toy cumulative requested-byte checkpoint, not protected resource state."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from fractions import Fraction as F
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec
    def consume(data,start,cap):
        f=Pauses(data,{1,3});buf=bytearray();n=start
        while True:
            k=1 if len(buf)==len(data) else min(4,len(data)-len(buf))
            if n+k>cap:return None,n
            n+=k;b=f.read(k)
            if b is None:continue
            if not b:return (bytes(buf),n) if len(buf)==len(data) else (None,n)
            buf.extend(b)
    first,count=consume(wire[:50],0,117);assert count==59
    def cp(n):return struct.pack("<4sII32s32sI",b"QBC1",50,117,pin(wire),pin(first),n)
    expected=pin(cp(count))
    def resume(b,expect):
        if pin(b)!=expect:return None,None
        domain,offset,cap,full,prior,n=struct.unpack("<4sII32s32sI",b)
        if (domain,offset,cap,full,prior)!=(b"QBC1",50,117,pin(wire),pin(first)):return None,None
        last,end=consume(wire[50:],n,cap)
        if last is None or pin(first+last)!=pin(wire):return None,end
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(first+last)[H.size:])),3)
        return str(F(*r[0])),end
    good=resume(cp(59),expected);bad=resume(cp(0),expected);false=resume(cp(0),pin(cp(0)))
    assert good==(None,117) and bad==(None,None) and false==("2",59)
    return dict(evidence_class="ACTUAL_HOST_CHECKPOINT_CUMULATIVE_BYTE_SCOPE",checkpoint_bytes=len(cp(count)),first_requested_bytes=count,correct_resume_cap117_denies=True,independent_expected_pin_rejects_reset=True,self_rehashed_reset_false_accept=True,actual_requested_bytes_if_completed=118,protected_counter_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
