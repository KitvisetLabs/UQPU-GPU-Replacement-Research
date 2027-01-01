import json,sys
from scm_gate002_group_count_r255_next_lineage_scope import packet,continuous_penalty_ratio
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R255_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1] in ("bandswide","bandsmiddle","bandsnarrow"):
 tag=sys.argv[1][5:];band={"wide":["1/4","4"],"middle":["1/2","2"],"narrow":["3/4","5/4"]}[tag];p=continuous_penalty_ratio();p["rows"]=[r for r in p["rows"] if r["ratio_band"]==band]
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R255_COMPACT_BANDS_"+tag,continuous_penalty_ratio=p,band=band,actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
