#!/usr/bin/env python3
"""Actual sealed memfd wire snapshot, exact consumed output, mutation denial."""
import os,fcntl,json,errno
from pathlib import Path
from qgr_exp05_input_observation_pin import inputs
from qgr_exp05_independent_digest_admission import PINS
from qgr_exp05_staged_weighted_scan import scan
def packet():
    rows=[]
    for shape in PINS:
        _,w,idx,m=inputs(shape);pin=PINS[shape][0]
        try:fd=os.memfd_create("qgr-wire",os.MFD_ALLOW_SEALING)
        except (AttributeError,OSError) as e:rows.append(dict(shape=shape,supported=False,error=type(e).__name__));continue
        try:
            os.write(fd,w);mask=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL
            fcntl.fcntl(fd,fcntl.F_ADD_SEALS,mask);assert fcntl.fcntl(fd,fcntl.F_GET_SEALS)==mask
            path=Path(f"/proc/self/fd/{fd}");before=scan(path,1024,idx,pin,len(w));assert before
            rejected=[]
            for name,fn in (("pwrite",lambda:os.pwrite(fd,b"x",0)),("grow",lambda:os.ftruncate(fd,len(w)+1)),("shrink",lambda:os.ftruncate(fd,len(w)-1))):
                try:fn()
                except OSError as e:assert e.errno==errno.EPERM;rejected.append(name)
                else:raise AssertionError(name)
            after=scan(path,1024,idx,pin,len(w));assert before==after
            rows.append(dict(shape=shape,supported=True,seal_mask=mask,wire_bytes=len(w),mutations_rejected=rejected,same_consumed_output=True))
        finally:os.close(fd)
    return dict(evidence_class="ACTUAL_HOST_SEALED_WIRE_SNAPSHOT",rows=rows,selector_authority=False,native_devices=0,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
