import json,sys
from scm_gate002_group_count_r247_next_ancestry_chain import packet,continuous_cost_ratio_optimal_intervals
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R247_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R247_COMPACT_BANDS",continuous_cost_ratio_optimal_intervals=continuous_cost_ratio_optimal_intervals(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
