#!/usr/bin/env python3
"""Two complete authenticated fixture scans, no retained selected moment sets."""
import hashlib,json,math,struct,tempfile,time,tracemalloc
from fractions import Fraction as F
from pathlib import Path
from qgr_exp05_sparse_group_wire import codec,H as WH,G as WG
from qgr_exp05_packed_reference_codec import encode_ref,packed_route,H,R,STRICT
from qgr_exp05_batched_reference_receipt import REC,bytes_output
from qgr_exp05_untraced_reference_tradeoff import PRESSURE,CAP
def pairs(ref,rp,wire,wp,n,bits):
    hr=hashlib.sha256();hw=hashlib.sha256()
    with ref.open("rb") as rf,wire.open("rb") as wf:
        def read(f,h,k):
            raw=f.read(k)
            if len(raw)!=k:raise ValueError("short")
            h.update(raw);return raw
        if H.unpack(read(rf,hr,H.size))!=(b"R161",n):raise ValueError("ref header")
        if WH.unpack(read(wf,hw,WH.size))!=(b"QGR2",n,64,bits,64,(n+63)//64):raise ValueError("wire header")
        for start in range(0,n,64):
            count=min(64,n-start)
            if WG.unpack(read(wf,hw,WG.size))!=(start,count):raise ValueError("wire index")
            sf=struct.unpack("<d",read(wf,hw,8))[0]
            if not math.isfinite(sf) or sf<0 or (sf==0 and math.copysign(1,sf)<0):raise ValueError("scale")
            scale=F.from_float(sf)
            for j in range(start,start+count):
                a,b=R.unpack(read(rf,hr,R.size))
                if b==0 or math.gcd(a,b)!=1:raise ValueError("canonical")
                code=int.from_bytes(read(wf,hw,bits//8),"little",signed=True) if sf else 0
                if abs(code)>2**(bits-1)-1:raise ValueError("code")
                q=scale*code;yield j,q,q-F(a,b)
        if rf.read(1) or wf.read(1) or hr.hexdigest()!=rp or hw.hexdigest()!=wp:raise ValueError("digest/extent")
def run(ref,rp,wire,wp,n,idx,bits,out,pin,hook=lambda:None):
    try:
        right=er=F(0)
        for j,q,e in pairs(ref,rp,wire,wp,n,bits):right+=(n-j)*q;er+=(n-j)*e
    except ValueError:return None
    hook()
    try:f=out.open("xb")
    except FileExistsError:return None
    good=False
    try:
        with f:
            left=prefix=el=ep=F(0);k=0
            for j,q,e in pairs(ref,rp,wire,wp,n,bits):
                left+=(j+1)*q;prefix+=(n-j)*q;el+=(j+1)*e;ep+=(n-j)*e
                if k<len(idx) and j==idx[k]:
                    v=((n-j)*left+(j+1)*(right-prefix))/(n+1);err=((n-j)*el+(j+1)*(er-ep))/(n+1);x=float(v)
                    f.write(REC.pack(x,abs(err)+abs(F.from_float(x)-v)<=STRICT));k+=1
            if k!=len(idx):return None
        h=hashlib.sha256();size=0
        with out.open("rb") as f:
            while chunk:=f.read(64):h.update(chunk);size+=len(chunk)
        if size!=len(idx)*REC.size or h.hexdigest()!=pin:return None
        good=True;return size
    except ValueError:return None
    finally:
        if not good:out.unlink()
def packet():
    rows=[];n=2048;bits=56;b=[F((-1)**i*(1+i%11),997) if n//4<=i<3*n//4 else F(0) for i in range(n)]
    raw=encode_ref(b);w=codec(b,64,bits,64);rp=hashlib.sha256(raw).hexdigest();wp=hashlib.sha256(w).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        r=Path(tmp)/"r";p=Path(tmp)/"w";o=Path(tmp)/"out";r.write_bytes(raw);p.write_bytes(w)
        for count in (128,512):
            idx=[i*n//count for i in range(count)];expected=bytes_output(packed_route(r,rp,w,wp,n,idx,bits));pin=hashlib.sha256(expected).hexdigest()
            tracemalloc.start()
            try:
                pressure=bytearray(PRESSURE);t=time.perf_counter_ns();size=run(r,rp,p,wp,n,idx,bits,o,pin);elapsed=time.perf_counter_ns()-t;_,peak=tracemalloc.get_traced_memory()
            finally:tracemalloc.stop();del pressure
            assert size==len(expected) and o.read_bytes()==expected;o.unlink()
            assert run(r,rp,p,wp,n,idx,bits,o,pin,lambda:p.write_bytes(w[:-1])) is None and not o.exists();p.write_bytes(w)
            assert run(r,rp,p,wp,n,idx,bits,o,"0"*64) is None and not o.exists()
            rows.append(dict(selected=count,scans=2,input_bytes_read=2*(len(raw)+len(w)),output_bytes=size,same_exact_output=True,traced_peak_bytes=peak,diagnostic_cap_fits=peak<=CAP,instrumented_ns=elapsed,mutation_between_scans_denied=True,wrong_output_digest_cleanup=True))
    return dict(evidence_class="ACTUAL_HOST_TWO_PASS_REFERENCE_RECEIPT",rows=rows,pressure_fixture_bytes=PRESSURE,synthetic_traced_cap_bytes=CAP,cap_enforced=False,fixture_expected_output_outside_trace=True,physical_memory_peak=None,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
