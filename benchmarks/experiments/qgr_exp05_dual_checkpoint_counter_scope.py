#!/usr/bin/env python3
"""Toy dual cumulative counters: independent pause and requested-byte caps."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from fractions import Fraction as F
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec
    def consume(data,bc,pc):
        f=Pauses(data,{1,3});buf=bytearray()
        while True:
            k=1 if len(buf)==len(data) else min(4,len(data)-len(buf))
            if bc+k>117:return None,"byte",bc,pc
            bc+=k;b=f.read(k)
            if b is None:
                pc+=1
                if pc>3:return None,"pause",bc,pc
            elif not b:return (bytes(buf),"complete",bc,pc) if len(buf)==len(data) else (None,"short",bc,pc)
            else:buf.extend(b)
    first,_,bc,pc=consume(wire[:50],0,0);assert (bc,pc)==(59,2)
    def cp(b,p):return struct.pack("<4sIII32s32sII",b"QDC1",50,117,3,pin(wire),pin(first),b,p)
    expected=pin(cp(bc,pc))
    def resume(checkpoint,expect):
        if pin(checkpoint)!=expect:return None,"pin"
        domain,offset,cap,pauses,full,prev,b,p=struct.unpack("<4sIII32s32sII",checkpoint)
        assert (domain,offset,cap,pauses,full,prev)==(b"QDC1",50,117,3,pin(wire),pin(first))
        last,reason,_,_=consume(wire[50:],b,p)
        if last is None:return None,reason
        assert pin(first+last)==pin(wire)
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(first+last)[H.size:])),3)
        return str(F(*r[0])),"complete"
    outcomes={}
    for name,b,p in (("correct",59,2),("byte_reset",0,2),("pause_reset",59,0),("both_reset",0,0)):
        d=cp(b,p);outcomes[name]=dict(result=resume(d,pin(d))[0],disposition=resume(d,pin(d))[1],independent_pin_disposition=resume(d,expected)[1])
    assert outcomes["correct"]["disposition"]=="pause" and outcomes["byte_reset"]["disposition"]=="pause"
    assert outcomes["pause_reset"]["disposition"]=="byte" and outcomes["both_reset"]["result"]=="2"
    assert all(outcomes[k]["independent_pin_disposition"]=="pin" for k in ("byte_reset","pause_reset","both_reset"))
    return dict(evidence_class="ACTUAL_HOST_DUAL_CHECKPOINT_COUNTER_SCOPE",checkpoint_bytes=len(cp(bc,pc)),rows=outcomes,individual_reset_other_cap_denies=True,co_reset_self_rehash_revives=True,protected_counters=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
