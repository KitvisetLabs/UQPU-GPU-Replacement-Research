import json,sys
from scm_gate002_group_count_r290_next_scope_anchor import packet,exact_target_balanced_formal_weights
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R290_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R290_COMPACT_BANDS",exact_target_balanced_formal_weights=exact_target_balanced_formal_weights(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
