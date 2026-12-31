import json,itertools
from fractions import Fraction as F
from scm_gate002_inclusion_polygon_grid import packet as prior
def packet():
    source=prior()["rows"];rows=[]
    for key,items in itertools.groupby(sorted(source,key=lambda x:(x["stipulated_inclusion"],x["compulsory_covariance"],x["minimum_support"],x["marginal_tolerance"])),key=lambda x:(tuple(x["stipulated_inclusion"]),tuple(x["compulsory_covariance"]),x["minimum_support"],x["marginal_tolerance"])):
        group=list(items)
        for lo,hi in ((F(1,4),F(1,2)),(F(1,2),F(3,4)),(F(1,4),F(3,4))):
            eligible=[x for x in group if lo<=F(x["source_weight"])<=hi]
            valid=[x for x in eligible if x["selected_score_exact"][0] is not None]
            union=[]
            for a,b in sorted(tuple(map(F,x["selected_score_exact"])) for x in valid):
                if union and a<=union[-1][1]:union[-1]=(union[-1][0],max(union[-1][1],b))
                else:union.append((a,b))
            gaps=[union[i+1][0]-union[i][1] for i in range(len(union)-1)]
            rows.append(dict(stipulated_inclusion=list(key[0]),compulsory_covariance=list(key[1]),minimum_support=key[2],marginal_tolerance=key[3],independent_source_band=[str(lo),str(hi)],declared_grid_weights=[x["source_weight"] for x in eligible],feasible_weights=[x["source_weight"] for x in valid],some_weight_feasible=bool(valid),all_declared_weights_feasible=bool(eligible) and len(valid)==len(eligible),selected_score_union=[list(map(str,x)) for x in union],selected_envelope=[str(union[0][0]),str(union[-1][1])] if union else [None,None],certified_grid_gap_widths=list(map(str,gaps))))
    assert len(rows)==96
    assert all(not r["all_declared_weights_feasible"] or r["some_weight_feasible"] for r in rows)
    assert any(r["certified_grid_gap_widths"] for r in rows)
    return dict(evidence_class="ACTUAL_HOST_SCM_SOURCE_GRID_UNION_SCOPE",rows=rows,scope="finite stipulated source grid inside independently declared bands; no interpolation or continuous gap claim",actual_covariance=None,actual_selection_rates=None,actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
