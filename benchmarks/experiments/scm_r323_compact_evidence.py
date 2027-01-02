import json,sys
from scm_gate002_group_count_r323_next_scope_anchor import packet,exact_nonuniform_candidate_grid_minimax
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R323_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R323_COMPACT_BANDS",exact_nonuniform_candidate_grid_minimax=exact_nonuniform_candidate_grid_minimax(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
