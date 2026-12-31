import json,time
from fractions import Fraction as F
from qgr_exp05_w08_task_provenance import FRAME as PRIOR,pin,encode
TASKS=[["a","product","5/12,9/10","toy-math"],["b","abs","-11/13","toy-math"],["c","strip"," abc ","toy-text"],["d","count_true","[true,false,true]","toy-json"],["e","m_cm","7/8","toy-unit"]]
EXPECTED=["3/8","11/13","abc","2","175/2"]
PREVIOUS="812badab024326b2ce7cf3e8115c973e327b80699c24672bafd3cbbaa32475fb"
DOMAINS={"product":"toy-math","abs":"toy-math","strip":"toy-text","count_true":"toy-json","m_cm":"toy-unit"}
FRAME={"protocol":"W09","revision":9,"prior":PREVIOUS,"source":"toy-fixture-v9","count":5,"task_pin":pin(TASKS),"domain_pin":pin(DOMAINS)}
def task(op,d):
    if op=="product":
        a,b=map(F,d.split(","));return str(a*b)
    if op=="abs":return str(abs(F(d)))
    if op=="strip":return d.strip()
    if op=="count_true":return str(sum(x is True for x in json.loads(d)))
    if op=="m_cm":return str(F(d)*100)
    raise ValueError(op)
def admit(frame,rows,expected):
    if frame.get("protocol")!="W09" or frame.get("revision")!=9:return "version-hold"
    if frame.get("prior")!=PREVIOUS:return "lineage-hold"
    if frame.get("source")!="toy-fixture-v9":return "source-hold"
    if pin(frame)!=expected:return "frame-hold"
    if len(rows)!=frame["count"]:return "count-hold"
    if len({x[0] for x in rows})!=len(rows):return "duplicate-hold"
    if any(DOMAINS.get(op)!=domain for _,op,_,domain in rows):return "domain-hold"
    if pin(rows)!=frame["task_pin"]:return "manifest-hold"
    return "accepted"
def packet():
    assert pin(PRIOR)==PREVIOUS
    exp=pin(FRAME);neg=[];changed=TASKS[:-1]+[["e","m_cm","1","toy-unit"]];bad=TASKS[:-1]+[["e","m_cm","7/8","toy-math"]];unknown=TASKS[:-1]+[["e","unknown","7/8","toy-unit"]]
    for n,fr,rs,w in [("stale",dict(FRAME,revision=8),TASKS,"version-hold"),("wrong_prior",dict(FRAME,prior="0"*64),TASKS,"lineage-hold"),("wrong_source",dict(FRAME,source="other"),TASKS,"source-hold"),("self_declared",dict(FRAME,task_pin=pin(bad)),bad,"frame-hold"),("short",FRAME,TASKS[:-1],"count-hold"),("duplicate",FRAME,TASKS[:-1]+[TASKS[0]],"duplicate-hold"),("wrong_domain",FRAME,bad,"domain-hold"),("unknown_op",FRAME,unknown,"domain-hold"),("changed_value",FRAME,changed,"manifest-hold"),("reordered",FRAME,TASKS[::-1],"manifest-hold")]:
        r=admit(fr,rs,exp);assert r==w;neg.append([n,r])
    runs=[]
    for n in (1,4,16):
        for rep in range(5):
            t=time.perf_counter_ns()
            for _ in range(n):assert admit(FRAME,TASKS,exp)=="accepted"
            admission=time.perf_counter_ns()-t
            t=time.perf_counter_ns();out=[[task(op,d) for _,op,d,_ in TASKS] for _ in range(n)];execution=time.perf_counter_ns()-t
            t=time.perf_counter_ns();assert out==[EXPECTED]*n;digest=pin(out);verification=time.perf_counter_ns()-t
            runs.append(dict(batch_size=n,rep=rep+1,admission_wall_ns=admission,execution_wall_ns=execution,verification_wall_ns=verification,accepted=n*len(EXPECTED),output_digest=digest))
    return dict(evidence_class="ACTUAL_HOST_EXP05_W09_SOURCE_DOMAIN",frame=FRAME,expected_frame_pin=exp,frame_bytes=len(encode(FRAME)),manifest_bytes=len(encode(TASKS)),expected_outputs=EXPECTED,negative_controls=neg,runs=runs,total_accepted=sum(x["accepted"] for x in runs),scope="warm Python CPU only, independent op-domain declaration",actual_gpu_runs=0,actual_qpu_runs=0,actual_model_runs=0,comparison_validated=False,energy_j=None,memory_bytes=None,cost=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
