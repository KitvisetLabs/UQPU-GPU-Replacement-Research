import json,sys
from scm_gate002_group_count_r253_next_scope_chain import packet,finite_grid_quantization_bound
if sys.argv[1]=="controls":
 p=packet(include_methods=False)
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R253_COMPACT_CONTROLS",rows=p["rows"],source_margins=p["source_margins"],actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
elif sys.argv[1] in ("bands2","bands4","bands8","bands16"):
 n=int(sys.argv[1][5:]);p=finite_grid_quantization_bound();p["rows"]=[r for r in p["rows"] if r[7]==n]
 print(json.dumps(dict(evidence_class="ACTUAL_HOST_SCM_R253_COMPACT_BANDS_"+str(n),finite_grid_quantization_bound=p,denominator=n,actual_sensing=False,actual_communication=False,entity_identified=False),separators=(",",":")))
else:raise ValueError("scope")
