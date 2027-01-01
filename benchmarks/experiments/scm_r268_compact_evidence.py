import json,sys
from scm_gate002_group_count_r268_next_lineage_scope import packet,exact_extra_denominator_cost_sensitivity
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R268_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R268_COMPACT_BANDS",exact_extra_denominator_cost_sensitivity=exact_extra_denominator_cost_sensitivity(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
