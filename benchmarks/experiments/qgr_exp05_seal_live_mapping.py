#!/usr/bin/env python3
"""Actual live writable mapping prevents strong seal until closed."""
import errno,fcntl,json,mmap,os
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_staged_weighted_scan import scan
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        try:fd=os.memfd_create("qgr-map",os.MFD_ALLOW_SEALING)
        except (AttributeError,OSError) as e:rows.append(dict(shape=shape,supported=False,error=type(e).__name__));continue
        try:
            os.write(fd,w);view=mmap.mmap(fd,len(w),access=mmap.ACCESS_WRITE)
            try:
                try:fcntl.fcntl(fd,fcntl.F_ADD_SEALS,fcntl.F_SEAL_WRITE)
                except OSError as e:assert e.errno==errno.EBUSY
                else:raise AssertionError("writable mapping seal unexpectedly allowed")
                old=view[-1];view[-1]=old^1
                assert scan(Path(f"/proc/self/fd/{fd}"),1024,idx,pin,len(w)) is None
                view[-1]=old
            finally:view.close()
            mask=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL
            fcntl.fcntl(fd,fcntl.F_ADD_SEALS,mask);assert fcntl.fcntl(fd,fcntl.F_GET_SEALS)==mask
            assert scan(Path(f"/proc/self/fd/{fd}"),1024,idx,pin,len(w))
            rows.append(dict(shape=shape,supported=True,live_mapping_seal_busy=True,transient_mutation_denied=True,seal_after_close_mask=mask,restored_pinned_consumption=True))
        finally:os.close(fd)
    return dict(evidence_class="ACTUAL_HOST_SEAL_LIVE_MAPPING",rows=rows,selector_authority=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
