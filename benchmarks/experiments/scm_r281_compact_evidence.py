import json,sys
from scm_gate002_group_count_r281_next_scope_chain import packet,exact_unrestricted_grid_cover_dp
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R281_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R281_COMPACT_BANDS",exact_unrestricted_grid_cover_dp=exact_unrestricted_grid_cover_dp(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
