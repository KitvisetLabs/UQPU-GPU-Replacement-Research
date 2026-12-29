#!/usr/bin/env python3
"""Exact byte lower bounds for explicitly specified dense/output representations."""
import json,math
def plan(n,rank,mode,count,budget):
    if type(n) is not int or n<2 or type(rank) is not int or rank<0 or type(budget) is not int or budget<0:return None
    if mode=="one-witness":items=1
    elif mode=="all-optima" and type(count) is int and count>0:items=count
    else:return None
    # Packed raw bitstrings, no metadata; hypothetical byte per state dense table.
    output=items*((n+7)//8);dense=2**rank
    return {"packed_output_min_bytes":output,"dense_one_byte_per_state_bytes":dense,
            "output_within_budget":output<=budget,"dense_table_within_budget":dense<=budget,
            "actual_peak_memory":None,"actual_task_admission":False}
def packet():
    rows=[]
    for n,rank,count in [(8,21,2),(10,36,4),(12,55,2),(64,1953,math.comb(64,32))]:
        cap=64*1024*1024
        one=plan(n,rank,"one-witness",None,cap);full=plan(n,rank,"all-optima",count,cap)
        assert one["packed_output_min_bytes"]<=full["packed_output_min_bytes"]
        rows.append({"n":n,"rank":rank,"count":count,"fixture_budget_bytes":cap,"one":one,"all":full})
    assert rows[0]["one"]["dense_table_within_budget"] and not rows[1]["one"]["dense_table_within_budget"]
    assert rows[-1]["one"]["output_within_budget"] and not rows[-1]["all"]["output_within_budget"]
    assert plan(12,55,"all-optima",None,64) is None
    assert plan(12,55,"one-witness",None,1)["output_within_budget"] is False
    assert plan(12,55,"one-witness",None,2)["output_within_budget"] is True
    return {"evidence_class":"ACTUAL_HOST_REPRESENTATION_BUDGET_ARITHMETIC","rows":rows,
            "physical_devices":0,"qpu_runs":0,"test_split_touched":False,"native_memory_measurement":False}
if __name__=="__main__":print(json.dumps(packet(),indent=2))
