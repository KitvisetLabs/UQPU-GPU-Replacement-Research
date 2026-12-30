#!/usr/bin/env python3
"""Toy checkpoint binds policy cap and exact task scope, not caller expectation."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import H,pin
from qgr_exp05_fragmented_pause_eof_scope import Pauses
from qgr_exp05_incremental_bounded_resistance_sum import incremental
from fractions import Fraction as F
def packet():
    c=[2,2,5,5,5,5,5];idx=[2,3,4,5,6,0,1];op=struct.pack("<7H",*c);task=pin(b"toy-rhs-A")
    rec=struct.pack("<"+"HH"*7,*(z for i in idx for z in (i,c[i])));wire=H.pack(b"QIT1",pin(op),task,len(rec))+rec
    first=wire[:50];old=struct.pack("<4sI32sI",b"QPC1",50,pin(first),2)
    def cap_scope(cap,domain=b"QPC2"):return struct.pack("<4sII32s32sI",domain,50,cap,pin(wire),pin(first),2)
    expected=pin(cap_scope(3))
    def resume(cap):
        f=Pauses(wire[50:],{1,3});buf=bytearray();n=2
        while len(buf)<50:
            b=f.read(min(4,50-len(buf)))
            if b is None:
                n+=1
                if n>cap:return None
            elif not b:return None
            else:buf.extend(b)
        assert pin(first+buf)==pin(wire)
        r=incremental((F(v) for _,v in struct.iter_unpack("<HH",(first+buf)[H.size:])),3)
        return str(F(*r[0]))
    def legacy(cap,declared,expected_pin):return resume(cap) if pin(declared)==expected_pin else None
    assert legacy(3,old,pin(old)) is None and legacy(4,old,pin(old))=="2"
    def scoped(cap,declared,pin_expected):
        return resume(cap) if pin(declared)==pin_expected and declared==cap_scope(cap) else None
    assert scoped(4,cap_scope(4),expected) is None
    assert scoped(4,cap_scope(3),expected) is None
    assert scoped(4,cap_scope(4),pin(cap_scope(4)))=="2"
    return dict(evidence_class="ACTUAL_HOST_PAUSE_CHECKPOINT_POLICY_CAP_SCOPE",legacy_checkpoint_bytes=len(old),scoped_checkpoint_bytes=len(cap_scope(3)),legacy_same_pin_different_cap=True,cap3_denies=True,cap4_passes_unscoped=True,independent_scoped_pin_denies_cap_replacement=True,co_replaced_scoped_pin_revives=True,actual_protected_policy_source=None,simulated_stream_only=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
