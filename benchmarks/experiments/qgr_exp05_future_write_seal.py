#!/usr/bin/env python3
"""Actual Linux future-write seal is weaker than strong write seal."""
import errno,fcntl,json,mmap,os
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_staged_weighted_scan import scan
FUTURE_WRITE=getattr(fcntl,"F_SEAL_FUTURE_WRITE",0x0010) # Linux UAPI
def packet():
    rows=[]
    for shape in PINS:
        _,wire,idx,_=inputs(shape);pin=PINS[shape][0]
        fd=os.memfd_create("qgr-future",os.MFD_ALLOW_SEALING)
        try:
            assert os.write(fd,wire)==len(wire)
            with mmap.mmap(fd,len(wire),access=mmap.ACCESS_WRITE) as old:
                fcntl.fcntl(fd,fcntl.F_ADD_SEALS,FUTURE_WRITE)
                assert fcntl.fcntl(fd,fcntl.F_GET_SEALS)==FUTURE_WRITE
                rejected=[]
                for name,fn in (("pwrite",lambda:os.pwrite(fd,b"x",0)),("new_shared_mapping",lambda:mmap.mmap(fd,len(wire),access=mmap.ACCESS_WRITE))):
                    try:fn()
                    except OSError as exc:assert exc.errno in (errno.EPERM,errno.EACCES);rejected.append(name)
                    else:raise AssertionError(name)
                try:fcntl.fcntl(fd,fcntl.F_ADD_SEALS,fcntl.F_SEAL_WRITE)
                except OSError as exc:assert exc.errno==errno.EBUSY
                else:raise AssertionError("premature strong seal")
                old[-1]=old[-1]^1
                assert os.pread(fd,1,len(wire)-1)!=wire[-1:]
                assert scan(Path(f"/proc/self/fd/{fd}"),1024,idx,pin,len(wire)) is None
                old[-1]=wire[-1]
            strong=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL
            fcntl.fcntl(fd,fcntl.F_ADD_SEALS,strong)
            mask=fcntl.fcntl(fd,fcntl.F_GET_SEALS)
            assert mask==strong|FUTURE_WRITE
            assert scan(Path(f"/proc/self/fd/{fd}"),1024,idx,pin,len(wire))
            rows.append(dict(shape=shape,wire_bytes=len(wire),future_mask=FUTURE_WRITE,blocked=rejected,old_mapping_mutation_observed=True,mutated_consumption_denied=True,strong_mask=mask,restored_exact_consumption=True))
        finally:os.close(fd)
    return dict(evidence_class="ACTUAL_HOST_FUTURE_WRITE_SEAL",rows=rows,qpu_runs=0,selector_authority=False)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
