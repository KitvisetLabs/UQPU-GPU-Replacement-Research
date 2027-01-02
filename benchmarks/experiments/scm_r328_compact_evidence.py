import json,sys
from scm_gate002_group_count_r328_next_lineage_scope import packet,exact_single_loss_union_resilience
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R328_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R328_COMPACT_BANDS",exact_single_loss_union_resilience=exact_single_loss_union_resilience(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
