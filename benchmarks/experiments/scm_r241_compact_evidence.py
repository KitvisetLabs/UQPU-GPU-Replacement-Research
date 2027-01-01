import json,sys
from scm_gate002_group_count_r241_next_anchor_lineage import packet
p=packet()
if sys.argv[1]=="controls":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R241_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R241_COMPACT_BANDS",asymmetric_denominator_cap_thresholds=p["asymmetric_denominator_cap_thresholds"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
