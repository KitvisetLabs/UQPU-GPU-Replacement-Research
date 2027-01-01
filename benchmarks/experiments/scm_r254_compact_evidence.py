import json,sys
from scm_gate002_group_count_r254_next_chain_lineage import packet,asymmetric_endpoint_loss
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R254_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1] in ("bands11","bands12","bands21"):
 tag=sys.argv[1][5:];p=asymmetric_endpoint_loss();p["rows"]=[r for r in p["rows"] if r["weights"]==list(map(int,tag))]
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R254_COMPACT_BANDS_"+tag,asymmetric_endpoint_loss=p,weights=list(map(int,tag)),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
