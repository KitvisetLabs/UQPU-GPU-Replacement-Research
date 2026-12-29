#!/usr/bin/env python3
"""Actual local process selector challenge, not secure authority."""
from qgr_graph_sink_receipt import payload
from qgr_graph_indexed_chunks import fixture,pin
from qgr_graph_checkpoint_freshness import make,expected_head
import copy,hashlib,hmac,json,multiprocessing as mp,os
KEY=b"synthetic IPC fixture key, not secret"
def mac(body):return hmac.new(KEY,json.dumps(body,sort_keys=True,separators=(",",":")).encode(),hashlib.sha256).hexdigest()
def worker(conn,head):
    used=set();revoked=False
    try:
        while True:
            req=conn.recv()
            if req["op"]=="stop":break
            if req["op"]=="revoke":
                revoked=True;conn.send({"status":"revoked"});continue
            body={"nonce":req["nonce"],"scope":req["scope"],"head":None}
            if revoked:body["status"]="blocked-revoked"
            elif req["scope"]!=head["scope"]:body["status"]="blocked-scope"
            elif req["nonce"] in used:body["status"]="blocked-replay"
            else:
                used.add(req["nonce"]);body["status"]="selector-replied";body["head"]=head
            conn.send({"body":body,"mac":mac(body),"worker_pid":os.getpid()})
    finally:conn.close()
def start(head):
    ctx=mp.get_context("spawn");parent,child=ctx.Pipe();proc=ctx.Process(target=worker,args=(child,head));proc.start();child.close()
    return parent,proc
def ask(conn,scope,nonce):
    conn.send({"op":"get","scope":scope,"nonce":nonce})
    assert conn.poll(5);out=conn.recv();assert out["worker_pid"]!=os.getpid()
    return out
def verify(response,scope,nonce,head):
    if response is None:return "blocked-unavailable"
    b=response["body"]
    if not hmac.compare_digest(response["mac"],mac(b)):return "blocked-mac"
    if b["scope"]!=scope or b["nonce"]!=nonce:return "blocked-challenge"
    if b["status"]!="selector-replied":return b["status"]
    if b["head"]!=head:return "blocked-head"
    return "selector-evidence-only"
def stop(conn,proc):
    conn.send({"op":"stop"});conn.close();proc.join(5);assert proc.exitcode==0
def packet(data,expected,scope,manifest_pin,evidence):
    m,records=fixture(data,expected,scope);assert pin(m)==manifest_pin
    body,_,_=make(m,records,3,"current");head=expected_head(body);rows=[]
    conn,proc=start(head)
    try:
        response=ask(conn,scope,"nonce-1")
        def row(case,resp,ss,nonce,hh,want):
            got=verify(resp,ss,nonce,hh);assert got==want,(case,got);rows.append({"case":case,"status":got,"task_authorized":False})
        row("normal",response,scope,"nonce-1",head,"selector-evidence-only")
        row("replayed-response-new-nonce",response,scope,"nonce-2",head,"blocked-challenge")
        row("replayed-request",ask(conn,scope,"nonce-1"),scope,"nonce-1",head,"blocked-replay")
        row("wrong-scope",ask(conn,"other","nonce-3"),"other","nonce-3",head,"blocked-scope")
        bad=copy.deepcopy(response);bad["body"]["head"]["next_index"]=2
        row("tampered-response",bad,scope,"nonce-1",head,"blocked-mac")
        mismatch={**head,"next_index":2}
        row("independent-head-mismatch",ask(conn,scope,"nonce-4"),scope,"nonce-4",mismatch,"blocked-head")
        conn.send({"op":"revoke"});assert conn.poll(5) and conn.recv()["status"]=="revoked"
        row("revoked-fresh-request",ask(conn,scope,"nonce-5"),scope,"nonce-5",head,"blocked-revoked")
        row("unavailable-selector",None,scope,"nonce-6",head,"blocked-unavailable")
    finally:stop(conn,proc)
    return {"evidence_class":evidence,"rows":rows,"actual_separate_host_process":True,"ipc_only_no_network":True,
            "production_peer_authenticated":False,"secure_monotonic_selector":False,"native_devices":0}

if __name__=="__main__":print(json.dumps(packet(payload(),"dac7ce11f8b4bcbeb267c97f0ebc9492e3a2d6056a70b81657a510309088eb93","n12-positive-clique-all-optima-packed-v1","e16755f0a4e604bd7e6814d753f6193e831b33338d2e83ac50a72d1ed5896f50","ACTUAL_HOST_GRAPH_LOCAL_SELECTOR_IPC"),indent=2))
