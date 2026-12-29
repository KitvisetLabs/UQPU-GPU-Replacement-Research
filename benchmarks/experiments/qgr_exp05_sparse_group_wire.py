#!/usr/bin/env python3
"""Zero-group omission and exact sparse RHS independent from frozen b=e1."""
import json,struct,math
from fractions import Fraction as F
from qgr_exp05_manufactured_exact_bound import green,apply,inf,sub
from qgr_exp05_grouped_wire_codec import H,G,SCALE,encode
from qgr_exp05_serialized_scale import stored_scale
def codec(b,group,bits,sb):
    n=len(b);count=math.ceil(n/group);qmax=2**(bits-1)-1
    out=bytearray(H.pack(b"QGR2",n,group,bits,sb,count))
    for i in range(0,n,group):
        chunk=b[i:i+group];out.extend(G.pack(i,len(chunk)))
        if not any(chunk):out.extend(struct.pack("<"+SCALE[sb],0));continue
        s=stored_scale(inf(chunk)/qmax,sb)
        assert s>0;out.extend(struct.pack("<"+SCALE[sb],float(s)))
        for v in chunk:out.extend(max(-qmax,min(qmax,round(v/s))).to_bytes(bits//8,"little",signed=True))
    return bytes(out)
def decode(w,n,group,bits,sb):
    if len(w)<H.size or H.unpack_from(w)!=(b"QGR2",n,group,bits,sb,math.ceil(n/group)):raise ValueError("header")
    p=H.size;out=[];qmax=2**(bits-1)-1
    for i in range(0,n,group):
        count=min(group,n-i)
        if p+G.size+sb//8>len(w) or G.unpack_from(w,p)!=(i,count):raise ValueError("index")
        p+=G.size;s=struct.unpack_from("<"+SCALE[sb],w,p)[0];p+=sb//8
        if not math.isfinite(s) or s<0 or (s==0 and math.copysign(1,s)<0):raise ValueError("scale")
        if s==0:out.extend([F(0)]*count);continue
        if p+count*bits//8>len(w):raise ValueError("extent")
        for _ in range(count):
            q=int.from_bytes(w[p:p+bits//8],"little",signed=True);p+=bits//8
            if abs(q)>qmax:raise ValueError("code")
            out.append(F.from_float(s)*q)
    if p!=len(w):raise ValueError("trailing")
    return out
def packet():
    rows=[]
    for n in (512,1024):
        # Separate localized shape, never frozen b=e1. A second nonzero region defeats full zero-group assumption.
        for shape in ("dipole","fractional-two-region"):
            b=[F(0)]*n;b[n//4]=F(1,128);b[n//4+1]=-F(1,128)
            if shape=="fractional-two-region":b[3*n//4]=F(1,333);b[3*n//4+1]=-F(1,777)
            x=green(b);assert apply(x)==b
            for group in (16,64,n):
                for bits in (8,32,56):
                    w=codec(b,group,bits,64);q=decode(w,n,group,bits,64);y=green(q);r=inf(sub(q,b));e=inf(sub(y,x))
                    assert apply(y)==q and e<=max(F((i+1)*(n-i),2) for i in range(n))*r
                    zeros=sum(not any(b[i:i+group]) for i in range(0,n,group))
                    dense=H.size+math.ceil(n/group)*(G.size+8)+n*bits//8
                    rows.append(dict(n=n,shape=shape,group=group,bits=bits,zero_groups=zeros,wire_bytes=len(w),dense_layout_bytes=dense,strict_joint_1e12=max(r,e)<=F(1,10**12),forward_inf=float(e),residual_inf=float(r)))
    b=[F(0)]*512;b[128]=F(1,128);w=codec(b,16,8,64)
    try:encode(b,16,8,64)
    except ValueError:old_reject=True
    else:raise AssertionError("old codec must reject zero-group scale")
    for corrupt in (w+b"x",w[:-1]):
        try:decode(corrupt,512,16,8,64)
        except ValueError:pass
        else:raise AssertionError("extent")
    assert any(r["zero_groups"] and r["wire_bytes"]<r["dense_layout_bytes"] for r in rows)
    assert any(not r["strict_joint_1e12"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_SPARSE_GROUP_WIRE",rows=rows,old_codec_zero_group_rejected=old_reject,strict_inverse_gate_relaxed=False,frozen_b_e1_changed=False,qpu_runs=0)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
