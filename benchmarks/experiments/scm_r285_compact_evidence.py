import json,sys
from scm_gate002_group_count_r285_next_anchor_lineage import packet,exact_inverse_robust_radius_thresholds
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R285_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R285_COMPACT_BANDS",exact_inverse_robust_radius_thresholds=exact_inverse_robust_radius_thresholds(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
