#!/usr/bin/env python3
"""Batched selected certificates trade repeated scans for bounded output staging."""
import hashlib,json,struct,tempfile,time,tracemalloc
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec
from qgr_exp05_packed_reference_codec import encode_ref,packed_route
from qgr_exp05_streamed_reference_certificate import stream
from qgr_exp05_untraced_reference_tradeoff import PRESSURE,CAP
REC=struct.Struct("<d?")
def bytes_output(o):return b"".join(REC.pack(x,y) for x,y in zip(*o))
def batch(ref,rp,wire,wp,n,idx,bits,group,out,pin):
    scans=0
    try:
        f=out.open("xb")
    except FileExistsError:return None
    good=False
    try:
        with f:
            for off in range(0,len(idx),group):
                got=stream(ref,rp,wire,wp,n,idx[off:off+group],bits);scans+=1
                if not got:return None
                f.write(bytes_output(got[0]))
        h=hashlib.sha256();size=0
        with out.open("rb") as f:
            while chunk:=f.read(64):h.update(chunk);size+=len(chunk)
        if size!=len(idx)*REC.size or h.hexdigest()!=pin:return None
        good=True;return dict(scans=scans,output_bytes=size,sha256=h.hexdigest())
    finally:
        if not good:out.unlink()
def packet():
    rows=[];n=2048;bits=56
    b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,bits,64);rp=hashlib.sha256(raw).hexdigest();wp=hashlib.sha256(w).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);p.write_bytes(w)
        for count in (128,512):
            idx=[i*n//count for i in range(count)];expected=bytes_output(packed_route(r,rp,w,wp,n,idx,bits));pin=hashlib.sha256(expected).hexdigest()
            for size in (16,32):
                tracemalloc.start()
                try:
                    pressure=bytearray(PRESSURE);start=time.perf_counter_ns();got=batch(r,rp,p,wp,n,idx,bits,size,o,pin);elapsed=time.perf_counter_ns()-start;_,peak=tracemalloc.get_traced_memory()
                finally:tracemalloc.stop();del pressure
                assert got and o.read_bytes()==expected;o.unlink()
                rows.append(dict(selected=count,batch_size=size,scans=got["scans"],input_bytes_read=(len(raw)+len(w))*got["scans"],output_bytes=got["output_bytes"],same_exact_output=True,traced_peak_bytes=peak,diagnostic_cap_fits=peak<=CAP,instrumented_ns=elapsed))
            assert batch(r,rp,p,wp,n,idx,bits,16,o,"0"*64) is None and not o.exists()
            o.write_bytes(b"unowned");assert batch(r,rp,p,wp,n,idx,bits,16,o,pin) is None and o.read_bytes()==b"unowned";o.unlink()
    return dict(evidence_class="ACTUAL_HOST_BATCHED_REFERENCE_RECEIPT",rows=rows,pressure_fixture_bytes=PRESSURE,synthetic_traced_cap_bytes=CAP,cap_enforced=False,fixture_expected_output_retained_outside_trace=True,wrong_output_digest_cleanup=True,collision_preserved=True,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
