import json,sys
from scm_gate002_group_count_r349_next_lineage_scope import packet,exact_balanced_two_unit_owner_transfer
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R349_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1]=="bands":
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R349_COMPACT_BANDS",exact_balanced_two_unit_owner_transfer=exact_balanced_two_unit_owner_transfer(),actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
