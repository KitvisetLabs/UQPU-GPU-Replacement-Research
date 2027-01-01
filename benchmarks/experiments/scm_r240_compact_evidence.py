import json,sys
from scm_gate002_group_count_r240_next_scope_anchor import packet
p=packet()
if sys.argv[1]=="controls":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R240_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R240_COMPACT_BANDS",bounded_denominator_interval_thresholds=p["bounded_denominator_interval_thresholds"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
