#!/usr/bin/env python3
"""Actual byte-level grouped wire encoding with canonical header and strict decoded error."""
import json,struct,hashlib,math
from fractions import Fraction as F
from qgr_exp05_rhs_quantization_sweep import exact_case
from qgr_exp05_manufactured_exact_bound import apply,green,inf,sub
from qgr_exp05_serialized_scale import stored_scale
H=struct.Struct("<4sIIBBH"); G=struct.Struct("<II"); SCALE={32:"f",64:"d"}
def encode(b,group,bits,sb):
    n=len(b);count=math.ceil(n/group);qmax=2**(bits-1)-1
    out=bytearray(H.pack(b"QGR1",n,group,bits,sb,count))
    for i in range(0,n,group):
        block=b[i:i+group];s=stored_scale(inf(block)/qmax,sb)
        if s==0:raise ValueError("scale")
        out.extend(G.pack(i,len(block)));out.extend(struct.pack("<"+SCALE[sb],float(s)))
        for v in block:out.extend(max(-qmax,min(qmax,round(v/s))).to_bytes(bits//8,"little",signed=True))
    return bytes(out)
def decode(data,n,group,bits,sb):
    if len(data)<H.size or H.unpack_from(data)!=(b"QGR1",n,group,bits,sb,math.ceil(n/group)):raise ValueError("header")
    pos=H.size;out=[];qmax=2**(bits-1)-1
    for i in range(0,n,group):
        count=min(group,n-i);size=G.size+sb//8+count*bits//8
        if pos+size>len(data) or G.unpack_from(data,pos)!=(i,count):raise ValueError("index/extent")
        pos+=G.size;v=struct.unpack_from("<"+SCALE[sb],data,pos)[0];pos+=sb//8
        if not math.isfinite(v) or v<=0:raise ValueError("scale")
        s=F.from_float(v)
        for _ in range(count):
            q=int.from_bytes(data[pos:pos+bits//8],"little",signed=True);pos+=bits//8
            if abs(q)>qmax:raise ValueError("code")
            out.append(s*q)
    if pos!=len(data):raise ValueError("trailing")
    return out
def packet():
    rows=[]
    for n in (512,1024):
        norm=max(F((i+1)*(n-i),2) for i in range(n))
        for shape in ("smooth","alternating"):
            x,b=exact_case(n,shape)
            for group in (16,64,n):
                for bits,sb in ((8,64),(32,32),(56,32),(56,64)):
                    wire=encode(b,group,bits,sb);q=decode(wire,n,group,bits,sb);y=green(q)
                    r=inf(sub(q,b));e=inf(sub(y,x));assert apply(y)==q and e<=norm*r
                    count=math.ceil(n/group);assert len(wire)==H.size+count*(G.size+sb//8)+n*bits//8
                    rows.append(dict(n=n,shape=shape,group=group,code_bits=bits,scale_bits=sb,wire_bytes=len(wire),header_index_bytes=H.size+count*G.size,sha256=hashlib.sha256(wire).hexdigest(),residual_inf=float(r),forward_inf=float(e),bound=float(norm*r),strict_joint_1e12=max(r,e)<=F(1,10**12)))
    _,b=exact_case(512,"alternating");wire=encode(b,16,56,64);bad={"truncated":wire[:-1],"trailing":wire+b"x","bad_index":wire[:H.size]+b"\xff"+wire[H.size+1:],"zero_scale":wire[:H.size+G.size]+bytes(8)+wire[H.size+G.size+8:]}
    rejects=[]
    for name,data in bad.items():
        try:decode(data,512,16,56,64)
        except ValueError:rejects.append(name)
        else:raise AssertionError(name)
    # In-range code tampering may parse; external trusted digest is separate.
    altered=bytearray(wire);altered[-1]^=1;altered[-2]^=1
    q=decode(bytes(altered),512,16,56,64)
    assert q!=decode(wire,512,16,56,64)
    return dict(evidence_class="ACTUAL_HOST_GROUPED_WIRE_CODEC",rows=rows,structural_rejects=rejects,valid_shape_tamper_requires_trusted_digest=True,strict_inverse_gate_relaxed=False,qpu_runs=0,gpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
