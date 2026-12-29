#!/usr/bin/env python3
"""Batch 146 EXP-00 exact semantic/reference packet, no quantum execution."""
import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

# Current repository implementations under test, not the independent reference.
from uqpu.parity_encoding import build_parity_encoding
from uqpu.signed_maxcut_objective import compile_signed_maxcut

TOL = 1e-12
SCORE_LIMIT = Fraction(1, 20)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact_score(bits, edges, weights):
    return sum((w * (bits[u] ^ bits[v]) for (u,v),w in zip(edges, weights)), Fraction(0))


def fmt(value):
    return str(value)


def decode_key(key, width, convention):
    """Explicit single-register software convention; never auto-guess provider order."""
    require(type(key) is str and len(key) == width and set(key) <= {"0","1"}, "malformed key")
    require(convention in ("vertex0-left", "qubit0-right"), "unknown key convention")
    values = tuple(int(ch) for ch in key)
    return values if convention == "vertex0-left" else values[::-1]


def regret(optimum, score, weights):
    return max(Fraction(0), optimum-score) / max(Fraction(1), sum(map(abs, weights)))


def near(actual, expected):
    return math.isclose(actual, float(expected), rel_tol=0.0, abs_tol=TOL)


def reference_packet(manifest_bytes, reference_bytes):
    manifest = json.loads(manifest_bytes, parse_float=Fraction)
    reference = json.loads(reference_bytes, parse_float=Fraction)
    digest = hashlib.sha256(manifest_bytes).hexdigest()
    require(reference["manifest_sha256"] == digest, "unbound manifest")
    require(manifest["workload_contract_id"] == reference["workload_contract_id"], "wrong workload")
    require(manifest["acceptance_contract"]["quality_pass"] == "normalized_regret <= 0.05", "quality gate changed")
    refs = {r["instance_id"]:r for r in reference["certificates"]}
    ids = [i["id"] for i in manifest["instances"]]
    require(len(ids)==len(set(ids))==len(refs)==len(reference["certificates"]) and set(ids)==set(refs), "duplicate or missing fixtures")
    result = []
    for item in manifest["instances"]:
        rid, n = item["id"], item["vertex_count"]
        require(type(n) is int and 1 <= n <= 12, "bounded reference size")
        edges = tuple(tuple(e) for e in item["edges"])
        weights = tuple(Fraction(w) for w in item["weights"])
        require(len(edges)<=12 and len(edges)==len(weights) and tuple(sorted(set(edges)))==edges and all(0<=u<v<n for u,v in edges), "noncanonical edge inputs")
        require(rid in manifest["splits"][item["split"]]["instances"] and item["family"] in manifest["splits"][item["split"]]["families"], "split membership changed")
        logical = list(itertools.product((0,1), repeat=n))
        scores = {v:exact_score(v,edges,weights) for v in logical}
        optimum = max(scores.values())
        argmax = sorted("".join(map(str,v)) for v,score in scores.items() if score==optimum)
        cert = refs[rid]
        require(cert["objective_sense"]=="maximize" and cert["states_evaluated"]==len(logical) and cert["optimum_score"]==optimum and cert["optimal_assignments"]==argmax, f"{rid}: reference mismatch")
        lowering = compile_signed_maxcut(n, [(u,v,float(w)) for (u,v),w in zip(edges,weights)])
        parity = build_parity_encoding(n,edges)
        physical_ref = {tuple(v[u]^v[w] for u,w in edges) for v in logical}
        quality_passes=0
        for bits,score in scores.items():
            key = "".join(map(str,bits))
            require(decode_key(key,n,"vertex0-left")==bits and decode_key(key[::-1],n,"qubit0-right")==bits, f"{rid}: bit order")
            require(all(near(s, score) for s in (lowering.direct_score(bits),lowering.qubo_score(bits),lowering.ising_score(bits))), f"{rid}: objective mismatch")
            expected = tuple(bits[u]^bits[v] for u,v in edges)
            require(parity.encode_logical(bits)==expected, f"{rid}: parity encode")
            require(exact_score(parity.decode_physical(expected),edges,weights)==score, f"{rid}: decode score")
            quality_passes += regret(optimum,score,weights)<=SCORE_LIMIT
        feasible, infeasible = 0, 0
        for z in itertools.product((0,1),repeat=len(edges)):
            require(parity.is_valid_physical(z)==(z in physical_ref),f"{rid}: feasibility mismatch")
            if z in physical_ref:
                decoded=parity.decode_physical(z)
                require(tuple(decoded[u]^decoded[v] for u,v in edges)==z and exact_score(decoded,edges,weights)==sum((w*b for w,b in zip(weights,z)),Fraction(0)), f"{rid}: parity roundtrip or score")
                feasible += 1
            else:
                try:
                    parity.decode_physical(z)
                except ValueError:
                    infeasible += 1
                else:
                    raise ValueError(f"{rid}: infeasible decoded")
        result.append({"instance_id":rid,"split":item["split"],"logical_assignments":len(logical),"physical_strings":1<<len(edges),"feasible":feasible,"infeasible_rejected":infeasible,"optimum_exact":fmt(optimum),"argmax":argmax,"logical_quality_passes":quality_passes})
    return {"evidence_class":"SOFTWARE_CONTRACT_AND_MODEL_ONLY_EXACT_SMALL_INSTANCE_REFERENCE","manifest_sha256":digest,"reference_sha256":hashlib.sha256(reference_bytes).hexdigest(),"cases":result,"logical_assignments":sum(x["logical_assignments"] for x in result),"physical_strings":sum(x["physical_strings"] for x in result),"infeasible_rejected":sum(x["infeasible_rejected"] for x in result),"quality_passes":sum(x["logical_quality_passes"] for x in result),"qpu_runs":0,"performance_claim":False}


def self_test(manifest_bytes, reference_bytes):
    # Hand-calculated sign controls; independently fixed expected values.
    require(exact_score((0,1),((0,1),),(Fraction(-3),))==-3,"negative sign control")
    require(exact_score((0,1,0),((0,1),(0,2),(1,2)),(Fraction(2),Fraction(5),Fraction(-3)))==-1,"triangle control")
    require(decode_key("100",3,"qubit0-right")== (0,0,1),"non-symmetric basis order")
    require(decode_key("100",3,"vertex0-left")== (1,0,0),"non-symmetric logical order")
    require(regret(Fraction(5),Fraction(49,10),(Fraction(2),))==Fraction(1,20),"regret threshold")
    require(regret(Fraction(5),Fraction(48,10),(Fraction(2),))>SCORE_LIMIT,"regret fail")
    corrupt=json.loads(reference_bytes)
    corrupt["certificates"][0]["optimal_assignments"].pop()
    parity=build_parity_encoding(3,[(0,1),(0,2),(1,2)])
    negative=[
        lambda:decode_key("10",3,"qubit0-right"),
        lambda:decode_key("1 0",3,"qubit0-right"),
        lambda:decode_key("x01",3,"qubit0-right"),
        lambda:decode_key("101",3,"auto"),
        lambda:parity.decode_physical((1,0,0)),
        lambda:reference_packet(manifest_bytes+b" ",reference_bytes),
        lambda:reference_packet(manifest_bytes,json.dumps(corrupt).encode()),
    ]
    for f in negative:
        try:f()
        except ValueError:continue
        raise AssertionError("negative control unexpectedly accepted")
    return {"positive_controls":6,"negative_controls_rejected":len(negative)}


def main():
    root=Path(__file__).resolve().parents[2]
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,default=root/"benchmarks/manifests/qaoa-parity-heldout-2026-10-30.json")
    p.add_argument("--reference",type=Path,default=root/"benchmarks/references/qaoa-parity-exact-references-2026-10-30.json")
    args=p.parse_args()
    mb,rb=args.manifest.read_bytes(),args.reference.read_bytes()
    print(json.dumps({"packet":reference_packet(mb,rb),"controls":self_test(mb,rb)},indent=2))


if __name__ == "__main__":
    main()
