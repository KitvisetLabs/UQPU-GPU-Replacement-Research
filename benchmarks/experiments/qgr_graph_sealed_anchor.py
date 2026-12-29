#!/usr/bin/env python3
"""Linux sealed checkpoint head immutable bytes not monotonic freshness."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head,gate
from qgr_graph_scoped_resume import resume
import errno,fcntl,json,os,tempfile
from pathlib import Path
MASK=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL
def seal(head):
    raw=json.dumps(head,sort_keys=True,separators=(",",":")).encode()
    fd=os.memfd_create("synthetic-head",os.MFD_ALLOW_SEALING)
    os.write(fd,raw);fcntl.fcntl(fd,fcntl.F_ADD_SEALS,MASK)
    assert fcntl.fcntl(fd,fcntl.F_GET_SEALS)==MASK
    return fd
def read(fd):
    return json.loads(os.pread(fd,os.fstat(fd).st_size,0)) if fd is not None else None
def deny_mutations(fd):
    codes=[]
    for fn in (lambda:os.pwrite(fd,b"x",0),lambda:os.ftruncate(fd,os.fstat(fd).st_size+1),lambda:os.ftruncate(fd,1)):
        try:fn()
        except OSError as e:assert e.errno==errno.EPERM;codes.append(e.errno)
        else:raise AssertionError("sealed mutation accepted")
    return codes
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    old,ot,op=make(m,records,2,"old-attempt");new,nt,np=make(m,records,3,"new-attempt")
    a=seal(expected_head(old));b=seal(expected_head(new));rows=[]
    try:
        denied=deny_mutations(a)+deny_mutations(b)
        for case,body,tag,prefix,selected,want in [
            ("current-selected",new,nt,np,b,"resumed-whole-host-receipt"),
            ("old-checkpoint-current-selected",old,ot,op,b,"blocked-freshness"),
            ("unknown-selector",new,nt,np,None,"blocked-unknown-head"),
            ("old-sealed-head-selected",old,ot,op,a,"resumed-whole-host-receipt")]:
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);head=read(selected);status=gate(body,tag,head)
                if status=="head-matched-fixture":
                    (root/"prefix").write_bytes(prefix)
                    status,_=resume(root,m,head,body,tag,len(prefix)+len(data),iter(records[body["next_index"]:]),True)
                assert status==want
                visible=(root/"accepted").exists()
                if visible:assert (root/"accepted").read_bytes()==data
                rows.append({"case":case,"status":status,"visible":visible})
        # Actual old and new sealed descriptors coexist, both immutable. Selector is not protected.
        assert read(a)==expected_head(old) and read(b)==expected_head(new)
    finally:os.close(a);os.close(b)
    return {"evidence_class":evidence,"rows":rows,"actual_seal_mask":MASK,"mutation_denied_errno":denied,
            "host_tpm_device_paths_present":{p:os.path.exists(p) for p in ("/dev/tpm0","/dev/tpmrm0")},
            "tpm_command_executed":False,"volatile_sealed_descriptor":True,"protected_current_selector":False,
            "secure_monotonic_storage":False,"native_devices":0,"actual_production_authority":False}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_SEALED_ANCHOR_CAPABILITY"),indent=2))
