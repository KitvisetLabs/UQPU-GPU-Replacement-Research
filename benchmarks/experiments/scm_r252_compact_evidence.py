import json,sys
from scm_gate002_group_count_r252_next_anchor_scope import packet,finite_probability_grid_regret
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R252_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1] in ("bands2","bands4","bands8","bands16"):
 n=int(sys.argv[1][5:]);p=finite_probability_grid_regret();p["rows"]=[r for r in p["rows"] if r[7]==n]
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R252_COMPACT_BANDS_"+str(n),finite_probability_grid_regret=p,denominator=n,actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
