#!/usr/bin/env python3
"""Toy packed arithmetic: pre/post identity can miss transient read alteration."""
import tempfile,struct,hashlib,json
from pathlib import Path
from fractions import Fraction as F
from qgr_exp05_incremental_bounded_resistance_sum import incremental
def pin(b):return hashlib.sha256(b).hexdigest()
def packet():
    c=[2,2,5,5,5,5,5];order=[2,3,4,5,6,0,1]
    b=struct.pack("<7H",*c);cp=pin(b);expected=pin(struct.pack("<7H",*(c[i] for i in order)))
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"toy";p.write_bytes(b)
        def route(transient,check_consumed):
            h=hashlib.sha256()
            with p.open("r+b",buffering=0) as f:
                assert pin(f.read())==cp
                def values():
                    for i in order:
                        f.seek(i*2)
                        if transient and i==0:
                            f.write(struct.pack("<H",4));f.seek(0)
                        v=f.read(2);h.update(v)
                        if transient and i==0:
                            f.seek(0);f.write(struct.pack("<H",2))
                        yield F(struct.unpack("<H",v)[0])
                res=incremental(values(),16)
                assert res[0]
                f.seek(0);assert pin(f.read())==cp
                return str(F(*res[0])) if not check_consumed or h.hexdigest()==expected else None
        assert route(False,True)=="2"
        assert route(True,False)=="7/4"
        assert route(True,True) is None
    return dict(evidence_class="ACTUAL_HOST_PACKED_OPERATOR_TRANSIENT_SCOPE",pre_post_match=True,unaltered_total="2",transient_wrong_total="7/4",pre_post_only_false_accept=True,independent_expected_ordered_consumption_digest_denied=True,caller_self_rehash_not_independent=True,ordered_digest_generation_and_storage_cost_unbounded=True,strict_inverse_gate_relaxed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
