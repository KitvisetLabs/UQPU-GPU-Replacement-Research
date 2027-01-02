import json,sys
from scm_gate002_group_count_r317_next_scope_anchor import packet,exact_overlap_joint_breakpoint_frontiers
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R317_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R317_COMPACT_BANDS",exact_overlap_joint_breakpoint_frontiers=exact_overlap_joint_breakpoint_frontiers(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
