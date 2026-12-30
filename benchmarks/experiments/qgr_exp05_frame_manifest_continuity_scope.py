#!/usr/bin/env python3
"""Toy individually valid manifest pin does not establish continuous history."""
import json,struct
from qgr_exp05_scoped_transcript_stream_cap import pin
def packet():
    rows=[b"ABC",b"DEFG",b"HIJ"];identity=b"toy-A"
    wire=b"".join(struct.pack(">IH",i,len(b))+b for i,b in enumerate(rows))
    def manifest(epoch):return struct.pack(">I",epoch)+identity+wire
    p,n,skip=map(manifest,(1,2,3))
    def valid(m,expected):return pin(m)==expected
    def chain(a,b,ap,bp):
        return valid(a,ap) and valid(b,bp) and int.from_bytes(b[:4],"big")==int.from_bytes(a[:4],"big")+1
    assert chain(p,n,pin(p),pin(n))
    assert valid(skip,pin(skip)) and not chain(p,skip,pin(p),pin(skip))
    assert not chain(n,n,pin(n),pin(n))
    assert chain(n,skip,pin(n),pin(skip)) and not chain(n,skip,pin(p),pin(skip))
    return dict(evidence_class="ACTUAL_HOST_FRAME_MANIFEST_CONTINUITY_SCOPE",manifest_bytes=len(p),valid_individual_skip_denied_by_continuity=True,repeated_epoch_denied=True,caller_replaced_prior_and_next_revives_alternate_chain=True,independent_prior_pin_denies=True,protected_source=None,qpu_runs=0,strict_inverse_gate_relaxed=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
