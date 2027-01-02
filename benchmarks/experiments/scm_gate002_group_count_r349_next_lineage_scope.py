import json,itertools,copy
from scm_gate002_grid_identity_manifest import pin,group_key,key,prior
from scm_gate002_margin_context_binding import margins
def gate(decl,rows,expected_decl,expected_context,expected):
    if decl.get("source")!="R151":return "source-hold"
    if decl.get("context")!=expected_context:return "context-declaration-hold"
    if decl.get("context_lineage")!=pin({"prior":expected_context,"revision":172}):return "context-lineage-hold"
    if decl.get("context_chain")!=pin({"prior_lineage":decl["context_lineage"],"source":"R151","revision":173}):return "context-chain-hold"
    if decl.get("context_frame")!=pin({"chain":decl["context_chain"],"scope":"ordinary-synthetic","revision":174}):return "context-frame-hold"
    if decl.get("frame_manifest")!=pin({"frame":decl["context_frame"],"payloads":sorted(v[1] for v in expected.values()),"revision":175}):return "frame-manifest-hold"
    if "payload_count" not in decl:return "payload-count-missing"
    if type(decl.get("payload_count")) is not int:return "payload-count-type-hold"
    if decl["payload_count"]!=len(expected):return "payload-count-hold"
    if decl.get("payload_count_pin")!=pin({"manifest":decl["frame_manifest"],"count":len(expected)}):return "payload-count-pin-hold"
    if decl.get("count_scope_pin")!=pin({"context":expected_context,"count_pin":decl["payload_count_pin"],"source":"R151","revision":178}):return "count-scope-hold"
    if decl.get("count_lineage_pin")!=pin({"prior_scope":decl["count_scope_pin"],"group":expected_context["group"],"count_type":"int","revision":179}):return "count-lineage-hold"
    if decl.get("count_expected_pin")!=pin({"lineage":decl["count_lineage_pin"],"count":len(expected),"source":"R151","revision":180}):return "count-expected-hold"
    if decl.get("expected_lineage_pin")!=pin({"prior_expected":decl["count_expected_pin"],"type":"int","group":expected_context["group"],"revision":181}):return "expected-lineage-hold"
    if decl.get("expected_scope_pin")!=pin({"lineage":decl["expected_lineage_pin"],"count":len(expected),"type":"int","source":"R151","domain":expected_context["domain"],"revision":182}):return "expected-scope-hold"
    if decl.get("expected_ancestry_pin")!=pin({"prior_scope":decl["expected_scope_pin"],"previous_revision":182,"revision":183,"group":expected_context["group"]}):return "expected-ancestry-hold"
    if decl.get("ancestry_scope_pin")!=pin({"ancestry":decl["expected_ancestry_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":184}):return "ancestry-scope-hold"
    if decl.get("ancestry_chain_pin")!=pin({"prior_scope":decl["ancestry_scope_pin"],"prior_revision":184,"next_revision":185,"source":"R151","group":expected_context["group"]}):return "ancestry-chain-hold"
    if decl.get("chain_scope_pin")!=pin({"chain":decl["ancestry_chain_pin"],"count":len(expected),"type":"int","domain":expected_context["domain"],"revision":186}):return "chain-scope-hold"
    if decl.get("chain_lineage_pin")!=pin({"prior_scope":decl["chain_scope_pin"],"prior_revision":186,"current_revision":187,"group":expected_context["group"]}):return "chain-lineage-hold"
    if decl.get("lineage_scope_pin")!=pin({"lineage":decl["chain_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":188}):return "lineage-scope-hold"
    if decl.get("lineage_ancestry_pin")!=pin({"prior_scope":decl["lineage_scope_pin"],"prior_revision":188,"current_revision":189,"group":expected_context["group"]}):return "lineage-ancestry-hold"
    if decl.get("ancestry_declaration_pin")!=pin({"prior_ancestry":decl["lineage_ancestry_pin"],"domain":expected_context["domain"],"count":len(expected),"revision":190}):return "ancestry-declaration-hold"
    if decl.get("declaration_scope_pin")!=pin({"prior_declaration":decl["ancestry_declaration_pin"],"source":"R151","domain":expected_context["domain"],"group":expected_context["group"],"revision":191}):return "declaration-scope-hold"
    if decl.get("declaration_lineage_pin")!=pin({"prior_scope":decl["declaration_scope_pin"],"prior_revision":191,"current_revision":192,"group":expected_context["group"]}):return "declaration-lineage-hold"
    if decl.get("declaration_anchor_pin")!=pin({"lineage":decl["declaration_lineage_pin"],"count":len(expected),"source":"R151","domain":expected_context["domain"],"revision":193}):return "declaration-anchor-hold"
    if decl.get("anchor_scope_pin")!=pin({"anchor":decl["declaration_anchor_pin"],"group":expected_context["group"],"count":len(expected),"type":"int","revision":194}):return "anchor-scope-hold"
    if decl.get("anchor_lineage_pin")!=pin({"prior_scope":decl["anchor_scope_pin"],"prior_revision":194,"current_revision":195,"group":expected_context["group"]}):return "anchor-lineage-hold"
    if decl.get("anchor_lineage_scope_pin")!=pin({"lineage":decl["anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":196}):return "anchor-lineage-scope-hold"
    if decl.get("anchor_ancestry_pin")!=pin({"prior_scope":decl["anchor_lineage_scope_pin"],"prior_revision":196,"current_revision":197,"group":expected_context["group"]}):return "anchor-ancestry-hold"
    if decl.get("anchor_ancestry_scope_pin")!=pin({"prior_ancestry":decl["anchor_ancestry_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":198}):return "anchor-ancestry-scope-hold"
    if decl.get("anchor_ancestry_lineage_pin")!=pin({"prior_scope":decl["anchor_ancestry_scope_pin"],"prior_revision":198,"current_revision":199,"group":expected_context["group"]}):return "anchor-ancestry-lineage-hold"
    if decl.get("ancestry_lineage_scope_pin")!=pin({"lineage":decl["anchor_ancestry_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":200}):return "ancestry-lineage-scope-hold"
    if decl.get("next_ancestry_chain_pin")!=pin({"prior_scope":decl["ancestry_lineage_scope_pin"],"prior_revision":200,"current_revision":201,"group":expected_context["group"]}):return "ancestry-chain-next-hold"
    if decl.get("next_ancestry_scope_pin")!=pin({"chain":decl["next_ancestry_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":202}):return "next-ancestry-scope-hold"
    if decl.get("next_ancestry_scope_lineage_pin")!=pin({"prior_scope":decl["next_ancestry_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":202,"revision":203}):return "next-ancestry-scope-lineage-hold"
    if decl.get("next_lineage_declaration_pin")!=pin({"prior_lineage":decl["next_ancestry_scope_lineage_pin"],"source":"R151","group":expected_context["group"],"domain":expected_context["domain"],"revision":204}):return "next-lineage-declaration-hold"
    if decl.get("next_declaration_scope_pin")!=pin({"prior_declaration":decl["next_lineage_declaration_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":205}):return "next-declaration-scope-hold"
    if decl.get("next_declaration_lineage_pin")!=pin({"prior_scope":decl["next_declaration_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":205,"revision":206}):return "next-declaration-lineage-hold"
    if decl.get("next_lineage_scope_pin")!=pin({"prior_lineage":decl["next_declaration_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":207}):return "next-lineage-scope-hold"
    if decl.get("next_scope_ancestry_pin")!=pin({"prior_scope":decl["next_lineage_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":207,"revision":208}):return "next-scope-ancestry-hold"
    if decl.get("next_ancestry_declaration_pin")!=pin({"prior_ancestry":decl["next_scope_ancestry_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":209}):return "next-ancestry-declaration-hold"
    if decl.get("r210_declaration_scope_pin")!=pin({"prior_declaration":decl["next_ancestry_declaration_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":210}):return "r210-declaration-scope-hold"
    if decl.get("r211_scope_lineage_pin")!=pin({"prior_scope":decl["r210_declaration_scope_pin"],"source":"R151","group":expected_context["group"],"previous_revision":210,"revision":211}):return "r211-scope-lineage-hold"
    if decl.get("r212_lineage_anchor_pin")!=pin({"prior_lineage":decl["r211_scope_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":212}):return "r212-lineage-anchor-hold"
    if decl.get("r213_anchor_scope_pin")!=pin({"prior_anchor":decl["r212_lineage_anchor_pin"],"source":"R151","group":expected_context["group"],"prior_revision":212,"revision":213}):return "r213-anchor-scope-hold"
    if decl.get("r214_anchor_lineage_pin")!=pin({"prior_scope":decl["r213_anchor_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":214}):return "r214-anchor-lineage-hold"
    if decl.get("r215_lineage_scope_pin")!=pin({"prior_lineage":decl["r214_anchor_lineage_pin"],"source":"R151","group":expected_context["group"],"prior_revision":214,"revision":215}):return "r215-lineage-scope-hold"
    if decl.get("r216_scope_chain_pin")!=pin({"prior_scope":decl["r215_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":216}):return "r216-scope-chain-hold"
    if decl.get("r217_chain_lineage_pin")!=pin({"prior_chain":decl["r216_scope_chain_pin"],"source":"R151","group":expected_context["group"],"prior_revision":216,"revision":217}):return "r217-chain-lineage-hold"
    if decl.get("r218_lineage_scope_pin")!=pin({"prior_lineage":decl["r217_chain_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":218}):return "r218-lineage-scope-hold"
    if decl.get("r219_scope_anchor_pin")!=pin({"prior_scope":decl["r218_lineage_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":218,"revision":219}):return "r219-scope-anchor-hold"
    if decl.get("r220_anchor_lineage_pin")!=pin({"prior_anchor":decl["r219_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":220}):return "r220-anchor-lineage-hold"
    if decl.get("r221_lineage_scope_pin")!=pin({"prior_lineage":decl["r220_anchor_lineage_pin"],"source":"R151","group":expected_context["group"],"prior_revision":220,"revision":221}):return "r221-lineage-scope-hold"
    if decl.get("r222_scope_declaration_pin")!=pin({"prior_scope":decl["r221_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":222}):return "r222-scope-declaration-hold"
    if decl.get("r223_declaration_lineage_pin")!=pin({"prior_declaration":decl["r222_scope_declaration_pin"],"source":"R151","group":expected_context["group"],"prior_revision":222,"revision":223}):return "r223-declaration-lineage-hold"
    if decl.get("r224_lineage_scope_pin")!=pin({"prior_lineage":decl["r223_declaration_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":224}):return "r224-lineage-scope-hold"
    if decl.get("r225_scope_ancestry_pin")!=pin({"prior_scope":decl["r224_lineage_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":224,"revision":225}):return "r225-scope-ancestry-hold"
    if decl.get("r226_ancestry_declaration_pin")!=pin({"prior_ancestry":decl["r225_scope_ancestry_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":226}):return "r226-ancestry-declaration-hold"
    if decl.get("r227_declaration_scope_pin")!=pin({"prior_declaration":decl["r226_ancestry_declaration_pin"],"source":"R151","group":expected_context["group"],"prior_revision":226,"revision":227}):return "r227-declaration-scope-hold"
    if decl.get("r228_scope_lineage_pin")!=pin({"prior_scope":decl["r227_declaration_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":228}):return "r228-scope-lineage-hold"
    if decl.get("r229_lineage_anchor_pin")!=pin({"prior_lineage":decl["r228_scope_lineage_pin"],"source":"R151","group":expected_context["group"],"prior_revision":228,"revision":229}):return "r229-lineage-anchor-hold"
    if decl.get("r230_anchor_scope_pin")!=pin({"prior_anchor":decl["r229_lineage_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":230}):return "r230-anchor-scope-hold"
    if decl.get("r231_scope_chain_pin")!=pin({"prior_scope":decl["r230_anchor_scope_pin"],"source":"R151","group":expected_context["group"],"prior_revision":230,"revision":231}):return "r231-scope-chain-hold"
    if decl.get("r232_chain_lineage_pin")!=pin({"prior_chain":decl["r231_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":232}):return "r232-chain-lineage-hold"
    if decl.get("r233_lineage_scope_pin")!=pin({"prior_lineage":decl["r232_chain_lineage_pin"],"source":"R151","group":expected_context["group"],"prior_revision":232,"revision":233}):return "r233-lineage-scope-hold"
    if decl.get("r234_scope_anchor_pin")!=pin({"prior_scope":decl["r233_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":234}):return "r234-scope-anchor-hold"
    if decl.get("r235_anchor_lineage_pin")!=pin({"prior_anchor":decl["r234_scope_anchor_pin"],"source":"R151","group":expected_context["group"],"prior_revision":234,"revision":235}):return "r235-anchor-lineage-hold"
    if decl.get("r236_lineage_anchor_pin")!=pin({"prior_lineage":decl["r235_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":236}):return "r236-lineage-anchor-hold"
    if decl.get("r237_anchor_scope_pin")!=pin({"prior_anchor":decl["r236_lineage_anchor_pin"],"source":"R151","group":expected_context["group"],"prior_revision":236,"revision":237}):return "r237-anchor-scope-hold"
    if decl.get("r238_scope_lineage_pin")!=pin({"prior_scope":decl["r237_anchor_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":238}):return "r238-scope-lineage-hold"
    if decl.get("r239_lineage_scope_pin")!=pin({"prior_lineage":decl["r238_scope_lineage_pin"],"source":"R151","group":expected_context["group"],"prior_revision":238,"revision":239}):return "r239-lineage-scope-hold"
    if decl.get("r240_scope_anchor_pin")!=pin({"prior_scope":decl["r239_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":240}):return "r240-scope-anchor-hold"
    if decl.get("r241_anchor_lineage_pin")!=pin({"prior_anchor":decl["r240_scope_anchor_pin"],"group":expected_context["group"],"source":"R151","prior_revision":240,"revision":241}):return "r241-anchor-lineage-hold"
    if decl.get("r242_lineage_scope_pin")!=pin({"prior_lineage":decl["r241_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":242}):return "r242-lineage-scope-hold"
    if decl.get("r243_scope_chain_pin")!=pin({"prior_scope":decl["r242_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":242,"revision":243}):return "r243-scope-chain-hold"
    if decl.get("r244_chain_lineage_pin")!=pin({"prior_chain":decl["r243_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":244}):return "r244-chain-lineage-hold"
    if decl.get("r245_lineage_scope_pin")!=pin({"prior_lineage":decl["r244_chain_lineage_pin"],"group":expected_context["group"],"source":"R151","prior_revision":244,"revision":245}):return "r245-lineage-scope-hold"
    if decl.get("r246_scope_ancestry_pin")!=pin({"prior_scope":decl["r245_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":246}):return "r246-scope-ancestry-hold"
    if decl.get("r247_ancestry_chain_pin")!=pin({"prior_ancestry":decl["r246_scope_ancestry_pin"],"group":expected_context["group"],"source":"R151","prior_revision":246,"revision":247}):return "r247-ancestry-chain-hold"
    if decl.get("r248_chain_scope_pin")!=pin({"prior_chain":decl["r247_ancestry_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":248}):return "r248-chain-scope-hold"
    if decl.get("r249_scope_lineage_pin")!=pin({"prior_scope":decl["r248_chain_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":248,"revision":249}):return "r249-scope-lineage-hold"
    if decl.get("r250_lineage_scope_pin")!=pin({"prior_lineage":decl["r249_scope_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":250}):return "r250-lineage-scope-hold"
    if decl.get("r251_scope_anchor_pin")!=pin({"prior_scope":decl["r250_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":250,"revision":251}):return "r251-scope-anchor-hold"
    if decl.get("r252_anchor_scope_pin")!=pin({"prior_anchor":decl["r251_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":252}):return "r252-anchor-scope-hold"
    if decl.get("r253_scope_chain_pin")!=pin({"prior_scope":decl["r252_anchor_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":252,"revision":253}):return "r253-scope-chain-hold"
    if decl.get("r254_chain_lineage_pin")!=pin({"prior_chain":decl["r253_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":254}):return "r254-chain-lineage-hold"
    if decl.get("r255_lineage_scope_pin")!=pin({"prior_lineage":decl["r254_chain_lineage_pin"],"group":expected_context["group"],"source":"R151","prior_revision":254,"revision":255}):return "r255-lineage-scope-hold"
    if decl.get("r256_scope_anchor_pin")!=pin({"prior_scope":decl["r255_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":256}):return "r256-scope-anchor-hold"
    if decl.get("r257_anchor_lineage_pin")!=pin({"prior_anchor":decl["r256_scope_anchor_pin"],"group":expected_context["group"],"source":"R151","prior_revision":256,"revision":257}):return "r257-anchor-lineage-hold"
    if decl.get("r258_lineage_scope_pin")!=pin({"prior_lineage":decl["r257_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":258}):return "r258-lineage-scope-hold"
    if decl.get("r259_scope_chain_pin")!=pin({"prior_scope":decl["r258_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":258,"revision":259}):return "r259-scope-chain-hold"
    if decl.get("r260_chain_scope_pin")!=pin({"prior_chain":decl["r259_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":260}):return "r260-chain-scope-hold"
    if decl.get("r261_scope_lineage_pin")!=pin({"prior_scope":decl["r260_chain_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":260,"revision":261}):return "r261-scope-lineage-hold"
    if decl.get("r262_lineage_scope_pin")!=pin({"prior_lineage":decl["r261_scope_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":262}):return "r262-lineage-scope-hold"
    if decl.get("r263_scope_anchor_pin")!=pin({"prior_scope":decl["r262_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":262,"revision":263}):return "r263-scope-anchor-hold"
    if decl.get("r264_anchor_lineage_pin")!=pin({"prior_anchor":decl["r263_scope_anchor_pin"],"group":expected_context["group"],"source":"R151","prior_revision":263,"revision":264}):return "r264-anchor-lineage-hold"
    if decl.get("r265_lineage_scope_pin")!=pin({"prior_lineage":decl["r264_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":265}):return "r265-lineage-scope-hold"
    if decl.get("r266_scope_chain_pin")!=pin({"prior_scope":decl["r265_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":265,"revision":266}):return "r266-scope-chain-hold"
    if decl.get("r267_chain_lineage_pin")!=pin({"prior_chain":decl["r266_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":267}):return "r267-chain-lineage-hold"
    if decl.get("r268_lineage_scope_pin")!=pin({"prior_lineage":decl["r267_chain_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":268}):return "r268-lineage-scope-hold"
    if decl.get("r269_scope_anchor_pin")!=pin({"prior_scope":decl["r268_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":268,"revision":269}):return "r269-scope-anchor-hold"
    if decl.get("r270_anchor_lineage_pin")!=pin({"prior_anchor":decl["r269_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":270}):return "r270-anchor-lineage-hold"
    if decl.get("r271_lineage_scope_pin")!=pin({"prior_lineage":decl["r270_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":271}):return "r271-lineage-scope-hold"
    if decl.get("r272_scope_anchor_pin")!=pin({"prior_scope":decl["r271_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":271,"revision":272}):return "r272-scope-anchor-hold"
    if decl.get("r273_anchor_lineage_pin")!=pin({"prior_anchor":decl["r272_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":273}):return "r273-anchor-lineage-hold"
    if decl.get("r274_lineage_scope_pin")!=pin({"prior_lineage":decl["r273_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":274}):return "r274-lineage-scope-hold"
    if decl.get("r275_scope_anchor_pin")!=pin({"prior_scope":decl["r274_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":274,"revision":275}):return "r275-scope-anchor-hold"
    if decl.get("r276_anchor_lineage_pin")!=pin({"prior_anchor":decl["r275_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":276}):return "r276-anchor-lineage-hold"
    if decl.get("r277_lineage_scope_pin")!=pin({"prior_lineage":decl["r276_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":277}):return "r277-lineage-scope-hold"
    if decl.get("r278_scope_anchor_pin")!=pin({"prior_scope":decl["r277_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":277,"revision":278}):return "r278-scope-anchor-hold"
    if decl.get("r279_anchor_lineage_pin")!=pin({"prior_anchor":decl["r278_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":279}):return "r279-anchor-lineage-hold"
    if decl.get("r280_lineage_scope_pin")!=pin({"prior_lineage":decl["r279_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":280}):return "r280-lineage-scope-hold"
    if decl.get("r281_scope_chain_pin")!=pin({"prior_scope":decl["r280_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":280,"revision":281}):return "r281-scope-chain-hold"
    if decl.get("r282_chain_lineage_pin")!=pin({"prior_chain":decl["r281_scope_chain_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":282}):return "r282-chain-lineage-hold"
    if decl.get("r283_lineage_scope_pin")!=pin({"prior_lineage":decl["r282_chain_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":283}):return "r283-lineage-scope-hold"
    if decl.get("r284_scope_anchor_pin")!=pin({"prior_scope":decl["r283_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":283,"revision":284}):return "r284-scope-anchor-hold"
    if decl.get("r285_anchor_lineage_pin")!=pin({"prior_anchor":decl["r284_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":285}):return "r285-anchor-lineage-hold"
    if decl.get("r286_lineage_scope_pin")!=pin({"prior_lineage":decl["r285_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":286}):return "r286-lineage-scope-hold"
    if decl.get("r287_scope_anchor_pin")!=pin({"prior_scope":decl["r286_lineage_scope_pin"],"group":expected_context["group"],"source":"R151","prior_revision":286,"revision":287}):return "r287-scope-anchor-hold"
    if decl.get("r288_anchor_lineage_pin")!=pin({"prior_anchor":decl["r287_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":288}):return "r288-anchor-lineage-hold"
    if decl.get("r289_lineage_scope_pin")!=pin({"prior_lineage":decl["r288_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":289}):return "r289-lineage-scope-hold"
    if decl.get("r290_scope_anchor_pin")!=pin({"prior_scope":decl["r289_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":290}):return "r290-scope-anchor-hold"
    if decl.get("r291_anchor_lineage_pin")!=pin({"prior_anchor":decl["r290_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":291}):return "r291-anchor-lineage-hold"
    if decl.get("r292_lineage_scope_pin")!=pin({"prior_lineage":decl["r291_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":292}):return "r292-lineage-scope-hold"
    if decl.get("r293_scope_anchor_pin")!=pin({"prior_scope":decl["r292_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":293}):return "r293-scope-anchor-hold"
    if decl.get("r294_anchor_lineage_pin")!=pin({"prior_anchor":decl["r293_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":294}):return "r294-anchor-lineage-hold"
    if decl.get("r295_lineage_scope_pin")!=pin({"prior_lineage":decl["r294_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":295}):return "r295-lineage-scope-hold"
    if decl.get("r296_scope_anchor_pin")!=pin({"prior_scope":decl["r295_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":296}):return "r296-scope-anchor-hold"
    if decl.get("r297_anchor_lineage_pin")!=pin({"prior_anchor":decl["r296_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":297}):return "r297-anchor-lineage-hold"
    if decl.get("r298_lineage_scope_pin")!=pin({"prior_lineage":decl["r297_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":298}):return "r298-lineage-scope-hold"
    if decl.get("r299_scope_anchor_pin")!=pin({"prior_scope":decl["r298_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":299}):return "r299-scope-anchor-hold"
    if decl.get("r300_anchor_lineage_pin")!=pin({"prior_anchor":decl["r299_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":300}):return "r300-anchor-lineage-hold"
    if decl.get("r301_lineage_scope_pin")!=pin({"prior_lineage":decl["r300_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":301}):return "r301-lineage-scope-hold"
    if decl.get("r302_scope_anchor_pin")!=pin({"prior_scope":decl["r301_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":302}):return "r302-scope-anchor-hold"
    if decl.get("r303_anchor_lineage_pin")!=pin({"prior_anchor":decl["r302_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":303}):return "r303-anchor-lineage-hold"
    if decl.get("r304_lineage_scope_pin")!=pin({"prior_lineage":decl["r303_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":304}):return "r304-lineage-scope-hold"
    if decl.get("r305_scope_anchor_pin")!=pin({"prior_scope":decl["r304_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":305}):return "r305-scope-anchor-hold"
    if decl.get("r306_anchor_lineage_pin")!=pin({"prior_anchor":decl["r305_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":306}):return "r306-anchor-lineage-hold"
    if decl.get("r307_lineage_scope_pin")!=pin({"prior_lineage":decl["r306_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":307}):return "r307-lineage-scope-hold"
    if decl.get("r308_scope_anchor_pin")!=pin({"prior_scope":decl["r307_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":308}):return "r308-scope-anchor-hold"
    if decl.get("r309_anchor_lineage_pin")!=pin({"prior_anchor":decl["r308_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":309}):return "r309-anchor-lineage-hold"
    if decl.get("r310_lineage_scope_pin")!=pin({"prior_lineage":decl["r309_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":310}):return "r310-lineage-scope-hold"
    if decl.get("r311_scope_anchor_pin")!=pin({"prior_scope":decl["r310_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":311}):return "r311-scope-anchor-hold"
    if decl.get("r312_anchor_lineage_pin")!=pin({"prior_anchor":decl["r311_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":312}):return "r312-anchor-lineage-hold"
    if decl.get("r313_lineage_scope_pin")!=pin({"prior_lineage":decl["r312_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":313}):return "r313-lineage-scope-hold"
    if decl.get("r314_scope_anchor_pin")!=pin({"prior_scope":decl["r313_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":314}):return "r314-scope-anchor-hold"
    if decl.get("r315_anchor_lineage_pin")!=pin({"prior_anchor":decl["r314_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":315}):return "r315-anchor-lineage-hold"
    if decl.get("r316_lineage_scope_pin")!=pin({"prior_lineage":decl["r315_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":316}):return "r316-lineage-scope-hold"
    if decl.get("r317_scope_anchor_pin")!=pin({"prior_scope":decl["r316_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":317}):return "r317-scope-anchor-hold"
    if decl.get("r318_anchor_lineage_pin")!=pin({"prior_anchor":decl["r317_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":318}):return "r318-anchor-lineage-hold"
    if decl.get("r319_lineage_scope_pin")!=pin({"prior_lineage":decl["r318_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":319}):return "r319-lineage-scope-hold"
    if decl.get("r320_scope_anchor_pin")!=pin({"prior_scope":decl["r319_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":320}):return "r320-scope-anchor-hold"
    if decl.get("r321_anchor_lineage_pin")!=pin({"prior_anchor":decl["r320_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":321}):return "r321-anchor-lineage-hold"
    if decl.get("r322_lineage_scope_pin")!=pin({"prior_lineage":decl["r321_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":322}):return "r322-lineage-scope-hold"
    if decl.get("r323_scope_anchor_pin")!=pin({"prior_scope":decl["r322_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":323}):return "r323-scope-anchor-hold"
    if decl.get("r324_anchor_lineage_pin")!=pin({"prior_anchor":decl["r323_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":324}):return "r324-anchor-lineage-hold"
    if decl.get("r325_lineage_scope_pin")!=pin({"prior_lineage":decl["r324_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":325}):return "r325-lineage-scope-hold"
    if decl.get("r326_scope_anchor_pin")!=pin({"prior_scope":decl["r325_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":326}):return "r326-scope-anchor-hold"
    if decl.get("r327_anchor_lineage_pin")!=pin({"prior_anchor":decl["r326_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":327}):return "r327-anchor-lineage-hold"
    if decl.get("r328_lineage_scope_pin")!=pin({"prior_lineage":decl["r327_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":328}):return "r328-lineage-scope-hold"
    if decl.get("r329_scope_anchor_pin")!=pin({"prior_scope":decl["r328_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":329}):return "r329-scope-anchor-hold"
    if decl.get("r330_anchor_lineage_pin")!=pin({"prior_anchor":decl["r329_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":330}):return "r330-anchor-lineage-hold"
    if decl.get("r331_lineage_scope_pin")!=pin({"prior_lineage":decl["r330_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":331}):return "r331-lineage-scope-hold"
    if decl.get("r332_scope_anchor_pin")!=pin({"prior_scope":decl["r331_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":332}):return "r332-scope-anchor-hold"
    if decl.get("r333_anchor_lineage_pin")!=pin({"prior_anchor":decl["r332_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":333}):return "r333-anchor-lineage-hold"
    if decl.get("r334_lineage_scope_pin")!=pin({"prior_lineage":decl["r333_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":334}):return "r334-lineage-scope-hold"
    if decl.get("r335_scope_anchor_pin")!=pin({"prior_scope":decl["r334_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":335}):return "r335-scope-anchor-hold"
    if decl.get("r336_anchor_lineage_pin")!=pin({"prior_anchor":decl["r335_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":336}):return "r336-anchor-lineage-hold"
    if decl.get("r337_lineage_scope_pin")!=pin({"prior_lineage":decl["r336_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":337}):return "r337-lineage-scope-hold"
    if decl.get("r338_scope_anchor_pin")!=pin({"prior_scope":decl["r337_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":338}):return "r338-scope-anchor-hold"
    if decl.get("r339_anchor_lineage_pin")!=pin({"prior_anchor":decl["r338_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":339}):return "r339-anchor-lineage-hold"
    if decl.get("r340_lineage_scope_pin")!=pin({"prior_lineage":decl["r339_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":340}):return "r340-lineage-scope-hold"
    if decl.get("r341_scope_anchor_pin")!=pin({"prior_scope":decl["r340_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":341}):return "r341-scope-anchor-hold"
    if decl.get("r342_anchor_lineage_pin")!=pin({"prior_anchor":decl["r341_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":342}):return "r342-anchor-lineage-hold"
    if decl.get("r343_lineage_scope_pin")!=pin({"prior_lineage":decl["r342_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":343}):return "r343-lineage-scope-hold"
    if decl.get("r344_scope_anchor_pin")!=pin({"prior_scope":decl["r343_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":344}):return "r344-scope-anchor-hold"
    if decl.get("r345_anchor_lineage_pin")!=pin({"prior_anchor":decl["r344_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":345}):return "r345-anchor-lineage-hold"
    if decl.get("r346_lineage_scope_pin")!=pin({"prior_lineage":decl["r345_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":346}):return "r346-lineage-scope-hold"
    if decl.get("r347_scope_anchor_pin")!=pin({"prior_scope":decl["r346_lineage_scope_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":347}):return "r347-scope-anchor-hold"
    if decl.get("r348_anchor_lineage_pin")!=pin({"prior_anchor":decl["r347_scope_anchor_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":348}):return "r348-anchor-lineage-hold"
    if decl.get("r349_lineage_scope_pin")!=pin({"prior_lineage":decl["r348_anchor_lineage_pin"],"source":"R151","domain":expected_context["domain"],"count":len(expected),"revision":349}):return "r349-lineage-scope-hold"
    if pin(decl)!=expected_decl:return "declaration-hold"
    seen=set()
    for row in rows:
        k=key(row["payload"])
        if k in seen:return "duplicate-hold"
        if k not in expected:return "key-hold"
        if row.get("context_pin")!=pin(expected_context):return "row-context-hold"
        if row.get("margin")!=expected[k][0]:return "margin-hold"
        if pin(row["payload"])!=expected[k][1]:return "payload-hold"
        seen.add(k)
    if seen!=expected.keys():return "missing-key-hold"
    return "accepted"
def electronic_null():
    from itertools import combinations,product
    from fractions import Fraction
    obs="ABABABAB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    independent=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for label,targets in (("global_balance",global_targets),("pair_balance",pair_targets),("independent",independent)):
        counts=[sum(sum(a==b for a,b in zip(t,obs))==k for t in targets) for k in range(9)]
        out.append(dict(plan=label,n=len(targets),match_counts=counts,at_least_seven=str(Fraction(sum(counts[7:]),len(targets)))))
    assert [x["at_least_seven"] for x in out]==["1/70","1/16","9/256"]
    return dict(synthetic_slower_vector=obs,rows=out,phone_observed=False,causality_established=False,scope="ordinary predeclared assignment null; not empirical device measurement")
def time_block_null():
    from itertools import combinations,product
    from fractions import Fraction
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    out=[]
    for obs in ("ABABABAB","AAAABBBB"):
        for label,targets in (("global_balance",global_targets),("pair_balance",pair_targets),("time_block_balance",block_targets)):
            counts=[sum(sum(a==b for a,b in zip(t,obs))==k for t in targets) for k in range(9)]
            out.append(dict(synthetic_slower_vector=obs,plan=label,n=len(targets),match_counts=counts,at_least_seven=str(Fraction(sum(counts[7:]),len(targets)))))
    assert [x["at_least_seven"] for x in out]==["1/70","1/16","1/36","1/70","0","0"]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="fixed synthetic vector, no device measurement; temporal drift confounding changes null")
def selection_null():
    from itertools import combinations,product
    from fractions import Fraction
    v1,v2="ABABABAB","AAAABBBB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
        tab=[0,0,0,0]
        for t in targets:
            a=sum(x==y for x,y in zip(t,v1))>=7;b=sum(x==y for x,y in zip(t,v2))>=7
            tab[2*int(a)+int(b)]+=1
        out.append(dict(plan=plan,n=len(targets),neither=tab[0],second_only=tab[1],first_only=tab[2],both=tab[3],predeclared_first=str(Fraction(tab[2]+tab[3],len(targets))),selected_max=str(Fraction(sum(tab[1:]),len(targets)))))
    assert [x["selected_max"] for x in out]==["1/35","1/16","1/36","9/128"] and all(x["both"]==0 for x in out)
    return dict(vectors=[v1,v2],rows=out,phone_observed=False,causality_established=False,scope="fixed ordinary synthetic vectors on common target assignment, post-selection accounted; no physical measurement")
def shared_outcome_null():
    from itertools import combinations,product
    from fractions import Fraction
    v1="ABABABAB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for v2 in (v1,"ABABABAA","ABABABBA"):
        for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
            a={t for t in targets if sum(x==y for x,y in zip(t,v1))>=7};b={t for t in targets if sum(x==y for x,y in zip(t,v2))>=7};n=len(targets)
            out.append(dict(vectors=[v1,v2],distance=sum(x!=y for x,y in zip(v1,v2)),plan=plan,n=n,first=len(a),second=len(b),intersection=len(a&b),union=len(a|b),joint_probability=str(Fraction(len(a&b),n)),union_probability=str(Fraction(len(a|b),n)),independence_union_proxy=str(Fraction(len(a)+len(b),n)-Fraction(len(a)*len(b),n*n))))
    assert [x["union_probability"] for x in out]==["1/70","1/16","1/36","9/256","1/14","1/8","1/12","1/16","1/35","1/8","1/18","1/16"]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="shared assignment and correlated ordinary synthetic outcomes; independence proxy is not valid unless justified")
def conditional_dependence_null():
    from itertools import combinations,product
    from fractions import Fraction
    v1="ABABABAB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for v2 in (v1,"ABABABAA","ABABABBA"):
        for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
            for threshold in (4,6,7):
                a={t for t in targets if sum(x==y for x,y in zip(t,v1))>=threshold};b={t for t in targets if sum(x==y for x,y in zip(t,v2))>=7};n=len(targets);j=len(a&b)
                out.append(dict(vectors=[v1,v2],plan=plan,n=n,first_threshold=threshold,second_threshold=7,first=len(a),second=len(b),intersection=j,conditional_second_given_first=str(Fraction(j,len(a))) if a else None,conditional_second_given_not_first=str(Fraction(len(b)-j,n-len(a))) if len(a)<n else None,unconditional_second=str(Fraction(len(b),n))))
    assert len(out)==36
    assert [r["conditional_second_given_first"] for r in out if r["plan"]=="iid" and r["first_threshold"]==7]==["1","2/9","2/9"]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="ordinary synthetic conditional probability under shared assignment with predeclared thresholds; no causal inference")
def missing_tie_null():
    from itertools import combinations,product
    from fractions import Fraction
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for obs in ("ABABABAT","ABABABT?"):
        ambiguous=sum(x not in "AB" for x in obs);observed=8-ambiguous
        for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
            n=len(targets);scores=[sum(x==y for x,y in zip(obs,t) if x in "AB") for t in targets]
            strict=sum(k>=7 for k in scores);optimistic=sum(k+ambiguous>=7 for k in scores);complete=sum(k==observed for k in scores)
            out.append(dict(vector=obs,plan=plan,n=n,observed=observed,ambiguous=ambiguous,strict_count=strict,optimistic_count=optimistic,complete_count=complete,strict=str(Fraction(strict,n)),optimistic=str(Fraction(optimistic,n)),complete_case_all_match=str(Fraction(complete,n))))
    assert [r["strict_count"] for r in out]==[1,1,1,2,0,0,0,0]
    assert [r["optimistic_count"] for r in out]==[5,2,3,16,8,2,4,28]
    assert [r["complete_count"] for r in out]==[1,1,1,2,2,2,2,4]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="ordinary fixed synthetic outcome; T tie and ? missing are not binary evidence; optimistic score only a sensitivity bound, not a valid inference")
def informative_missingness_null():
    from itertools import combinations,product
    from fractions import Fraction
    obs="ABABABAB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
        for k in (1,2):
            fixed=best=worst=0
            for t in targets:
                matches=[a==b for a,b in zip(t,obs)]
                fixed+=all(matches[:8-k]);best+=sum(matches)>=8-k;worst+=all(matches)
            n=len(targets)
            out.append(dict(plan=plan,n=n,missing=k,retained=8-k,fixed=fixed,best_after_inspection=best,worst_after_inspection=worst,fixed_probability=str(Fraction(fixed,n)),best_probability=str(Fraction(best,n)),worst_probability=str(Fraction(worst,n))))
    assert [r["best_after_inspection"] for r in out]==[1,17,1,5,1,9,9,37]
    assert [r["fixed"] for r in out]==[1,2,1,2,1,2,2,4]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="fixed ordinary synthetic vector; informative censoring ex post is a sensitivity bound, not admissible inference")
def selection_weight_null():
    from itertools import combinations,product
    from fractions import Fraction as F
    obs="ABABABAB"
    global_targets=["".join("A" if i in a else "B" for i in range(8)) for a in combinations(range(8),4)]
    pair_targets=["".join(x) for x in product(("AB","BA"),repeat=4)]
    blocks=["".join("A" if i in a else "B" for i in range(4)) for a in combinations(range(4),2)]
    block_targets=[a+b for a,b in product(blocks,repeat=2)]
    iid=["".join(x) for x in product("AB",repeat=8)]
    out=[]
    for plan,targets in (("global",global_targets),("pair",pair_targets),("block",block_targets),("iid",iid)):
        n=len(targets);hit=sum(sum(a==b for a,b in zip(t,obs))>=7 for t in targets);miss=n-hit
        for u,v in ((F(1),F(1)),(F(1),F(1,4)),(F(1,4),F(1)),(F(1),F(0)),(F(0),F(1))):
            hu=hit*u;mv=miss*v;den=hu+mv
            out.append(dict(plan=plan,n=n,hit=hit,miss=miss,report_hit=str(u),report_miss=str(v),report_mass=str(den/n),unconditional=str(F(hit,n)),reported_tail=str(hu/den) if den else None,reweighted_tail=str((hu/u)/(hu/u+mv/v)) if u and v else None,identification="known positive toy weights" if u and v else "positivity-hold"))
    assert all(x["reweighted_tail"]==x["unconditional"] for x in out if x["identification"]=="known positive toy weights")
    assert [x["reported_tail"] for x in out if x["plan"]=="iid"]==["9/256","36/283","9/997","1","0"]
    return dict(rows=out,phone_observed=False,causality_established=False,scope="stipulated synthetic outcome-conditioned reporting weights; no causal/measurement inference, positivity holds retained")
def unknown_weight_bounds():
    from fractions import Fraction as F
    out=[]
    for r in selection_weight_null()["rows"]:
        q=F(r["reported_tail"]);truth=F(r["unconditional"])
        if q in (0,1):
            out.append(dict(plan=r["plan"],q=str(q),scope="zero reporting stratum; positivity-held",lower=None,upper=None,truth_contained=None));continue
        for low,high in ((F(1),F(1)),(F(1,2),F(2)),(F(1,4),F(4))):
            pmin=q/(q+high*(1-q));pmax=q/(q+low*(1-q));out.append(dict(plan=r["plan"],q=str(q),ratio_min=str(low),ratio_max=str(high),lower=str(pmin),upper=str(pmax),truth_contained=pmin<=truth<=pmax,scope="positive stipulated ratio interval"))
        out.append(dict(plan=r["plan"],q=str(q),ratio_min="0+",ratio_max="unbounded",lower="0",upper="1",endpoints_attained=False,truth_contained=True,scope="unbounded positive ratio, only infimum/supremum"))
    assert len(out)==56
    assert all(r["truth_contained"] for r in out if r.get("ratio_min")=="1/4")
    return dict(rows=out,phone_observed=False,causality_established=False,scope="ordinary synthetic partial identification conditional on stated reporting ratios; not actual measurements")
def mass_ratio_bounds():
    from fractions import Fraction as F
    def interval(q,m,low,high):
        pl=m*q;ph=1-m*(1-q)
        rlo=q*(1-ph)/(ph*(1-q));rhi=q*(1-pl)/(pl*(1-q))
        a=max(low,rlo);b=min(high,rhi)
        return a,b
    def p(q,r):return q/(q+r*(1-q))
    rows=[];cases=selection_weight_null()["rows"]
    for r in cases:
        q=F(r["reported_tail"]);m=F(r["report_mass"])
        if q in (0,1):rows.append(dict(plan=r["plan"],q=str(q),mass=str(m),mass_lower=str(m*q),mass_upper=str(1-m*(1-q)),ratio_bound=None,scope="mass-only; zero reporting stratum held"));continue
        a,b=interval(q,m,F(1,4),F(4));assert a<=b
        rows.append(dict(plan=r["plan"],q=str(q),mass=str(m),mass_lower=str(m*q),mass_upper=str(1-m*(1-q)),ratio_bound=[str(a),str(b)],p_lower=str(p(q,b)),p_upper=str(p(q,a)),scope="positive ratio plus known synthetic report mass"))
    pairs=[]
    for i,j in ((0,15),(1,16),(1,17),(2,16),(2,17),(0,16)):
        x,y=cases[i],cases[j];q1,q2=F(x["reported_tail"]),F(y["reported_tail"]);m1,m2=F(x["report_mass"]),F(y["report_mass"]);a,b=interval(q1,m1,F(1,4),F(4));c,d=interval(q2,m2,F(1,4),F(4))
        # Only external predeclared incompatible stratum bands can exclude r=1 here.
        if (i,j)==(1,17):a,b=interval(q1,m1,F(2),F(4));c,d=interval(q2,m2,F(1,4),F(1,2))
        assert a<=b and c<=d
        lo=max(a,c);hi=min(b,d)
        independent=[str((p(q1,b)+p(q2,d))/2),str((p(q1,a)+p(q2,c))/2)]
        shared=[str((p(q1,hi)+p(q2,hi))/2),str((p(q1,lo)+p(q2,lo))/2)] if lo<=hi else None
        pairs.append(dict(first_index=i,second_index=j,q=[str(q1),str(q2)],mass=[str(m1),str(m2)],independent_ratio_bounds=[[str(a),str(b)],[str(c),str(d)]],shared_ratio_bound=[str(lo),str(hi)] if lo<=hi else None,independent_equal_population_mean=independent,shared_equal_population_mean=shared,scope="equal stipulated population weights, not reported mixture"))
    assert len(rows)==20 and len(pairs)==6 and any(x["shared_ratio_bound"] is None for x in pairs)
    return dict(rows=rows,pairs=pairs,phone_observed=False,causality_established=False,scope="ordinary synthetic partial bounds; known actual report mass not assumed")
def population_mix_bounds():
    from fractions import Fraction as F
    def p(q,r):return q/(q+r*(1-q))
    rows=[]
    for r in mass_ratio_bounds()["pairs"]:
        q1,q2=map(F,r["q"]);m1,m2=map(F,r["mass"]);(a,b),(c,d)=[list(map(F,x)) for x in r["independent_ratio_bounds"]]
        shared=list(map(F,r["shared_ratio_bound"])) if r["shared_ratio_bound"] is not None else None
        def vals(w):
            z=w*m1+(1-w)*m2
            ind=(w*p(q1,b)+(1-w)*p(q2,d),w*p(q1,a)+(1-w)*p(q2,c))
            same=(w*p(q1,shared[1])+(1-w)*p(q2,shared[1]),w*p(q1,shared[0])+(1-w)*p(q2,shared[0])) if shared else None
            return (w*m1/z,(w*m1*q1+(1-w)*m2*q2)/z,ind,same)
        for w1,w2 in ((F(1,4),F(1,4)),(F(1,2),F(1,2)),(F(3,4),F(3,4)),(F(1,4),F(3,4))):
            x,y=vals(w1),vals(w2)
            independent=[min(x[2][0],y[2][0]),max(x[2][1],y[2][1])]
            same=[min(x[3][0],y[3][0]),max(x[3][1],y[3][1])] if shared else None
            if same:assert independent[0]<=same[0]<=same[1]<=independent[1]
            rows.append(dict(pair=[r["first_index"],r["second_index"]],population_weight=[str(w1),str(w2)],reported_weight=[str(min(x[0],y[0])),str(max(x[0],y[0]))],reported_tail=[str(min(x[1],y[1])),str(max(x[1],y[1]))],independent_population_tail=list(map(str,independent)),shared_population_tail=list(map(str,same)) if same else None))
    assert len(rows)==24 and sum(x["shared_population_tail"] is None for x in rows)==4
    return dict(rows=rows,phone_observed=False,causality_established=False,scope="stipulated population-weight bounds and reported mixture weights are distinct; ordinary synthetic mathematical null only")
def uncertain_mass_mix_bounds():
    from fractions import Fraction as F
    from itertools import product
    def p(q,r):return q/(q+r*(1-q))
    def interval(q,m,low,high):
        pl=m*q;ph=1-m*(1-q)
        return max(low,q*(1-ph)/(ph*(1-q))),min(high,q*(1-pl)/(pl*(1-q)))
    rows=[];prior=population_mix_bounds()["rows"]
    for i,r in enumerate(mass_ratio_bounds()["pairs"]):
        q1,q2=map(F,r["q"]);m1,m2=map(F,r["mass"]);ml1,mh1=m1/2,min(F(1),m1*F(3,2));ml2,mh2=m2/2,min(F(1),m2*F(3,2))
        ext1,ext2=(F(2),F(4)),(F(1,4),F(1,2)) if (r["first_index"],r["second_index"])==(1,17) else (F(1,4),F(4))
        if (r["first_index"],r["second_index"])!=(1,17):ext1=(F(1,4),F(4))
        a,b=interval(q1,ml1,*ext1);c,d=interval(q2,ml2,*ext2);lo=max(a,c);hi=min(b,d)
        assert a<=b and c<=d
        for j,(w1,w2) in enumerate(((F(1,4),F(1,4)),(F(1,2),F(1,2)),(F(3,4),F(3,4)),(F(1,4),F(3,4)))):
            ind=[min(w*p(q1,b)+(1-w)*p(q2,d) for w in (w1,w2)),max(w*p(q1,a)+(1-w)*p(q2,c) for w in (w1,w2))]
            shared=[min(w*p(q1,hi)+(1-w)*p(q2,hi) for w in (w1,w2)),max(w*p(q1,lo)+(1-w)*p(q2,lo) for w in (w1,w2))] if lo<=hi else None
            weights=[w*x/(w*x+(1-w)*y) for w,x,y in product((w1,w2),(ml1,mh1),(ml2,mh2))];tails=[z*q1+(1-z)*q2 for z in weights]
            old=prior[4*i+j];ol,oh=map(F,old["independent_population_tail"]);assert ind[0]<=ol<=oh<=ind[1]
            if shared and old["shared_population_tail"] is not None:
                ol,oh=map(F,old["shared_population_tail"]);assert shared[0]<=ol<=oh<=shared[1]
            rows.append(dict(pair=[r["first_index"],r["second_index"]],w=[str(w1),str(w2)],report_mass_bounds=[[str(ml1),str(mh1)],[str(ml2),str(mh2)]],reported_weight=[str(min(weights)),str(max(weights))],reported_tail=[str(min(tails)),str(max(tails))],independent_population_tail=list(map(str,ind)),shared_population_tail=list(map(str,shared)) if shared is not None else None))
    assert len(rows)==24 and sum(x["shared_population_tail"] is None for x in rows)==4
    return dict(rows=rows,phone_observed=False,causality_established=False,scope="stipulated reporting-mass uncertainty rectangle; population feasibility nested as mass increases; ordinary synthetic null only")
def aggregate_mass_slice():
    from fractions import Fraction as F
    out=[];prior=uncertain_mass_mix_bounds()["rows"]
    for i,r in enumerate(mass_ratio_bounds()["pairs"]):
        q1,q2=map(F,r["q"]);m1,m2=map(F,r["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2))
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            M=w*m1+(1-w)*m2;lo=max(a,(M-(1-w)*d)/w);hi=min(b,(M-(1-w)*c)/w);assert lo<=m1<=hi
            v=[w*x/M for x in (lo,hi)];t=[z*q1+(1-z)*q2 for z in v]
            old=prior[4*i+j];ol,oh=map(F,old["reported_weight"]);assert ol<=min(v)<=max(v)<=oh
            ol,oh=map(F,old["reported_tail"]);assert ol<=min(t)<=max(t)<=oh
            out.append(dict(pair=[r["first_index"],r["second_index"]],population_weight=str(w),aggregate_report_mass=str(M),feasible_m1=[str(lo),str(hi)],feasible_m2=[str((M-w*hi)/(1-w)),str((M-w*lo)/(1-w))],reported_weight=list(map(str,v)),reported_tail=[str(min(t)),str(max(t))],prior_reported_weight=old["reported_weight"],prior_reported_tail=old["reported_tail"],population_tail_outer_only=old["independent_population_tail"],scope="exact report-mixture slice; population-tail envelope is previous outer bound, not claimed sharp under new coupling"))
    assert len(out)==18
    return dict(rows=out,phone_observed=False,causality_established=False,scope="ordinary synthetic aggregate report mass stipulated, exact affine slice; no empirical measurement")
def aggregate_mass_strip():
    from fractions import Fraction as F
    from itertools import product
    out=[];prior=aggregate_mass_slice()["rows"];outer=uncertain_mass_mix_bounds()["rows"]
    for i,r in enumerate(mass_ratio_bounds()["pairs"]):
        q1,q2=map(F,r["q"]);m1,m2=map(F,r["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2))
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            M=w*m1+(1-w)*m2;L=M*F(9,10);H=min(F(1),M*F(11,10));v=set(product((a,b),(c,d)))
            for x,t in product((a,b),(L,H)):v.add((x,(t-w*x)/(1-w)))
            for y,t in product((c,d),(L,H)):v.add(((t-(1-w)*y)/w,y))
            v=sorted((x,y) for x,y in v if a<=x<=b and c<=y<=d and L<=w*x+(1-w)*y<=H);assert v
            z=[w*x/(w*x+(1-w)*y) for x,y in v];tail=[t*q1+(1-t)*q2 for t in z]
            inner=prior[3*i+j];o=outer[4*i+j]
            for field,values in (("reported_weight",z),("reported_tail",tail)):
                ol,oh=map(F,o[field]);il,ih=map(F,inner[field]);assert ol<=min(values)<=il<=ih<=max(values)<=oh
            out.append(dict(pair=[r["first_index"],r["second_index"]],w=str(w),mass_interval=[str(L),str(H)],vertices=[list(map(str,xy)) for xy in v],reported_weight=[str(min(z)),str(max(z))],reported_tail=[str(min(tail)),str(max(tail))],exact_slice_weight=inner["reported_weight"],outer_rectangle_weight=o["reported_weight"],population_tail_outer_only=o["independent_population_tail"],scope="positive linear-fractional objective over exact mass-strip polygon; population-tail outer only"))
    assert len(out)==18
    return dict(rows=out,phone_observed=False,causality_established=False,scope="ordinary synthetic aggregate mass interval, exact polygon vertices and reported mixture bounds")
def ratio_grid_strip_feasibility():
    from fractions import Fraction as F
    from itertools import product
    rows=[];pairs=mass_ratio_bounds()["pairs"];strips=aggregate_mass_strip()["rows"];grid=(F(1,4),F(1,2),F(1),F(2),F(4))
    for i,r in enumerate(pairs):
        q1,q2=map(F,r["q"]);m1,m2=map(F,r["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(r["first_index"],r["second_index"])==(1,17)
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strips[3*i+j]["mass_interval"]);result=[]
            for x,y in product(grid,repeat=2):
                p1=q1/(q1+x*(1-q1));p2=q2/(q2+y*(1-q2));u1=min(b,p1/q1,(1-p1)/(1-q1));u2=min(d,p2/q2,(1-p2)/(1-q2))
                possible=(not special or (F(2)<=x<=4 and F(1,4)<=y<=F(1,2))) and a<=u1 and c<=u2 and w*a+(1-w)*c<=H and w*u1+(1-w)*u2>=L
                if possible:result.append((x,y,w*p1+(1-w)*p2))
            same=[z for x,y,z in result if x==y];all_p=[z for _,_,z in result]
            rows.append(dict(pair=[r["first_index"],r["second_index"]],w=str(w),mass_interval=[str(L),str(H)],grid=[str(g) for g in grid],independent_grid_pass=len(result),shared_grid_pass=len(same),feasible_ratio_pairs=[[str(x),str(y)] for x,y,_ in result],independent_grid_population_tail=[str(min(all_p)),str(max(all_p))] if all_p else None,shared_grid_population_tail=[str(min(same)),str(max(same))] if same else None,scope="exact feasibility per declared ratio grid point; finite-grid extrema not continuous bounds"))
    assert len(rows)==18 and all(r["shared_grid_pass"]==0 for r in rows if r["pair"]==[1,17])
    return dict(rows=rows,phone_observed=False,causality_established=False,scope="ordinary synthetic feasibility; no actual device measurement")
def continuous_shared_ratio_brackets():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];strip=aggregate_mass_strip()["rows"];prior=ratio_grid_strip_feasibility()["rows"]
    def p(q,r):return q/(q+r*(1-q))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strip[3*i+j]["mass_interval"])
            def feasible(r):
                p1,p2=p(q1,r),p(q2,r);u1=min(b,p1/q1,(1-p1)/(1-q1));u2=min(d,p2/q2,(1-p2)/(1-q2))
                return not special and a<=u1 and c<=u2 and w*a+(1-w)*c<=H and w*u1+(1-w)*u2>=L
            if special:rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),status="incompatible external ratio bands",ratio_inner=None,ratio_outer=None,population_inner=None,population_outer=None));continue
            assert feasible(F(1))
            left_o,left_i=F(1,4),F(1);right_i,right_o=F(1),F(4)
            if feasible(left_o):left_i=left_o
            else:
                for _ in range(32):
                    mid=(left_o+left_i)/2
                    if feasible(mid):left_i=mid
                    else:left_o=mid
            if feasible(right_o):right_i=right_o
            else:
                for _ in range(32):
                    mid=(right_i+right_o)/2
                    if feasible(mid):right_i=mid
                    else:right_o=mid
            assert feasible(left_i) and feasible(right_i)
            assert left_o==left_i or not feasible(left_o)
            assert right_o==right_i or not feasible(right_o)
            def score(r):return w*p(q1,r)+(1-w)*p(q2,r)
            inner=[score(right_i),score(left_i)];outer=[score(right_o),score(left_o)]
            old=prior[3*i+j]["shared_grid_population_tail"];ol,oh=map(F,old);assert outer[0]<=ol<=oh<=outer[1]
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),status="certified monotone bracket",ratio_inner=[str(left_i),str(right_i)],ratio_outer=[str(left_o),str(right_o)],population_inner=list(map(str,inner)),population_outer=list(map(str,outer)),boundary_widths=[str(left_i-left_o),str(right_o-right_i)],grid_tail=old))
    assert len(rows)==18 and sum(r["ratio_inner"] is None for r in rows)==3
    return dict(rows=rows,phone_observed=False,causality_established=False,scope="ordinary synthetic shared ratio. mass upper feasibility increases for r<=1 and decreases for r>=1. inner/outer rational certificates, not exact roots or physical effects")
def conditional_ratio_slice_exact():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];strips=aggregate_mass_strip()["rows"];grids=ratio_grid_strip_feasibility()["rows"];grid=(F(1,4),F(1,2),F(1),F(2),F(4))
    def p(q,r):return q/(q+r*(1-q))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strips[3*i+j]["mass_interval"]);prior=grids[3*i+j]["feasible_ratio_pairs"]
            for r1 in grid:
                p1=p(q1,r1);u1=min(b,p1/q1,(1-p1)/(1-q1));needed=max(c,(L-w*u1)/(1-w));bounds=None
                if (not special or F(2)<=r1<=4) and a<=u1 and w*a+(1-w)*c<=H and needed<=d:
                    lo=max(F(1,4),needed*q2/(1-needed*(1-q2)));hi=min(F(1,2) if special else F(4),(1/needed-q2)/(1-q2))
                    if lo<=hi:bounds=(lo,hi)
                reconstructed=[[str(r1),str(r2)] for r2 in grid if bounds and bounds[0]<=r2<=bounds[1]]
                assert reconstructed==[v for v in prior if v[0]==str(r1)]
                rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),r1=str(r1),needed_mass2=str(needed),r2_interval=list(map(str,bounds)) if bounds else None,population_interval=[str(w*p1+(1-w)*p(q2,bounds[1])),str(w*p1+(1-w)*p(q2,bounds[0]))] if bounds else None,grid_count=len(reconstructed)))
    assert len(rows)==90
    return dict(rows=rows,phone_observed=False,causality_established=False,scope="ordinary synthetic exact continuous second-ratio slice conditional on fixed first-ratio grid; not full continuous joint extrema")
def joint_population_polygon():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];strips=aggregate_mass_strip()["rows"];grids=ratio_grid_strip_feasibility()["rows"]
    def p(q,r):return q/(q+r*(1-q))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        lo1,hi1=max(p(q1,4),a*q1),min(p(q1,2 if special else F(1,4)),1-a*(1-q1))
        lo2,hi2=max(p(q2,F(1,2) if special else 4),c*q2),min(p(q2,F(1,4)),1-c*(1-q2))
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strips[3*i+j]["mass_interval"])
            # Each triple is A*x+B*y>=C. A minimum of affine upper mass caps is equivalent to every paired cap inequality.
            h=[(F(1),F(0),lo1),(-F(1),F(0),-hi1),(F(0),F(1),lo2),(F(0),-F(1),-hi2)]
            f1=[(F(0),b),(1/q1,F(0)),(-1/(1-q1),1/(1-q1))]
            f2=[(F(0),d),(1/q2,F(0)),(-1/(1-q2),1/(1-q2))]
            h += [(w*A,(1-w)*B,L-w*C-(1-w)*D) for A,C in f1 for B,D in f2]
            vertices=set()
            if w*a+(1-w)*c<=H:
                for (A,B,C),(D,E,G) in itertools.combinations(h,2):
                    det=A*E-B*D
                    if det:
                        x,y=(C*E-B*G)/det,(A*G-C*D)/det
                        if all(k*x+l*y>=v for k,l,v in h):vertices.add((x,y))
            extrema=[min(w*x+(1-w)*y for x,y in vertices),max(w*x+(1-w)*y for x,y in vertices)] if vertices else None
            # Recover an actual feasible mass witness for each vertex, not merely an outer envelope.
            witnesses=[]
            for x,y in sorted(vertices):
                u1=min(b,x/q1,(1-x)/(1-q1));u2=min(d,y/q2,(1-y)/(1-q2))
                t=max(L,w*a+(1-w)*c);v1=min(u1,(t-(1-w)*c)/w);v2=(t-w*v1)/(1-w)
                assert a<=v1<=u1 and c<=v2<=u2 and L<=w*v1+(1-w)*v2<=H
                witnesses.append([str(x),str(y),str(v1),str(v2)])
            gr=grids[3*i+j]["independent_grid_population_tail"]
            if gr:assert extrema and extrema[0]<=F(gr[0])<=F(gr[1])<=extrema[1]
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),population_interval=list(map(str,extrema)) if extrema else None,vertices=witnesses,grid_population_interval=gr,strict_extension=bool(gr and (extrema[0]<F(gr[0]) or extrema[1]>F(gr[1])))))
    assert len(rows)==18
    return dict(rows=rows,scope="ordinary synthetic continuous joint population tail extrema over external ratio bands and aggregate mass strip; exact vertices and feasible mass witnesses",phone_observed=False,causality_established=False)

def joint_population_four_dimensional():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];strips=aggregate_mass_strip()["rows"];projected=joint_population_polygon()["rows"]
    def solve(active):
        r=[list(v)+[k] for v,k in active]
        for j in range(4):
            k=next((i for i in range(j,4) if r[i][j]),None)
            if k is None:return None
            r[j],r[k]=r[k],r[j];t=r[j][j];r[j]=[x/t for x in r[j]]
            for i in range(4):
                if i!=j:
                    t=r[i][j];r[i]=[x-t*y for x,y in zip(r[i],r[j])]
        return tuple(v[4] for v in r)
    def p(q,r):return q/(q+r*(1-q))
    # Independent four-dimensional halfspaces; coordinates p1,p2,m1,m2.
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strips[3*i+j]["mass_interval"])
            h=[((1,0,0,0),p(q1,4)),((-1,0,0,0),-p(q1,2 if special else F(1,4))),((0,1,0,0),p(q2,F(1,2) if special else 4)),((0,-1,0,0),-p(q2,F(1,4))),((0,0,1,0),a),((0,0,-1,0),-b),((0,0,0,1),c),((0,0,0,-1),-d),((1,0,-q1,0),0),((-1,0,-(1-q1),0),-1),((0,1,0,-q2),0),((0,-1,0,-(1-q2)),-1),((0,0,w,1-w),L),((0,0,-w,-(1-w)),-H)]
            h=[(tuple(map(F,v)),F(k)) for v,k in h];vertices=set()
            for active in itertools.combinations(h,4):
                v=solve(active)
                if v is not None and all(sum(x*y for x,y in zip(v,coef))>=k for coef,k in h):vertices.add(v)
            scores=[(w*v[0]+(1-w)*v[1],v) for v in vertices]
            lo,hi=(min(scores),max(scores)) if scores else (None,None)
            ext=[str(lo[0]),str(hi[0])] if scores else None
            assert ext==projected[3*i+j]["population_interval"]
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),vertices=len(vertices),population_interval=ext,minimum_witness=list(map(str,lo[1])) if lo else None,maximum_witness=list(map(str,hi[1])) if hi else None,active_constraint_sets=1001,projection_agrees=True))
    assert len(rows)==18
    return dict(rows=rows,scope="independent exact rational four-dimensional vertex enumeration; full mass and population inequalities; ordinary synthetic only",phone_observed=False,causality_established=False)

def exact_mass_strip_boundary():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];strips=aggregate_mass_strip()["rows"];prior=joint_population_polygon()["rows"];eps=F(1,10000)
    def p(q,r):return q/(q+r*(1-q))
    def clamp(x,a,b):return min(b,max(a,x))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        lo1,hi1=p(q1,4),p(q1,2 if special else F(1,4));lo2,hi2=p(q2,F(1,2) if special else 4),p(q2,F(1,4))
        # Concave triangular mass cap is maximized nearest q; this is independent of aggregate strip.
        x,y=clamp(q1,lo1,hi1),clamp(q2,lo2,hi2)
        u1=min(b,x/q1,(1-x)/(1-q1));u2=min(d,y/q2,(1-y)/(1-q2))
        assert a<=u1 and c<=u2
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            L,H=map(F,strips[3*i+j]["mass_interval"]);lo=w*a+(1-w)*c;hi=w*u1+(1-w)*u2
            assert lo<hi
            cases=[("original",L,H),("low_boundary",lo,lo),("high_boundary",hi,hi),("interior",(lo+hi)/2,(lo+hi)/2),("below",lo-eps,lo-eps),("above",hi+eps,hi+eps),("upper_endpoint_cut",lo,hi-eps),("lower_endpoint_cut",lo+eps,hi)]
            results=[]
            for label,l,h in cases:
                left,right=max(l,lo),min(h,hi);feasible=left<=right
                witness=None
                if feasible:
                    t=(left+right)/2;v1=min(u1,(t-(1-w)*c)/w);v2=(t-w*v1)/(1-w)
                    assert a<=v1<=u1 and c<=v2<=u2 and l<=w*v1+(1-w)*v2<=h
                    assert lo1<=x<=hi1 and lo2<=y<=hi2 and v1*q1<=x<=1-(1-q1)*v1 and v2*q2<=y<=1-(1-q2)*v2
                    witness=list(map(str,(x,y,v1,v2,t)))
                assert feasible==(label not in ("below","above"))
                if label=="original":assert feasible==bool(prior[3*i+j]["population_interval"])
                results.append(dict(case=label,strip=list(map(str,(l,h))),feasible=feasible,witness=witness))
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),report_mass_interval=list(map(str,(lo,hi))),cases=results))
    assert len(rows)==18
    return dict(rows=rows,scope="ordinary synthetic exact aggregate mass boundary/interior witnesses over external ratio and stratum mass bands; out-of-range point strips held",phone_observed=False,causality_established=False)

def conditional_population_fixed_mass():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];boundaries=exact_mass_strip_boundary()["rows"];projected=joint_population_polygon()["rows"];strips=aggregate_mass_strip()["rows"]
    def p(q,r):return q/(q+r*(1-q))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        l1,h1=p(q1,4),p(q1,2 if special else F(1,4));l2,h2=p(q2,F(1,2) if special else 4),p(q2,F(1,4))
        x,y=min(h1,max(l1,q1)),min(h2,max(l2,q2))
        u1=min(b,x/q1,(1-x)/(1-q1));u2=min(d,y/q2,(1-y)/(1-q2))
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            low,high=map(F,boundaries[3*i+j]["report_mass_interval"]);L,H=map(F,strips[3*i+j]["mass_interval"]);out=[]
            for zeta in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                t=low+zeta*(high-low);vmin=max(a,(t-(1-w)*u2)/w);vmax=min(u1,(t-(1-w)*c)/w)
                assert vmin<=vmax
                # Min/max p_i at fixed m_i are max/min of affine functions; objective piecewise affine in m_1.
                knots={vmin,vmax,l1/q1,(1-h1)/(1-q1),(t-(1-w)*l2/q2)/w,(t-(1-w)*(1-h2)/(1-q2))/w}
                candidates=[]
                for v in sorted(k for k in knots if vmin<=k<=vmax):
                    u=(t-w*v)/(1-w);p1lo,p1hi=max(l1,q1*v),min(h1,1-(1-q1)*v);p2lo,p2hi=max(l2,q2*u),min(h2,1-(1-q2)*u)
                    assert a<=v<=u1 and c<=u<=u2 and p1lo<=p1hi and p2lo<=p2hi
                    candidates.append((w*p1lo+(1-w)*p2lo,w*p1hi+(1-w)*p2hi,(p1lo,p2lo,v,u),(p1hi,p2hi,v,u)))
                mn=min(candidates,key=lambda r:r[0]);mx=max(candidates,key=lambda r:r[1])
                assert mn[0]<=mx[1]
                if L<=t<=H:
                    gl,gh=map(F,projected[3*i+j]["population_interval"]);assert gl<=mn[0]<=mx[1]<=gh
                out.append(dict(fraction=str(zeta),mass=str(t),mass_split_interval=list(map(str,(vmin,vmax))),population_interval=list(map(str,(mn[0],mx[1]))),minimum_witness=list(map(str,mn[2])),maximum_witness=list(map(str,mx[3])),knot_count=len(candidates),inside_original_strip=L<=t<=H))
            # Nested feasible sets: increasing mass only tightens upper/lower p constraints and can reduce mass to lower target.
            assert all(F(a["population_interval"][0])<=F(b["population_interval"][0])<=F(b["population_interval"][1])<=F(a["population_interval"][1]) for a,b in zip(out,out[1:]))
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),cases=out))
    assert len(rows)==18
    return dict(rows=rows,scope="ordinary synthetic fixed exact aggregate reporting mass conditional population extrema, piecewise affine knot witnesses, not empirical",phone_observed=False,causality_established=False)

def conditional_mass_fixed_population():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=conditional_population_fixed_mass()["rows"];bounds=exact_mass_strip_boundary()["rows"]
    def p(q,r):return q/(q+r*(1-q))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        l1,h1=max(p(q1,4),q1*a),min(p(q1,2 if special else F(1,4)),1-(1-q1)*a)
        l2,h2=max(p(q2,F(1,2) if special else 4),q2*c),min(p(q2,F(1,4)),1-(1-q2)*c)
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            ref=prior[3*i+j]["cases"];lo,hi=w*l1+(1-w)*l2,w*h1+(1-w)*h2;lower=w*a+(1-w)*c
            assert [str(lo),str(hi)]==ref[0]["population_interval"]
            def ext(t):
                vmin=max(l1,(t-(1-w)*h2)/w);vmax=min(h1,(t-(1-w)*l2)/w)
                assert vmin<=vmax
                knots={vmin,vmax,b*q1,1-b*(1-q1),q1,(t-(1-w)*d*q2)/w,(t-(1-w)*(1-d*(1-q2)))/w,(t-(1-w)*q2)/w}
                candidates=[]
                for v in sorted(k for k in knots if vmin<=k<=vmax):
                    u=(t-w*v)/(1-w);m1max=min(b,v/q1,(1-v)/(1-q1));m2max=min(d,u/q2,(1-u)/(1-q2))
                    assert a<=m1max and c<=m2max
                    candidates.append((w*m1max+(1-w)*m2max,(v,u,m1max,m2max)))
                mx=max(candidates);return mx,len(candidates),(vmin,vmax)
            out=[]
            for fraction in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                t=lo+fraction*(hi-lo);mx,n,split=ext(t);v,u,_,_=mx[1]
                assert lower<=mx[0]<=F(bounds[3*i+j]["report_mass_interval"][1])
                out.append(dict(fraction=str(fraction),population=str(t),mass_interval=[str(lower),str(mx[0])],minimum_witness=list(map(str,(v,u,a,c))),maximum_witness=list(map(str,mx[1])),population_split_interval=list(map(str,split)),knot_count=n))
            checked=0
            for k in ref:
                # Dual consistency at all prior min/max population endpoints for every fixed mass.
                for t in map(F,k["population_interval"]):
                    mx,_,_=ext(t);assert lower<=F(k["mass"])<=mx[0];checked+=1
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),cases=out,prior_endpoint_checks=checked))
    assert len(rows)==18
    return dict(rows=rows,scope="ordinary synthetic fixed population exact reporting mass extrema; piecewise affine cap knots and dual endpoint consistency",phone_observed=False,causality_established=False)

def exact_joint_score_mass_frontier():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=conditional_mass_fixed_population()["rows"];dual=conditional_population_fixed_mass()["rows"]
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        knots={l,h,b*q,1-b*(1-q),q}
        return [(x,y) for x in sorted(k for k in knots if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for j,w in enumerate((F(1,4),F(1,2),F(3,4))):
            combined={}
            for x,u in A:
                for y,v in B:combined[(w*x+(1-w)*y,w*u+(1-w)*v)]=(x,y,u,v)
            lower=w*a+(1-w)*c;top={}
            for x,y in combined:top[x]=max(top.get(x,y),y)
            hull=[]
            for v in sorted(top.items()):
                while len(hull)>=2 and cross(hull[-2],hull[-1],v)>=0:hull.pop()
                hull.append(v)
            slopes=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(hull,hull[1:])]
            assert all(a>b for a,b in zip(slopes,slopes[1:]))
            for k in prior[3*i+j]["cases"]:
                t=F(k["population"]);y=next((a[1]+(t-a[0])*(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(hull,hull[1:]) if a[0]<=t<=b[0]),None)
                assert [str(lower),str(y)]==k["mass_interval"]
            for k in dual[3*i+j]["cases"]:
                t=F(k["mass"]);xs=[x for x,y in hull if y>=t]
                for aa,bb in zip(hull,hull[1:]):
                    if aa[1]!=bb[1] and min(aa[1],bb[1])<=t<=max(aa[1],bb[1]):xs.append(aa[0]+(t-aa[1])*(bb[0]-aa[0])/(bb[1]-aa[1]))
                assert [str(min(xs)),str(max(xs))]==k["population_interval"]
            rows.append(dict(pair=[z["first_index"],z["second_index"]],w=str(w),lower_mass=str(lower),upper_frontier=[list(map(str,v)) for v in hull],vertex_witnesses=[list(map(str,combined[v])) for v in hull],slopes=list(map(str,slopes)),minkowski_candidates=len(combined),fixed_population_checks=5,fixed_mass_checks=5))
    assert len(rows)==18
    return dict(rows=rows,scope="ordinary synthetic exact weighted Minkowski projection of independent stratum population/report-mass polygons; concave frontier, exact slopes and witnesses",phone_observed=False,causality_established=False)

def exact_support_alternative_weights():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];front=exact_joint_score_mass_frontier()["rows"]
    weights=(F(1,5),F(1,4),F(2,5),F(1,2),F(3,5),F(3,4),F(4,5))
    dirs=((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for alpha,beta in dirs:
            h1,v1=max((alpha*x+beta*y,(x,y)) for x,y in A);h2,v2=max((alpha*x+beta*y,(x,y)) for x,y in B)
            vals=[];checks=0
            for w in weights:
                h=w*h1+(1-w)*h2;point=(w*v1[0]+(1-w)*v2[0],w*v1[1]+(1-w)*v2[1])
                assert h==alpha*point[0]+beta*point[1]
                exhaustive=max(alpha*(w*x+(1-w)*u)+beta*(w*y+(1-w)*v) for x,y in A for u,v in B)
                assert h==exhaustive
                if w in (F(1,4),F(1,2),F(3,4)):
                    j=(F(1,4),F(1,2),F(3,4)).index(w);ref=front[3*i+j];upper=[tuple(map(F,r)) for r in ref["upper_frontier"]];lo=F(ref["lower_mass"])
                    polygon=upper+[(upper[0][0],lo),(upper[-1][0],lo)]
                    assert h==max(alpha*x+beta*y for x,y in polygon);checks+=1
                vals.append(dict(w=str(w),support=str(h),witness=list(map(str,point))))
            assert all((F(v["support"])-F(u["support"]))/(F(v["w"])-F(u["w"]))==h1-h2 for u,v in zip(vals,vals[1:]))
            rows.append(dict(pair=[z["first_index"],z["second_index"]],direction=[alpha,beta],stratum_supports=list(map(str,(h1,h2))),stratum_witnesses=[list(map(str,v1)),list(map(str,v2))],weight_slope=str(h1-h2),values=vals,prior_frontier_checks=checks))
    assert len(rows)==48
    return dict(rows=rows,scope="ordinary synthetic exact support of weighted independent polytope; alternative weights and positive/negative objectives; affine in fixed direction",phone_observed=False,causality_established=False)

def support_uncertain_weight_direction():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=exact_support_alternative_weights()["rows"]
    dirs=(((1,0),(-1,0)),((1,1),(-1,1)),((1,-1),(-1,-1)),((1,0),(0,1)))
    bands=((F(1,5),F(4,5)),(F(2,5),F(3,5)))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        ref={tuple(r["direction"]):{F(v["w"]):F(v["support"]) for v in r["values"]} for r in prior[8*i:8*i+8]}
        for first,second in dirs:
            def affine(v):return (first[0]*v[0]+first[1]*v[1],(second[0]-first[0])*v[0]+(second[1]-first[1])*v[1],v)
            LA,LB=list(map(affine,A)),list(map(affine,B));knots={F(0),F(1)}
            for ls in (LA,LB):
                for (c1,d1,_),(c2,d2,_) in itertools.combinations(ls,2):
                    if d1!=d2:
                        t=(c2-c1)/(d1-d2)
                        if 0<t<1:knots.add(t)
            def support(t,w):
                h1,v1=max((c+s*t,v) for c,s,v in LA);h2,v2=max((c+s*t,v) for c,s,v in LB)
                return w*h1+(1-w)*h2,t,w,v1,v2
            for low,high in bands:
                candidates=[support(t,w) for t in sorted(knots) for w in (low,high)]
                lo,hi=min(candidates),max(candidates)
                corners=[support(t,w) for t in (F(0),F(1)) for w in (low,high)]
                assert hi[0]==max(corners)[0]
                for vv in (low,high):assert support(F(0),vv)[0]==ref[first][vv] and support(F(1),vv)[0]==ref[second][vv]
                def wire(row):
                    h,t,w,v1,v2=row
                    return dict(support=str(h),t=str(t),w=str(w),stratum_witnesses=[list(map(str,v1)),list(map(str,v2))])
                rows.append(dict(pair=[z["first_index"],z["second_index"]],direction_endpoints=[list(first),list(second)],weight_interval=list(map(str,(low,high))),support_interval=list(map(str,(lo[0],hi[0]))),minimum=wire(lo),maximum=wire(hi),direction_knot_count=len(knots),strict_interior_min=lo[0]<min(corners)[0],corner_checks=4))
    assert len(rows)==48
    return dict(rows=rows,scope="ordinary synthetic exact extrema of support value over independent direction segment and population weight interval; weight linear, direction piecewise affine convex; no empirical interpretation",phone_observed=False,causality_established=False)

def support_coupled_weight_direction():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=support_uncertain_weight_direction()["rows"]
    dirs=(((1,0),(-1,0)),((1,1),(-1,1)),((1,-1),(-1,-1)),((1,0),(0,1)))
    bands=((F(1,5),F(4,5)),(F(2,5),F(3,5)))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for j,(first,second) in enumerate(dirs):
            def affine(v):return (first[0]*v[0]+first[1]*v[1],(second[0]-first[0])*v[0]+(second[1]-first[1])*v[1],v)
            LA,LB=list(map(affine,A)),list(map(affine,B));knots={F(0),F(1)}
            for ls in (LA,LB):
                for (c1,d1,_),(c2,d2,_) in itertools.combinations(ls,2):
                    if d1!=d2:
                        t=(c2-c1)/(d1-d2)
                        if 0<t<1:knots.add(t)
            knots=sorted(knots)
            for k,(low,high) in enumerate(bands):
                rect=list(map(F,prior[8*i+2*j+k]["support_interval"]))
                for name,w0,w1 in (("increasing",low,high),("decreasing",high,low)):
                    slope=w1-w0
                    def support(t):
                        w=w0+slope*t;h1,v1=max((c+s*t,v) for c,s,v in LA);h2,v2=max((c+s*t,v) for c,s,v in LB)
                        return w*h1+(1-w)*h2,t,w,v1,v2
                    ts=set(knots);stationary=set()
                    for left,right in zip(knots,knots[1:]):
                        mid=(left+right)/2
                        c1,d1,_=max(LA,key=lambda row:row[0]+row[1]*mid);c2,d2,_=max(LB,key=lambda row:row[0]+row[1]*mid)
                        C=c2+w0*(c1-c2);D=d2+w0*(d1-d2)+slope*(c1-c2);E=slope*(d1-d2)
                        assert all(C+D*t+E*t*t==support(t)[0] for t in (left,mid,right))
                        if E:
                            t=-D/(2*E)
                            if left<t<right:ts.add(t);stationary.add(t)
                    allv=[support(t) for t in ts];lo,hi=min(allv),max(allv);ends=[support(F(0))[0],support(F(1))[0]]
                    assert rect[0]<=lo[0]<=hi[0]<=rect[1]
                    def wire(row):
                        h,t,w,v1,v2=row
                        return dict(support=str(h),t=str(t),w=str(w),stratum_witnesses=[list(map(str,v1)),list(map(str,v2))])
                    rows.append(dict(pair=[z["first_index"],z["second_index"]],direction_endpoints=[list(first),list(second)],weight_route=name,weight_endpoints=list(map(str,(w0,w1))),interval=list(map(str,(lo[0],hi[0]))),rectangle_interval=list(map(str,rect)),minimum=wire(lo),maximum=wire(hi),stationary_points=list(map(str,sorted(stationary))),strict_interior_min=lo[0]<min(ends),strict_interior_max=hi[0]>max(ends),strict_rectangle_contraction=lo[0]>rect[0] or hi[0]<rect[1],piece_count=len(knots)-1))
    assert len(rows)==96
    return dict(rows=rows,scope="ordinary synthetic coupled affine weight/direction paths; piecewise quadratic support with exact stationary candidates, prior rectangle containment",phone_observed=False,causality_established=False)

def support_coupled_corridor():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=support_coupled_weight_direction()["rows"]
    dirs=(((1,0),(-1,0)),((1,1),(-1,1)),((1,-1),(-1,-1)),((1,0),(0,1)))
    bands=((F(1,5),F(4,5)),(F(2,5),F(3,5)))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for j,(first,second) in enumerate(dirs):
            def affine(v):return (first[0]*v[0]+first[1]*v[1],(second[0]-first[0])*v[0]+(second[1]-first[1])*v[1],v)
            LA,LB=list(map(affine,A)),list(map(affine,B));baseknots={F(0),F(1)}
            for ls in (LA,LB):
                for (c1,d1,_),(c2,d2,_) in itertools.combinations(ls,2):
                    if d1!=d2:
                        t=(c2-c1)/(d1-d2)
                        if 0<t<1:baseknots.add(t)
            for k,(low,high) in enumerate(bands):
                for route,(name,w0,w1) in enumerate((("increasing",low,high),("decreasing",high,low))):
                    ref=prior[16*i+4*j+2*k+route];line=list(map(F,ref["interval"]));rect=list(map(F,ref["rectangle_interval"]));slope=w1-w0;prev=line
                    for eps in (F(1,20),F(1,10)):
                        candidates=[];roots=0;pieces=0
                        for edge,offset in (("lower",-eps),("upper",eps)):
                            knots=set(baseknots)
                            for bound in (low,high):
                                t=(bound-w0-offset)/slope
                                if 0<t<1:knots.add(t)
                            knots=sorted(knots)
                            def weight(t):return min(high,max(low,w0+slope*t+offset))
                            def support(t):
                                w=weight(t);h1,v1=max((cc+ss*t,v) for cc,ss,v in LA);h2,v2=max((cc+ss*t,v) for cc,ss,v in LB)
                                return w*h1+(1-w)*h2,t,w,edge,v1,v2
                            ts=set(knots)
                            for left,right in zip(knots,knots[1:]):
                                mid=(left+right)/2;wm=weight(mid)
                                edge_slope=slope if low<wm<high else F(0);edge_intercept=wm-edge_slope*mid
                                c1,d1,_=max(LA,key=lambda row:row[0]+row[1]*mid);c2,d2,_=max(LB,key=lambda row:row[0]+row[1]*mid)
                                C=c2+edge_intercept*(c1-c2);D=d2+edge_intercept*(d1-d2)+edge_slope*(c1-c2);E=edge_slope*(d1-d2)
                                assert all(C+D*t+E*t*t==support(t)[0] for t in (left,mid,right));pieces+=1
                                if E:
                                    t=-D/(2*E)
                                    if left<t<right:ts.add(t);roots+=1
                            candidates.extend(support(t) for t in ts)
                        mn,mx=min(candidates),max(candidates);interval=[mn[0],mx[0]]
                        assert rect[0]<=interval[0]<=prev[0]<=prev[1]<=interval[1]<=rect[1]
                        def wire(row):
                            h,t,w,edge,v1,v2=row
                            return dict(support=str(h),t=str(t),w=str(w),edge=edge,stratum_witnesses=[list(map(str,v1)),list(map(str,v2))])
                        rows.append(dict(pair=[z["first_index"],z["second_index"]],direction_endpoints=[list(first),list(second)],route=name,weight_endpoints=list(map(str,(w0,w1))),epsilon=str(eps),interval=list(map(str,interval)),path_interval=list(map(str,line)),rectangle_interval=list(map(str,rect)),minimum=wire(mn),maximum=wire(mx),piece_count=pieces,stationary_candidates=roots,strict_path_expansion=interval[0]<line[0] or interval[1]>line[1],strict_rectangle_contraction=interval[0]>rect[0] or interval[1]<rect[1]))
                        prev=interval
    assert len(rows)==192
    return dict(rows=rows,scope="ordinary synthetic clipped weight corridor about affine direction path; both edges suffice by linear weight support, exact quadratic certificates and nested bounds",phone_observed=False,causality_established=False)

def corridor_recovery_threshold():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=support_coupled_weight_direction()["rows"];corridors=support_coupled_corridor()["rows"]
    dirs=(((1,0),(-1,0)),((1,1),(-1,1)),((1,-1),(-1,-1)),((1,0),(0,1)))
    bands=((F(1,5),F(4,5)),(F(2,5),F(3,5)))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for j,(first,second) in enumerate(dirs):
            def affine(v):return (first[0]*v[0]+first[1]*v[1],(second[0]-first[0])*v[0]+(second[1]-first[1])*v[1],v)
            LA,LB=list(map(affine,A)),list(map(affine,B));knots={F(0),F(1)}
            for ls in (LA,LB):
                for (c1,d1,_),(c2,d2,_) in itertools.combinations(ls,2):
                    if d1!=d2:
                        t=(c2-c1)/(d1-d2)
                        if 0<t<1:knots.add(t)
            knots=sorted(knots)
            for k,(low,high) in enumerate(bands):
                for route,(name,w0,w1) in enumerate((("increasing",low,high),("decreasing",high,low))):
                    index=16*i+4*j+2*k+route;ref=prior[index];line=list(map(F,ref["interval"]));rect=list(map(F,ref["rectangle_interval"]));slope=w1-w0;out=[]
                    for side,target in enumerate(rect):
                        candidates=[]
                        for t in knots:
                            center=w0+slope*t;h1,v1=max((cc+ss*t,v) for cc,ss,v in LA);h2,v2=max((cc+ss*t,v) for cc,ss,v in LB)
                            hl=low*h1+(1-low)*h2;hh=high*h1+(1-high)*h2
                            # At a global extremum either endpoint weight attains target, or all weights do.
                            if hl==target and hh==target:candidates.append((F(0),t,center,v1,v2))
                            else:
                                for ww,h in ((low,hl),(high,hh)):
                                    if h==target:candidates.append((abs(ww-center),t,ww,v1,v2))
                        # Level sets within a knot interval are affine; a globally extremal level can only be constant
                        # or attained at an endpoint. Distance to a fixed edge is monotone on the affine center path.
                        assert candidates
                        radius,t,ww,v1,v2=min(candidates);assert 0<=radius<=high-low
                        assert (radius==0)==(line[side]==target)
                        for ccase in corridors[2*index:2*index+2]:
                            eps=F(ccase["epsilon"]);assert (F(ccase["interval"][side])==target)==(eps>=radius)
                        out.append(dict(endpoint="min" if side==0 else "max",target=str(target),minimum_epsilon=str(radius),t=str(t),w=str(ww),center=str(w0+slope*t),stratum_witnesses=[list(map(str,v1)),list(map(str,v2))],candidate_count=len(candidates)))
                    rows.append(dict(pair=[z["first_index"],z["second_index"]],direction_endpoints=[list(first),list(second)],route=name,weight_endpoints=list(map(str,(w0,w1))),thresholds=out,full_recovery_epsilon=str(max(F(v["minimum_epsilon"]) for v in out)),prior_corridor_checks=4))
    assert len(rows)==96
    return dict(rows=rows,scope="ordinary synthetic exact minimum clipped corridor radius attaining each independent rectangular support endpoint; affine level-set knots and witnesses",phone_observed=False,causality_established=False)

def asymmetric_corridor_pareto():
    from fractions import Fraction as F
    rows=[];pairs=mass_ratio_bounds()["pairs"];prior=corridor_recovery_threshold()["rows"]
    dirs=(((1,0),(-1,0)),((1,1),(-1,1)),((1,-1),(-1,-1)),((1,0),(0,1)))
    bands=((F(1,5),F(4,5)),(F(2,5),F(3,5)))
    def p(q,r):return q/(q+r*(1-q))
    def stratum(q,a,b,l,h):
        l,h=max(l,q*a),min(h,1-(1-q)*a)
        return [(x,y) for x in sorted(k for k in {l,h,b*q,1-b*(1-q),q} if l<=k<=h) for y in {a,min(b,x/q,(1-x)/(1-q))}]
    def nondominated(keys):
        return sorted(x for x in keys if not any(y!=x and y[0]<=x[0] and y[1]<=x[1] for y in keys))
    for i,z in enumerate(pairs):
        q1,q2=map(F,z["q"]);m1,m2=map(F,z["mass"]);a,b=m1/2,min(F(1),m1*F(3,2));c,d=m2/2,min(F(1),m2*F(3,2));special=(z["first_index"],z["second_index"])==(1,17)
        A=stratum(q1,a,b,p(q1,4),p(q1,2 if special else F(1,4)));B=stratum(q2,c,d,p(q2,F(1,2) if special else 4),p(q2,F(1,4)))
        for j,(first,second) in enumerate(dirs):
            def affine(v):return (first[0]*v[0]+first[1]*v[1],(second[0]-first[0])*v[0]+(second[1]-first[1])*v[1],v)
            LA,LB=list(map(affine,A)),list(map(affine,B));knots={F(0),F(1)}
            for ls in (LA,LB):
                for (c1,d1,_),(c2,d2,_) in itertools.combinations(ls,2):
                    if d1!=d2:
                        t=(c2-c1)/(d1-d2)
                        if 0<t<1:knots.add(t)
            for k,(low,high) in enumerate(bands):
                for route,(name,w0,w1) in enumerate((("increasing",low,high),("decreasing",high,low))):
                    ref=prior[16*i+4*j+2*k+route];slope=w1-w0;ends=[]
                    for side in ref["thresholds"]:
                        target=F(side["target"]);opts={}
                        for t in sorted(knots):
                            center=w0+slope*t;h1,v1=max((cc+ss*t,v) for cc,ss,v in LA);h2,v2=max((cc+ss*t,v) for cc,ss,v in LB)
                            hl=low*h1+(1-low)*h2;hh=high*h1+(1-high)*h2
                            feasible=[center] if hl==target and hh==target else [ww for ww,h in ((low,hl),(high,hh)) if h==target]
                            for ww in feasible:
                                vec=(max(F(0),center-ww),max(F(0),ww-center));opts[vec]=(t,ww,center,v1,v2)
                        opts={key:opts[key] for key in nondominated(opts)}
                        assert min(max(v) for v in opts)==F(side["minimum_epsilon"])
                        ends.append(opts)
                    joint={}
                    for v1,t1 in ends[0].items():
                        for v2,t2 in ends[1].items():joint[(max(v1[0],v2[0]),max(v1[1],v2[1]))]=(t1,t2)
                    front=nondominated(joint);sym=F(ref["full_recovery_epsilon"]);assert min(max(v) for v in front)==sym
                    total=min(sum(v) for v in front)
                    def wire(t):return dict(t=str(t[0]),w=str(t[1]),center=str(t[2]),stratum_witnesses=[list(map(str,t[3])),list(map(str,t[4]))])
                    rows.append(dict(pair=[z["first_index"],z["second_index"]],direction_endpoints=[list(first),list(second)],route=name,weight_endpoints=list(map(str,(w0,w1))),pareto=[dict(radii=list(map(str,v)),minimum_witness=wire(joint[v][0]),maximum_witness=wire(joint[v][1])) for v in front],minimum_total_radius=str(total),symmetric_total_radius=str(2*sym),strict_total_width_saving=total<2*sym,endpoint_frontier_sizes=[len(v) for v in ends]))
    assert len(rows)==96
    return dict(rows=rows,scope="ordinary synthetic asymmetric lower/upper corridor Pareto minima, exact global endpoint level set witnesses and symmetric threshold consistency",phone_observed=False,causality_established=False)

def shared_corridor_budget():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];rows=[]
    # A common pair of allowances must satisfy each case's own exact endpoint width requirements.
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]],abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))) for i,z in enumerate(prior)]
    cohorts=[("all",profiles),("wide",[r for r in profiles if r[2]==F(3,5)]),("narrow",[r for r in profiles if r[2]==F(1,5)])]
    for cohort,cases in cohorts:
        L=sorted({F(0)}|{v[0] for _,vs,_ in cases for v in vs});R=sorted({F(0)}|{v[1] for _,vs,_ in cases for v in vs})
        def covered(l,r):return [i for i,vs,_ in cases if any(a<=l and b<=r for a,b in vs)]
        for lower_cost,upper_cost in ((1,1),(1,2),(2,1),(1,4),(4,1)):
            candidates=[(lower_cost*l+upper_cost*r,l,r,covered(l,r)) for l in L for r in R]
            full=min((cost,l,r) for cost,l,r,ids in candidates if len(ids)==len(cases))
            # All current profiles are singletons; coordinatewise maxima independently establish minimum shared pair.
            assert all(len(vs)==1 for _,vs,_ in cases)
            assert [full[1],full[2]]==[max(vs[0][0] for _,vs,_ in cases),max(vs[0][1] for _,vs,_ in cases)]
            out=[]
            for budget in (F(0),F(1,5),F(2,5),F(3,5),F(4,5),F(1),F(6,5),F(2),F(3),F(4)):
                admissible=[r for r in candidates if r[0]<=budget];best=max(len(r[3]) for r in admissible)
                winner=min((cost,l,r,ids) for cost,l,r,ids in admissible if len(ids)==best)
                cost,l,r,ids=winner
                assert (best==len(cases))==(budget>=full[0])
                # Continuum complete: snap arbitrary feasible pair downward to latest candidate breakpoints,
                # which maintains recovery decisions and never increases positive cost.
                out.append(dict(budget=str(budget),maximum_covered=best,minimum_cost_for_max=str(cost),radii=list(map(str,(l,r))),covered_indices=ids,tied_max_candidates=sum(len(r[3])==best for r in admissible)))
            assert all(a["maximum_covered"]<=b["maximum_covered"] for a,b in zip(out,out[1:]))
            rows.append(dict(cohort=cohort,case_count=len(cases),unit_costs=[lower_cost,upper_cost],candidate_count=len(candidates),full_recovery_cost=str(full[0]),full_recovery_radii=list(map(str,full[1:])),budget_results=out))
    assert len(rows)==15
    return dict(rows=rows,scope="ordinary synthetic common lower/upper corridor allowances under unequal positive costs; exact finite breakpoint enumeration and continuum snap-down certificate; case indices not persons",phone_observed=False,causality_established=False)

def shared_minimum_cohort_coverage():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=shared_corridor_budget()["rows"][:5];rows=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    partitions=[("width",{"wide":wide,"narrow":set(range(len(prior)))-wide}),("pair",{str(pair):{i for i,z in enumerate(prior) if tuple(z["pair"])==pair} for pair in sorted({tuple(z["pair"]) for z in prior})})]
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    for name,groups in partitions:
        for ri,(lc,uc) in enumerate(((1,1),(1,2),(2,1),(1,4),(4,1))):
            candidates=[]
            for l,r in itertools.product(L,R):
                ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)}
                counts={key:len(ids&v) for key,v in groups.items()};rates={key:F(counts[key],len(v)) for key,v in groups.items()}
                candidates.append(dict(cost=lc*l+uc*r,radii=(l,r),total=len(ids),minimum=min(rates.values()),counts=counts,rates=rates,ids=sorted(ids)))
            for old in ref[ri]["budget_results"]:
                budget=F(old["budget"]);ok=[v for v in candidates if v["cost"]<=budget]
                total=min(ok,key=lambda v:(-v["total"],v["cost"],v["radii"]))
                fair=min(ok,key=lambda v:(-v["minimum"],-v["total"],v["cost"],v["radii"]))
                assert total["total"]==old["maximum_covered"] and list(map(str,total["radii"]))==old["radii"]
                assert fair["minimum"]>=total["minimum"] and fair["total"]<=total["total"]
                def wire(v):
                    return dict(radii=list(map(str,v["radii"])),cost=str(v["cost"]),total=v["total"],minimum_rate=str(v["minimum"]),cohort_counts=v["counts"],cohort_rates={k:str(x) for k,x in v["rates"].items()},covered_indices=v["ids"])
                rows.append(dict(partition=name,unit_costs=[lc,uc],budget=str(budget),cohort_sizes={k:len(v) for k,v in groups.items()},total_first=wire(total),maximin_first=wire(fair),strict_minimum_rate_gain=fair["minimum"]>total["minimum"],total_count_tradeoff=total["total"]-fair["total"],total_objective_ties=sum(v["total"]==total["total"] for v in ok),maximin_objective_ties=sum(v["minimum"]==fair["minimum"] for v in ok),maximin_secondary_ties=sum(v["minimum"]==fair["minimum"] and v["total"]==fair["total"] for v in ok)))
    assert len(rows)==100
    return dict(rows=rows,scope="ordinary synthetic maximum minimum cohort recovery policy versus total count, exact denominators and deterministic cost/radii tie-break; cohorts are synthetic parameter profiles, not persons",phone_observed=False,causality_established=False)

def shared_cohort_floor_thresholds():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=shared_minimum_cohort_coverage()["rows"];rows=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    partitions=[("width",{"wide":wide,"narrow":set(range(len(prior)))-wide}),("pair",{str(pair):{i for i,z in enumerate(prior) if tuple(z["pair"])==pair} for pair in sorted({tuple(z["pair"]) for z in prior})})]
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    for name,groups in partitions:
        floors=[("uniform_"+str(f),{key:f for key in groups}) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]
        if name=="width":floors.extend([("wide_high",{"wide":F(3,4),"narrow":F(1,4)}),("narrow_high",{"wide":F(1,4),"narrow":F(3,4)}),("wide_complete",{"wide":F(1),"narrow":F(1,2)}),("narrow_complete",{"wide":F(1,2),"narrow":F(1)})])
        for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
            candidates=[]
            for l,r in itertools.product(L,R):
                ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)}
                counts={key:len(ids&v) for key,v in groups.items()};rates={key:F(counts[key],len(v)) for key,v in groups.items()}
                candidates.append(dict(cost=lc*l+uc*r,radii=(l,r),total=len(ids),minimum=min(rates.values()),counts=counts,rates=rates,ids=sorted(ids)))
            old=[v for v in ref if v["partition"]==name and v["unit_costs"]==[lc,uc]]
            for label,fs in floors:
                ok=[v for v in candidates if all(v["rates"][key]>=f for key,f in fs.items())]
                assert ok
                best=min(v["cost"] for v in ok);ties=[v for v in ok if v["cost"]==best]
                chosen=min(ties,key=lambda v:(-v["total"],-v["minimum"],v["radii"]))
                checks=0
                if label.startswith("uniform"):
                    f=next(iter(fs.values()))
                    for v in old:
                        assert (F(v["budget"])>=best)==(F(v["maximin_first"]["minimum_rate"])>=f);checks+=1
                rows.append(dict(partition=name,unit_costs=[lc,uc],floor_label=label,floors={k:str(v) for k,v in fs.items()},required_counts={k:(len(groups[k])*v.numerator+v.denominator-1)//v.denominator for k,v in fs.items()},minimum_budget=str(best),radii=list(map(str,chosen["radii"])),covered_indices=chosen["ids"],counts=chosen["counts"],rates={k:str(v) for k,v in chosen["rates"].items()},minimum_cost_ties=len(ties),secondary_total_ties=sum(v["total"]==chosen["total"] for v in ties),prior_budget_checks=checks))
    assert len(rows)==70
    return dict(rows=rows,scope="ordinary synthetic cohort floor inverse budget thresholds, exact ceil count and deterministic cost-total-minimum-radii policy; not human classification",phone_observed=False,causality_established=False)

def bounded_unknown_membership_floors():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=shared_cohort_floor_thresholds()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs});rows=[]
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        candidates=[]
        for l,r in itertools.product(L,R):
            ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)}
            candidates.append((lc*l+uc*r,l,r,len(ids&wide),len(ids&narrow),ids))
        for label,f1,f2 in floors:
            want1=(n1*f1.numerator+f1.denominator-1)//f1.denominator;want2=(n2*f2.numerator+f2.denominator-1)//f2.denominator
            baseline=F(next(v["minimum_budget"] for v in ref if v["partition"]=="width" and v["unit_costs"]==[lc,uc] and v["floor_label"]==label))
            prevP=prevR=baseline
            for k in (0,2,4):
                possible=[];robust=[]
                for cost,l,r,c1,c2,ids in candidates:
                    dlo=-min(k,c1,n2-c2);dhi=min(k,n1-c1,c2)
                    # Independent count reconstruction via the number of covered/uncovered swapped across both groups.
                    shifts=set()
                    for n in range(k+1):
                        for a in range(max(0,n-(n1-c1)),min(n,c1)+1):
                            for b in range(max(0,n-(n2-c2)),min(n,c2)+1):shifts.add(b-a)
                    assert shifts==set(range(dlo,dhi+1))
                    lo,hi=max(dlo,want1-c1),min(dhi,c2-want2)
                    rec=(cost,-len(ids),l,r,c1,c2,dlo,dhi,lo,hi)
                    if lo<=hi:possible.append(rec)
                    if dlo>=want1-c1 and dhi<=c2-want2:robust.append(rec)
                P=min(possible);Q=min(robust);assert P[0]<=baseline<=Q[0] and P[0]<=prevP<=prevR<=Q[0]
                if k==0:assert P[0]==Q[0]==baseline
                def wire(v):
                    cost,_,l,r,c1,c2,dlo,dhi,lo,hi=v
                    return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],attainable_shift=[dlo,dhi],floor_satisfying_shift=[lo,hi],worst_counts=[c1+dlo,c2-dhi])
                rows.append(dict(unit_costs=[lc,uc],floor_label=label,floors=list(map(str,(f1,f2))),required_counts=[want1,want2],swap_cap=k,nominal_budget=str(baseline),possible=wire(P),robust=wire(Q),strict_budget_band=P[0]<Q[0]))
                prevP,prevR=P[0],Q[0]
    assert len(rows)==105
    return dict(rows=rows,scope="ordinary synthetic unknown width cohort labels via at most k balanced swaps preserving both denominators and coverage decisions; exact integer shift interval, possible versus robust floor costs; not human classification",phone_observed=False,causality_established=False)

def unbalanced_unknown_denominator_floors():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=shared_cohort_floor_thresholds()["rows"];rows=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def states(c1,c2,k):
        out={}
        for a in range(min(c1,k)+1):
            for b in range(min(n1-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(n2-c2,k-a-b-c)+1):
                        N1=n1-a-b+c+d;N2=n2+a+b-c-d;C1=c1-a+c;C2=c2+a-c
                        assert N1+N2==96 and C1+C2==c1+c2 and 0<=C1<=N1 and 0<=C2<=N2
                        out[(N1,N2,C1,C2)]=(a,b,c,d)
        return out
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)}
        c1,c2=len(ids&wide),len(ids&narrow);candidates.append((l,r,c1,c2,{k:states(c1,c2,k) for k in (0,2,4)}))
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        for label,f1,f2 in floors:
            baseline=F(next(v["minimum_budget"] for v in ref if v["partition"]=="width" and v["unit_costs"]==[lc,uc] and v["floor_label"]==label))
            prevP=prevR=baseline
            for k in (0,2,4):
                possible=[];robust=[]
                for l,r,c1,c2,allstates in candidates:
                    ss=allstates[k];ok=[v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2]
                    rec=(lc*l+uc*r,-c1-c2,l,r,c1,c2)
                    if ok:possible.append((rec,ss,ok))
                    if len(ok)==len(ss):robust.append((rec,ss,ok))
                P=min(possible,key=lambda x:x[0]);Q=min(robust,key=lambda x:x[0])
                assert P[0][0]<=baseline<=Q[0][0] and P[0][0]<=prevP<=prevR<=Q[0][0]
                if k==0:assert P[0][0]==Q[0][0]==baseline
                def wire(item):
                    rec,ss,ok=item;cost,_,l,r,c1,c2=rec;witness=min(ok);worst1=min(ss,key=lambda v:F(v[2],v[0]));worst2=min(ss,key=lambda v:F(v[3],v[1]))
                    return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],state_count=len(ss),satisfying_state_count=len(ok),denominator1_range=[min(v[0] for v in ss),max(v[0] for v in ss)],possible_witness=list(witness),possible_moves=list(ss[witness]),worst_rates=[str(F(worst1[2],worst1[0])),str(F(worst2[3],worst2[1]))],worst_states=[list(worst1),list(worst2)])
                rows.append(dict(unit_costs=[lc,uc],floor_label=label,floors=list(map(str,(f1,f2))),move_cap=k,nominal_budget=str(baseline),possible=wire(P),robust=wire(Q),strict_budget_band=P[0][0]<Q[0][0]))
                prevP,prevR=P[0][0],Q[0][0]
    assert len(rows)==105
    return dict(rows=rows,scope="ordinary synthetic at most k total unbalanced cohort label moves, joint denominator/covered count enumeration, exact possible/robust floor cost; not human classification",phone_observed=False,causality_established=False)

def equal_move_budget_comparison():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=unbalanced_unknown_denominator_floors()["rows"];old=bounded_unknown_membership_floors()["rows"];rows=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def states(c1,c2,k):
        out=set()
        for a in range(min(c1,k)+1):
            for b in range(min(n1-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(n2-c2,k-a-b-c)+1):
                        out.add((n1-a-b+c+d,n2+a+b-c-d,c1-a+c,c2+a-c))
        return out
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};c1,c2=len(ids&wide),len(ids&narrow)
        scopes={}
        for k in (0,2,4):
            ss=states(c1,c2,k);balanced={v for v in ss if v[0]==n1}
            t=k//2;dlo=-min(t,c1,n2-c2);dhi=min(t,n1-c1,c2)
            assert balanced=={(n1,n2,c1+d,c2-d) for d in range(dlo,dhi+1)}
            scopes[k]=(balanced,ss)
        candidates.append((l,r,c1,c2,scopes))
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        for label,f1,f2 in floors:
            for k in (0,2,4):
                results=[]
                for fixed in (0,1):
                    possible=[];robust=[]
                    for l,r,c1,c2,scopes in candidates:
                        ss=scopes[k][fixed];ok=[v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2]
                        rec=(lc*l+uc*r,-c1-c2,l,r,c1,c2)
                        if ok:possible.append((rec,ss,ok))
                        if len(ok)==len(ss):robust.append((rec,ss,ok))
                    results.append((min(possible,key=lambda v:v[0]),min(robust,key=lambda v:v[0])))
                (BP,BR),(UP,UR)=results
                assert UP[0][0]<=BP[0][0]<=BR[0][0]<=UR[0][0]
                r238=next(v for v in ref if v["unit_costs"]==[lc,uc] and v["floor_label"]==label and v["move_cap"]==k)
                assert [str(UP[0][0]),str(UR[0][0])]==[r238["possible"]["cost"],r238["robust"]["cost"]]
                checked_balanced=False
                if k in (0,4):
                    r237=next(v for v in old if v["unit_costs"]==[lc,uc] and v["floor_label"]==label and v["swap_cap"]==k//2)
                    assert [str(BP[0][0]),str(BR[0][0])]==[r237["possible"]["cost"],r237["robust"]["cost"]];checked_balanced=True
                def wire(item):
                    rec,ss,ok=item;cost,_,l,r,c1,c2=rec
                    return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],state_count=len(ss),satisfying_state_count=len(ok),denominator1_range=[min(v[0] for v in ss),max(v[0] for v in ss)],witness=list(min(ok)))
                rows.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,balanced_swap_cap=k//2,balanced_possible=wire(BP),balanced_robust=wire(BR),unbalanced_possible=wire(UP),unbalanced_robust=wire(UR),strict_possible_difference=UP[0][0]<BP[0][0],strict_robust_difference=BR[0][0]<UR[0][0],r237_checked=checked_balanced,r238_checked=True))
    assert len(rows)==105
    return dict(rows=rows,scope="ordinary synthetic balanced vs unbalanced membership with identical total label move cap; balanced states exactly fixed-denominator slice of unbalanced set; not persons",phone_observed=False,causality_established=False)

def bounded_denominator_interval_thresholds():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=equal_move_budget_comparison()["rows"];rows=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def states(c1,c2,k):
        out=set()
        for a in range(min(c1,k)+1):
            for b in range(min(n1-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(n2-c2,k-a-b-c)+1):
                        out.add((n1-a-b+c+d,n2+a+b-c-d,c1-a+c,c2+a-c))
        return out
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};c1,c2=len(ids&wide),len(ids&narrow);scopes={}
        for k in (0,2,4):
            ss=states(c1,c2,k)
            scopes[k]={d:{v for v in ss if abs(v[0]-n1)<=d} for d in range(k+1)}
            assert all(scopes[k][d]<=scopes[k][d+1] for d in range(k))
            assert scopes[k][k]==ss
        candidates.append((l,r,c1,c2,scopes))
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        for label,f1,f2 in floors:
            for k in (0,2,4):
                old=next(v for v in ref if v["unit_costs"]==[lc,uc] and v["floor_label"]==label and v["total_move_cap"]==k);prev=None
                for d in range(k+1):
                    possible=[];robust=[]
                    for l,r,c1,c2,scopes in candidates:
                        ss=scopes[k][d];ok=[v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2]
                        rec=(lc*l+uc*r,-c1-c2,l,r,c1,c2)
                        if ok:possible.append((rec,ss,ok))
                        if len(ok)==len(ss):robust.append((rec,ss,ok))
                    P=min(possible,key=lambda v:v[0]);Q=min(robust,key=lambda v:v[0]);costs=(P[0][0],Q[0][0])
                    if prev:assert costs[0]<=prev[0]<=prev[1]<=costs[1]
                    if d==0:assert list(map(str,costs))==[old["balanced_possible"]["cost"],old["balanced_robust"]["cost"]]
                    if d==k:assert list(map(str,costs))==[old["unbalanced_possible"]["cost"],old["unbalanced_robust"]["cost"]]
                    def wire(item):
                        rec,ss,ok=item;cost,_,l,r,c1,c2=rec
                        return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],state_count=len(ss),satisfying_state_count=len(ok),denominator1_range=[min(v[0] for v in ss),max(v[0] for v in ss)],witness=list(min(ok)))
                    rows.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,denominator_deviation_cap=d,possible=wire(P),robust=wire(Q),strict_possible_drop=bool(prev and costs[0]<prev[0]),strict_robust_rise=bool(prev and costs[1]>prev[1]),endpoint_checks=int(d==0)+int(d==k)))
                    prev=costs
    assert len(rows)==315
    return dict(rows=rows,scope="ordinary synthetic fixed total label move cap and separately bounded denominator deviation; exact nested joint state sets and endpoint consistency, not persons",phone_observed=False,causality_established=False)

def asymmetric_denominator_cap_thresholds():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=bounded_denominator_interval_thresholds()["rows"];rows=[];certificates=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def states(c1,c2,k):
        out=set()
        for a in range(min(c1,k)+1):
            for b in range(min(n1-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(n2-c2,k-a-b-c)+1):
                        out.add((n1-a-b+c+d,n2+a+b-c-d,c1-a+c,c2+a-c))
        return out
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};c1,c2=len(ids&wide),len(ids&narrow);scopes={}
        for k in (0,2,4):
            ss=states(c1,c2,k)
            scopes[k]={(dl,du):{v for v in ss if n1-dl<=v[0]<=n1+du} for dl in range(k+1) for du in range(k+1)}
            assert all(scopes[k][dl,du]<=scopes[k][min(k,dl+1),min(k,du+1)] for dl,du in scopes[k])
            assert scopes[k][k,k]==ss
        candidates.append((l,r,c1,c2,scopes))
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        for label,f1,f2 in floors:
            for k in (0,2,4):
                old={v["denominator_deviation_cap"]:v for v in ref if v["unit_costs"]==[lc,uc] and v["floor_label"]==label and v["total_move_cap"]==k};grid={}
                for dl,du in itertools.product(range(k+1),repeat=2):
                    possible=[];robust=[]
                    for l,r,c1,c2,scopes in candidates:
                        ss=scopes[k][dl,du];ok=[v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2]
                        rec=(lc*l+uc*r,-c1-c2,l,r,c1,c2)
                        if ok:possible.append((rec,ss,ok))
                        if len(ok)==len(ss):robust.append((rec,ss,ok))
                    P=min(possible,key=lambda v:v[0]);Q=min(robust,key=lambda v:v[0]);costs=(P[0][0],Q[0][0])
                    for prev in (grid.get((dl-1,du)),grid.get((dl,du-1))):
                        if prev:assert costs[0]<=prev[0]<=prev[1]<=costs[1]
                    if dl==du:assert list(map(str,costs))==[old[dl]["possible"]["cost"],old[dl]["robust"]["cost"]]
                    def wire(item):
                        rec,ss,ok=item;cost,_,l,r,c1,c2=rec
                        return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],state_count=len(ss),satisfying_state_count=len(ok),denominator1_range=[min(v[0] for v in ss),max(v[0] for v in ss)],witness=list(min(ok)))
                    grid[dl,du]=costs
                    rows.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,possible=wire(P),robust=wire(Q),diagonal_check=dl==du))
                for mode in (0,1):
                    eligible={z for z,v in grid.items() if v[mode]==grid[k,k][mode]}
                    pareto=sorted(z for z in eligible if not any(y!=z and y[0]<=z[0] and y[1]<=z[1] for y in eligible))
                    certificates.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,mode=["possible","robust"][mode],target=str(grid[k,k][mode]),minimal_caps=[list(z) for z in pareto]))
    assert len(rows)==1225 and len(certificates)==210
    return dict(rows=rows,certificates=certificates,scope="ordinary synthetic fixed total label move cap and separately bounded asymmetric denominator deviation; exact nested joint state sets and endpoint consistency, not persons",phone_observed=False,causality_established=False)

def directional_move_cap_thresholds():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"];ref=asymmetric_denominator_cap_thresholds()["rows"];rows=[];certificates=[]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;n1,n2=len(wide),len(narrow);assert n1==n2==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def states(c1,c2,k,dl,du):
        out=set()
        for a in range(min(c1,k)+1):
            for b in range(min(n1-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(n2-c2,k-a-b-c)+1):
                        if a+b<=dl and c+d<=du:out.add((n1-a-b+c+d,n2+a+b-c-d,c1-a+c,c2+a-c))
        return out
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};c1,c2=len(ids&wide),len(ids&narrow);scopes={}
        for k in (0,2,4):
            ss=states(c1,c2,k,k,k)
            scopes[k]={(dl,du):states(c1,c2,k,dl,du) for dl in range(k+1) for du in range(k+1)}
            assert all(vs<={v for v in ss if n1-dl<=v[0]<=n1+du} for (dl,du),vs in scopes[k].items())
            assert all(scopes[k][dl,du]<=scopes[k][min(k,dl+1),min(k,du+1)] for dl,du in scopes[k])
            assert scopes[k][k,k]==ss
        candidates.append((l,r,c1,c2,scopes))
    for lc,uc in ((1,1),(1,2),(2,1),(1,4),(4,1)):
        for label,f1,f2 in floors:
            for k in (0,2,4):
                old={(v["down_cap"],v["up_cap"]):v for v in ref if v["unit_costs"]==[lc,uc] and v["floor_label"]==label and v["total_move_cap"]==k};grid={}
                for dl,du in itertools.product(range(k+1),repeat=2):
                    possible=[];robust=[]
                    for l,r,c1,c2,scopes in candidates:
                        ss=scopes[k][dl,du];ok=[v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2]
                        rec=(lc*l+uc*r,-c1-c2,l,r,c1,c2)
                        if ok:possible.append((rec,ss,ok))
                        if len(ok)==len(ss):robust.append((rec,ss,ok))
                    P=min(possible,key=lambda v:v[0]);Q=min(robust,key=lambda v:v[0]);costs=(P[0][0],Q[0][0])
                    for prev in (grid.get((dl-1,du)),grid.get((dl,du-1))):
                        if prev:assert costs[0]<=prev[0]<=prev[1]<=costs[1]
                    net=old[dl,du];nc=(F(net["possible"]["cost"]),F(net["robust"]["cost"]));assert nc[0]<=costs[0]<=costs[1]<=nc[1]
                    if dl==du==k:assert costs==nc
                    def wire(item):
                        rec,ss,ok=item;cost,_,l,r,c1,c2=rec
                        return dict(cost=str(cost),radii=list(map(str,(l,r))),nominal_counts=[c1,c2],state_count=len(ss),satisfying_state_count=len(ok),denominator1_range=[min(v[0] for v in ss),max(v[0] for v in ss)],witness=list(min(ok)))
                    grid[dl,du]=costs
                    rows.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,possible=wire(P),robust=wire(Q),net_costs=list(map(str,nc)),strict_possible_rise=costs[0]>nc[0],strict_robust_drop=costs[1]<nc[1],endpoint_check=dl==du==k))
                for mode in (0,1):
                    eligible={z for z,v in grid.items() if v[mode]==grid[k,k][mode]}
                    pareto=sorted(z for z in eligible if not any(y!=z and y[0]<=z[0] and y[1]<=z[1] for y in eligible))
                    certificates.append(dict(unit_costs=[lc,uc],floor_label=label,total_move_cap=k,mode=["possible","robust"][mode],target=str(grid[k,k][mode]),minimal_caps=[list(z) for z in pareto]))
    assert len(rows)==1225 and len(certificates)==210
    return dict(rows=rows,certificates=certificates,scope="ordinary synthetic fixed total label move cap and separately bounded gross directional move counts versus net denominator deviation; exact subset, monotone and endpoint consistency, not persons",phone_observed=False,causality_established=False)

def gross_net_cancellation_state_support():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;assert len(wide)==len(narrow)==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    nominal={}
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};counts=(len(ids&wide),len(ids&narrow))
        nominal.setdefault(counts,[]).append([str(l),str(r)])
    rows=[];analytic_checks=0
    for (c1,c2),radii in sorted(nominal.items()):
        for k in (0,2,4):
            paths={}
            for a in range(min(c1,k)+1):
                for b in range(min(48-c1,k-a)+1):
                    for c in range(min(c2,k-a-b)+1):
                        for d in range(min(48-c2,k-a-b-c)+1):
                            state=(48-a-b+c+d,48+a+b-c-d,c1-a+c,c2+a-c)
                            paths.setdefault(state,[]).append((a,b,c,d))
            def minima(v):
                dn=v[0]-48;dc=v[2]-c1;df=dn-dc
                out=max(-dc,0)+max(-df,0);inc=max(dc,0)+max(df,0)
                return out,inc
            for v,ps in paths.items():
                a,b=minima(v)
                assert a+b<=k and (a,b) in {(x+y,z+t) for x,y,z,t in ps}
                assert all(x+y>=a and z+t>=b for x,y,z,t in ps)
                analytic_checks+=1
            for dl,du in itertools.product(range(k+1),repeat=2):
                net={v for v in paths if -dl<=v[0]-48<=du}
                gross={v for v,ps in paths.items() if any(a+b<=dl and c+d<=du for a,b,c,d in ps)}
                predicted={v for v in paths if minima(v)[0]<=dl and minima(v)[1]<=du}
                assert gross==predicted and gross<=net
                lost=net-gross
                witness=None
                if lost:
                    v=min(lost);a,b=minima(v);dn=v[0]-48;dc=v[2]-c1
                    assert a>dl or b>du
                    witness=dict(state=list(v),net_delta=dn,selected_delta=dc,unselected_delta=dn-dc,minimal_gross=[a,b],minimum_cancelling_pairs=min(a,b),path=list(min(ps for ps in paths[v] if ps[0]+ps[1]==a and ps[2]+ps[3]==b)))
                rows.append(dict(nominal_counts=[c1,c2],candidate_radii_count=len(radii),total_move_cap=k,down_cap=dl,up_cap=du,net_states=len(net),gross_states=len(gross),lost_states=len(lost),same_support=not lost,zero_net_lost=sum(v[0]==48 for v in lost),largest_minimum_cancelling_pairs=max((min(minima(v)) for v in lost),default=0),witness=witness))
    assert len(rows)==len(nominal)*35
    return dict(rows=rows,unique_nominal_count_pairs=len(nominal),candidate_rectangles=sum(map(len,nominal.values())),analytic_state_minimum_checks=analytic_checks,scope="ordinary synthetic selected/unselected move counts, exact enumeration and analytic per-state gross minima; no persons",phone_observed=False,causality_established=False)

def analytic_fixed_net_count_intervals():
    from fractions import Fraction as F
    prior=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide;assert len(wide)==len(narrow)==48
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    nominal=set()
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};nominal.add((len(ids&wide),len(ids&narrow)))
    rows=[];checks=0
    def interval(lo,hi):return set(range(lo,hi+1)) if lo<=hi else set()
    def wire(values):return [min(values),max(values)] if values else None
    for c1,c2 in sorted(nominal):
        for k in (0,2,4):
            paths={}
            for a in range(min(c1,k)+1):
                for b in range(min(48-c1,k-a)+1):
                    for c in range(min(c2,k-a-b)+1):
                        for d in range(min(48-c2,k-a-b-c)+1):
                            t=c+d-a-b;x=c-a
                            paths.setdefault((t,x),[]).append((a+b,c+d))
            for dl,du in itertools.product(range(k+1),repeat=2):
                for t in range(-dl,du+1):
                    # Finite stock, total move budget, then gross directional allowances.
                    lo=max(-c1,t-(48-c2),-((k-t)//2));hi=min(c2,t+(48-c1),(k+t)//2)
                    net=interval(lo,hi)
                    gl=max(lo,-dl,t-du);gh=min(hi,t+dl,du);gross=interval(gl,gh)
                    actual_net={x for (tt,x) in paths if tt==t}
                    actual_gross={x for (tt,x),ps in paths.items() if tt==t and any(o<=dl and i<=du for o,i in ps)}
                    assert net==actual_net and gross==actual_gross and gross<=net
                    checks+=2
                    rows.append(dict(nominal_counts=[c1,c2],total_move_cap=k,down_cap=dl,up_cap=du,net_delta=t,net_selected_delta_interval=wire(net),gross_selected_delta_interval=wire(gross),net_count=len(net),gross_count=len(gross),lost_count=len(net-gross),witness=min(net-gross) if net-gross else None))
    assert len(rows)==153*len(nominal)
    return dict(rows=rows,unique_nominal_pairs=len(nominal),interval_equality_checks=checks,scope="ordinary synthetic fixed net denominator changes and exact integer selected-count intervals, analytical vs direct enumeration, no persons",phone_observed=False,causality_established=False)

def fixed_net_score_floor_intersections():
    from fractions import Fraction as F
    prior=analytic_fixed_net_count_intervals()["rows"]
    floors=[("uniform_"+str(f),f,f) for f in (F(0),F(1,4),F(1,2),F(3,4),F(1))]+[("wide_high",F(3,4),F(1,4)),("narrow_high",F(1,4),F(3,4))]
    def ceil(y):return -(-y.numerator//y.denominator)
    def values(ab):return set(range(ab[0],ab[1]+1)) if ab is not None else set()
    def wire(xs):return [min(xs),max(xs)] if xs else None
    rows=[];checks=0;summary={}
    for r in prior:
        c1,c2=r["nominal_counts"];t=r["net_delta"]
        n=values(r["net_selected_delta_interval"]);g=values(r["gross_selected_delta_interval"])
        key=(c1,c2,r["total_move_cap"],r["down_cap"],r["up_cap"])
        for label,f1,f2 in floors:
            lo=ceil(f1*(48+t))-c1;hi=c2-ceil(f2*(48-t))
            nu={x for x in n if lo<=x<=hi};gu={x for x in g if lo<=x<=hi}
            en={x for x in n if F(c1+x,48+t)>=f1 and F(c2-x,48-t)>=f2}
            eg={x for x in g if F(c1+x,48+t)>=f1 and F(c2-x,48-t)>=f2}
            assert nu==en and gu==eg and gu<=nu
            checks+=2
            stats=summary.setdefault((*key,label),[0,0,0,0])
            stats[0]+=len(n);stats[1]+=len(nu);stats[2]+=len(g);stats[3]+=len(gu)
            rows.append([*key,t,label,lo,hi,wire(nu),wire(gu),len(n),len(nu),len(g),len(gu)])
    packed=[]
    for key,v in sorted(summary.items()):
        n,ns,g,gs=v
        assert gs<=ns and g<=n and g>0
        packed.append([*key,*v,ns>0,gs>0,ns==n,gs==g])
    assert len(rows)==1377*7 and len(packed)==315*7
    return dict(columns=["N_selected1","N_selected2","total_move_cap","down_cap","up_cap","net_delta","floor_label","floor_x_min","floor_x_max","net_feasible_interval","gross_feasible_interval","net_support","net_satisfying","gross_support","gross_satisfying"],rows=rows,summary_columns=["N_selected1","N_selected2","total_move_cap","down_cap","up_cap","floor_label","net_support","net_satisfying","gross_support","gross_satisfying","net_possible","gross_possible","net_robust","gross_robust"],summary=packed,exact_rational_check_count=checks,scope="ordinary synthetic fixed net and two-cohort floor conjunction; analytic integer intersection vs exact rational enumeration, no persons",phone_observed=False,causality_established=False)

def analytic_minimum_cost_recovery():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r242-next-lineage-scope-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="23a1069052d0f1bf7b1e23b029d0872cfa6b5d08"
    ref=json.loads(raw)["directional_move_cap_thresholds"]["rows"]
    prior=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};candidates.append((l,r,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    assert len(summaries)==2205
    rows=[];checks=0
    for old in ref:
        lc,uc=old["unit_costs"];k=old["total_move_cap"];dl=old["down_cap"];du=old["up_cap"];label=old["floor_label"]
        modes=[]
        for idx,mode in enumerate(("possible","robust")):
            for support in ("net","gross"):
                eligible=[]
                for l,r,c1,c2 in candidates:
                    z=summaries[c1,c2,k,dl,du,label]
                    ok=z[4+idx*2+(support=="gross")]
                    if ok:eligible.append((lc*l+uc*r,-c1-c2,l,r,c1,c2,z))
                assert eligible
                best=min(eligible,key=lambda v:v[:6]);cost,_,l,r,c1,c2,z=best
                tied=sum(x[0]==cost for x in eligible);higher=[x[0] for x in eligible if x[0]>cost];gap=min(higher)-cost if higher else None
                if support=="gross":
                    v=old[mode]
                    assert str(cost)==v["cost"] and list(map(str,(l,r)))==v["radii"] and [c1,c2]==v["nominal_counts"]
                    assert z[2]==v["state_count"] and z[3]==v["satisfying_state_count"]
                else:
                    assert str(cost)==old["net_costs"][idx]
                checks+=1
                modes.append([str(cost),str(l),str(r),c1,c2,z[0 if support=="net" else 2],z[1 if support=="net" else 3],len(eligible),tied,str(gap) if gap is not None else None])
        rows.append([lc,uc,label,k,dl,du,*modes])
    assert len(rows)==1225 and checks==4900
    return dict(columns=["lower_unit_cost","upper_unit_cost","floor_label","total_move_cap","down_cap","up_cap","net_possible","gross_possible","net_robust","gross_robust"],mode_columns=["cost","lower_radius","upper_radius","nominal_selected1","nominal_selected2","state_count","satisfying_count","eligible_rectangles","cost_tie_count","next_distinct_cost_gap"],rows=rows,prior_archive_blob=blob,prior_archive_commit="c62838fdfc28bfdbc0a03e82aa3c173f597851d7",threshold_match_count=checks,scope="ordinary synthetic analytical interval decision minima versus immutable actual R242 archived enumeration, no persons",phone_observed=False,causality_established=False)

def continuous_cost_ratio_optimal_intervals():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r246-next-scope-ancestry-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="b824105032b60396d057041a106a1631e73952d2"
    ref=json.loads(raw)["analytic_minimum_cost_recovery"]["rows"]
    prior=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(prior)]
    wide={i for i,z in enumerate(prior) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(prior)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};candidates.append((l,r,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    old={}
    for v in ref:old.setdefault(tuple(v[2:6]),[]).append(v)
    rows=[];checks=0
    for (label,k,dl,du),refs in sorted(old.items()):
        for idx,mode in enumerate(("net_possible","gross_possible","net_robust","gross_robust")):
            eligible=[(l,r,c1,c2) for l,r,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
            intervals=[]
            for l,r,c1,c2 in eligible:
                lo,hi=F(1,4),F(4);ok=True
                for a,b,_,_ in eligible:
                    slope=l-a;rhs=b-r
                    if slope>0:hi=min(hi,rhs/slope)
                    elif slope<0:lo=max(lo,rhs/slope)
                    elif rhs<0:ok=False
                if ok and lo<=hi:intervals.append((l,r,c1,c2,lo,hi))
            endpoints=sorted({F(1,4),F(4)}|{z for v in intervals for z in v[4:]})
            probes=sorted(set(endpoints)|{(a+b)/2 for a,b in zip(endpoints,endpoints[1:])})
            for q in probes:
                val=min(q*l+r for l,r,_,_ in eligible)
                actual={(l,r,c1,c2) for l,r,c1,c2 in eligible if q*l+r==val}
                predicted={(l,r,c1,c2) for l,r,c1,c2,lo,hi in intervals if lo<=q<=hi}
                assert actual==predicted and actual;checks+=1
            for v in refs:
                lc,uc=v[:2];q=F(lc,uc);best=min((q*l+r,-c1-c2,l,r,c1,c2) for l,r,c1,c2 in eligible)
                assert str(best[0]*uc)==v[6+idx][0] and list(map(str,best[2:4]))==v[6+idx][1:3]
            rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,eligible_count=len(eligible),intervals=[[str(l),str(r),c1,c2,str(lo),str(hi)] for l,r,c1,c2,lo,hi in intervals],breakpoints=list(map(str,endpoints)),probe_count=len(probes),discrete_checks=len(refs)))
    assert len(rows)==980
    return dict(rows=rows,interval_columns=["lower_radius","upper_radius","nominal1","nominal2","ratio_min","ratio_max"],ratio_scope=["1/4","4"],exact_probe_checks=checks,prior_archive_blob=blob,scope="ordinary synthetic continuous relative cost sensitivity, exact rational inequalities, no persons",phone_observed=False,causality_established=False)

def minimax_ratio_regret():
    from fractions import Fraction as F
    prior=continuous_cost_ratio_optimal_intervals()["rows"]
    raw=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(raw)]
    wide={i for i,z in enumerate(raw) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(raw)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,r in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=r for a,b in vs)};candidates.append((l,r,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    rows=[];checks=0
    for p in prior:
        label,k,dl,du,mode=(p[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
        idx=("net_possible","gross_possible","net_robust","gross_robust").index(mode)
        eligible=[(l,r,c1,c2) for l,r,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
        previous=None
        for lo,hi in ((F(1,4),F(4)),(F(1,2),F(2)),(F(3,4),F(5,4))):
            knots=sorted({lo,hi}|{F(x) for x in p["breakpoints"] if lo<F(x)<hi})
            probes=sorted(set(knots)|{(a+b)/2 for a,b in zip(knots,knots[1:])})
            opt={q:min(q*l+r for l,r,_,_ in eligible) for q in probes}
            vals=[]
            for l,r,c1,c2 in eligible:
                losses=[q*l+r-opt[q] for q in probes]
                worst=max(lo*l+r-opt[lo],hi*l+r-opt[hi])
                assert max(losses)==worst;checks+=1
                vals.append((worst,-c1-c2,l,r,c1,c2,lo*l+r-opt[lo],hi*l+r-opt[hi]))
            best=min(vals);v,_,l,r,c1,c2,a,b=best
            if previous is not None:assert v<=previous
            previous=v
            ties=sum(x[0]==v for x in vals)
            rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=list(map(str,(lo,hi))),regret=str(v),chosen=[str(l),str(r),c1,c2],endpoint_regrets=list(map(str,(a,b))),tie_count=ties,eligible_count=len(eligible),probe_count=len(probes)))
    assert len(rows)==2940
    return dict(rows=rows,endpoint_max_checks=checks,scope="ordinary synthetic normalized cost regret over nested uncertain ratio bands, not real money or persons",phone_observed=False,causality_established=False)

def zero_regret_ratio_width():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r248-next-chain-scope-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="73e090b29b433b286adba203e64d0fe7fde263dd"
    previous=json.loads(raw)["minimax_ratio_regret"]["rows"]
    prior=continuous_cost_ratio_optimal_intervals()["rows"]
    key=lambda p:tuple(p[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
    old={}
    for p in previous:old.setdefault(key(p),[]).append(p)
    rows=[];checks=0
    for p in prior:
        intervals=[(F(l),F(r),c1,c2,F(a),F(b)) for l,r,c1,c2,a,b in p["intervals"]]
        for v in old[key(p)]:
            lo,hi=map(F,v["ratio_band"])
            assert any(a<=lo and hi<=b for l,r,c1,c2,a,b in intervals)==(F(v["regret"])==0)
            checks+=1
        for center in (F(1,2),F(1),F(2)):
            options=[(min(center-a,b-center),b-a,-c1-c2,l,r,c1,c2,a,b) for l,r,c1,c2,a,b in intervals if a<=center<=b]
            assert options
            rad=max(z[0] for z in options)
            best=min(z for z in options if z[0]==rad);_,_,_,l,r,c1,c2,a,b=best
            assert a<=center-rad<=center+rad<=b
            assert not any(lo<=center-rad and center+rad<=hi and min(center-lo,hi-center)>rad for _,_,_,_,lo,hi in intervals)
            domain=min(center-F(1,4),F(4)-center)
            rows.append(dict(floor_label=p["floor_label"],total_move_cap=p["total_move_cap"],down_cap=p["down_cap"],up_cap=p["up_cap"],mode=p["mode"],center=str(center),radius=str(rad),band=list(map(str,(center-rad,center+rad))),chosen=[str(l),str(r),c1,c2],optimal_interval=list(map(str,(a,b))),domain_limited=rad==domain,tie_count=sum(z[0]==rad for z in options)))
    assert len(rows)==2940 and checks==2940
    return dict(rows=rows,prior_zero_regret_checks=checks,prior_archive_blob=blob,scope="ordinary synthetic largest symmetric additive zero-regret ratio radius about predeclared center; exact closed intervals, no persons",phone_observed=False,causality_established=False)

def multiplicative_zero_regret_width():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r249-next-scope-lineage-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="0aee0dd475166eacf6e15b3bbf5046cb0925a31a"
    prior=json.loads(raw)["zero_regret_ratio_width"]["rows"]
    envelopes=continuous_cost_ratio_optimal_intervals()["rows"]
    key=lambda p:tuple(p[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
    lookup={key(p):p for p in envelopes};rows=[];checks=0
    for p in prior:
        c=F(p["center"]);r=F(p["radius"])
        intervals=[(F(l),F(u),c1,c2,F(a),F(b)) for l,u,c1,c2,a,b in lookup[key(p)]["intervals"]]
        opts=[(min(c/a,b/c),b-a,-c1-c2,l,u,c1,c2,a,b) for l,u,c1,c2,a,b in intervals if a<=c<=b]
        factor=max(x[0] for x in opts);_,_,_,l,u,c1,c2,a,b=min(x for x in opts if x[0]==factor)
        assert a<=c/factor<=c*factor<=b
        assert (factor==1)==(r==0)
        assert c*(1-1/factor)<=r<c and factor>=1+r/c
        checks+=3
        chosen=[str(l),str(u),c1,c2]
        rows.append(dict(floor_label=p["floor_label"],total_move_cap=p["total_move_cap"],down_cap=p["down_cap"],up_cap=p["up_cap"],mode=p["mode"],center=str(c),factor=str(factor),band=list(map(str,(c/factor,c*factor))),chosen=chosen,optimal_interval=list(map(str,(a,b))),additive_radius=str(r),additive_chosen=p["chosen"],changed_choice=chosen!=p["chosen"],domain_limited=factor==min(c/F(1,4),F(4)/c),tie_count=sum(x[0]==factor for x in opts)))
    assert len(rows)==2940 and checks==8820
    return dict(rows=rows,exact_comparator_checks=checks,prior_archive_blob=blob,scope="ordinary synthetic exact multiplicative zero-regret width and additive containment comparator, no persons",phone_observed=False,causality_established=False)

def randomized_minimax_ratio_regret():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r248-next-chain-scope-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="73e090b29b433b286adba203e64d0fe7fde263dd"
    prior=json.loads(raw)["minimax_ratio_regret"]["rows"]
    r=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(r)]
    wide={i for i,z in enumerate(r) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(r)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,u in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=u for a,b in vs)};candidates.append((l,u,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    rows=[];checks=0
    for old in prior:
        label,k,dl,du,mode=(old[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
        idx=("net_possible","gross_possible","net_robust","gross_robust").index(mode)
        eligible=[(l,u,c1,c2) for l,u,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
        lo,hi=map(F,old["ratio_band"])
        olo=min(lo*l+u for l,u,_,_ in eligible);ohi=min(hi*l+u for l,u,_,_ in eligible)
        loss=[(lo*l+u-olo,hi*l+u-ohi) for l,u,_,_ in eligible]
        pure=min(max(x) for x in loss);assert pure==F(old["regret"])
        options=[(max(x),i,i,F(1),*x) for i,x in enumerate(loss)]
        for i,j in itertools.combinations(range(len(loss)),2):
            a,b=loss[i];c,d=loss[j];den=(a-b)-(c-d)
            if den:
                p=(d-c)/den
                if 0<p<1:
                    x=p*a+(1-p)*c;y=p*b+(1-p)*d
                    assert x==y
                    options.append((max(x,y),i,j,p,x,y));checks+=1
        value,i,j,p,x,y=min(options)
        assert value<=pure
        # A nonnegative convex mixture of the two endpoint losses is a lower bound
        # for all distributions; obtain a supporting dual alpha by linear inequalities.
        low,high=F(0),F(1)
        for a,b in loss:
            slope=a-b;rhs=value-b
            if slope>0:low=max(low,rhs/slope)
            elif slope<0:high=min(high,rhs/slope)
            else:assert b>=value
        assert low<=high
        alpha=low;assert min(alpha*a+(1-alpha)*b for a,b in loss)==value
        wire=lambda v:[str(v[0]),str(v[1]),v[2],v[3]]
        rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=old["ratio_band"],pure_regret=str(pure),mixed_regret=str(value),improvement=str(pure-value),first=wire(eligible[i]),second=wire(eligible[j]),first_probability=str(p),endpoint_expected_regrets=list(map(str,(x,y))),dual_endpoint_weight=str(alpha),eligible_count=len(eligible),candidate_pair_crossings=len(options)-len(loss)))
    assert len(rows)==2940
    return dict(rows=rows,pair_crossing_checks=checks,dual_certificates=len(rows),prior_archive_blob=blob,scope="ordinary synthetic expected normalized cost comparator only, exact two-action convex combination and dual supporting lower bound; not actual randomized deployment or persons",phone_observed=False,causality_established=False)

def finite_probability_grid_regret():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r251-next-scope-anchor-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="69985b8504f8449e680f64ab4c6206b263490143"
    prior=json.loads(raw)["randomized_minimax_ratio_regret"]["rows"]
    r=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(r)]
    wide={i for i,z in enumerate(r) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(r)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,u in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=u for a,b in vs)};candidates.append((l,u,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    rows=[];checks=0
    for old in prior:
        label,k,dl,du,mode=(old[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
        idx=("net_possible","gross_possible","net_robust","gross_robust").index(mode)
        eligible=[(l,u,c1,c2) for l,u,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
        lo,hi=map(F,old["ratio_band"]);olo=min(lo*l+u for l,u,_,_ in eligible);ohi=min(hi*l+u for l,u,_,_ in eligible)
        loss=[(lo*l+u-olo,hi*l+u-ohi) for l,u,_,_ in eligible]
        pure=F(old["pure_regret"]);mixed=F(old["mixed_regret"]);assert pure==min(max(x) for x in loss)
        previous=pure
        for n in (2,4,8,16):
            opts=[(max(x),max(x),i,i,n,*x) for i,x in enumerate(loss)]
            for i,j in itertools.combinations(range(len(loss)),2):
                a,b=loss[i];c,d=loss[j]
                for k0 in range(1,n):
                    p=F(k0,n);x=p*a+(1-p)*c;y=p*b+(1-p)*d
                    opts.append((max(x,y),max(a,b,c,d),i,j,k0,x,y));checks+=1
            best=min(opts);value,realized,i,j,k0,x,y=best
            assert mixed<=value<=previous and realized>=pure
            assert min(v[1] for v in opts)==pure
            previous=value
            wire=lambda v:[str(v[0]),str(v[1]),v[2],v[3]]
            rows.append([label,k,dl,du,mode,*old["ratio_band"],n,str(pure),str(mixed),str(value),str(value-mixed),str(realized),wire(eligible[i]),wire(eligible[j]),str(F(k0,n)),str(x),str(y)])
    assert len(rows)==11760
    return dict(columns=["floor_label","total_move_cap","down_cap","up_cap","mode","ratio_lo","ratio_hi","denominator","pure_regret","continuous_mixed_regret","grid_expected_regret","grid_gap","worst_realized_regret","first","second","first_probability","expected_lo_regret","expected_hi_regret"],rows=rows,pair_grid_evaluations=checks,prior_archive_blob=blob,scope="ordinary synthetic two-candidate probability grids, exact expected regret versus worst positive-support realization; not arbitrary multi-action grid or deployed policy",phone_observed=False,causality_established=False)

def finite_grid_quantization_bound():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,expected):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==expected
        return json.loads(raw)
    prior=read("scm-gate002-r251-next-scope-anchor-bands.json","69985b8504f8449e680f64ab4c6206b263490143")["randomized_minimax_ratio_regret"]["rows"]
    files={2:"79b7fe9e3e8a52c7ebaf08805dcd2078fe073de0",4:"8ea7b11aec6167f038c6693b571d305b8d4699c6",8:"aff459d164d5236d62c193525c905f24604f96cc",16:"e199289a748605947e318bd52f06e9723b20b734"}
    rows=[];checks=0
    for n,blob in files.items():
        grid=read(f"scm-gate002-r252-next-anchor-scope-bands{n}.json",blob)["finite_probability_grid_regret"]["rows"]
        assert len(grid)==len(prior)
        for old,g in zip(prior,grid):
            label,k,dl,du,mode=(old[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
            assert g[:8]==[label,k,dl,du,mode,*old["ratio_band"],n]
            lo,hi=map(F,old["ratio_band"]);l1,u1=map(F,old["first"][:2]);l2,u2=map(F,old["second"][:2])
            p=F(old["first_probability"]);v=F(old["mixed_regret"]);a,b=map(F,old["endpoint_expected_regrets"])
            d1=lo*(l1-l2)+u1-u2;d2=hi*(l1-l2)+u1-u2
            lipschitz=max(abs(d1),abs(d2))
            j=(p*n).numerator//(p*n).denominator;nearest=sorted({F(j,n),F(min(n,j+1),n)})
            test=[(max(a+(q-p)*d1,b+(q-p)*d2),q) for q in nearest]
            rounded,q=min(test);actual=F(g[10]);gap=actual-v;bound=lipschitz/F(2*n)
            assert v<=actual<=rounded<=v+bound
            assert gap<=bound and ((p*n).denominator!=1 or gap==0)
            checks+=3
            rows.append([label,k,dl,du,mode,str(lo),str(hi),n,str(p),str(q),str(v),str(actual),str(rounded),str(gap),str(rounded-v),str(bound),str(lipschitz),str(d1),str(d2)])
    assert len(rows)==11760
    return dict(columns=["floor_label","total_move_cap","down_cap","up_cap","mode","ratio_lo","ratio_hi","denominator","continuous_p","rounded_p","continuous_regret","grid_optimum","rounded_pair_regret","grid_gap","rounding_gap","uniform_bound","lipschitz","lo_slope","hi_slope"],rows=rows,exact_bound_checks=checks,prior_archive_blobs=files,scope="ordinary synthetic probability quantization using exact rational nearest-grid rounding and Lipschitz envelope, not persons or deployed policy",phone_observed=False,causality_established=False)

def asymmetric_endpoint_loss():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r251-next-scope-anchor-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="69985b8504f8449e680f64ab4c6206b263490143"
    prior=json.loads(raw)["randomized_minimax_ratio_regret"]["rows"]
    r=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(r)]
    wide={i for i,z in enumerate(r) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(r)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,u in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=u for a,b in vs)};candidates.append((l,u,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    rows=[];checks=0
    for old in prior:
        label,k,dl,du,mode=(old[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))
        idx=("net_possible","gross_possible","net_robust","gross_robust").index(mode)
        eligible=[(l,u,c1,c2) for l,u,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
        lo,hi=map(F,old["ratio_band"])
        olo=min(lo*l+u for l,u,_,_ in eligible);ohi=min(hi*l+u for l,u,_,_ in eligible)
        for weight_lo,weight_hi in ((1,1),(1,2),(2,1)):
            loss=[(weight_lo*(lo*l+u-olo),weight_hi*(hi*l+u-ohi)) for l,u,_,_ in eligible]
            pure=min(max(x) for x in loss)
            if weight_lo==weight_hi==1:assert pure==F(old["pure_regret"])
            options=[(max(x),i,i,F(1),*x) for i,x in enumerate(loss)]
            for i,j in itertools.combinations(range(len(loss)),2):
                a,b=loss[i];c,d=loss[j];den=(a-b)-(c-d)
                if den:
                    p=(d-c)/den
                    if 0<p<1:
                        x=p*a+(1-p)*c;y=p*b+(1-p)*d
                        assert x==y
                        options.append((max(x,y),i,j,p,x,y));checks+=1
            value,i,j,p,x,y=min(options)
            assert value<=pure
            if weight_lo==weight_hi==1:assert value==F(old["mixed_regret"])
            # A nonnegative convex mixture of the two endpoint losses is a lower bound
            # for all distributions; obtain a supporting dual alpha by linear inequalities.
            low,high=F(0),F(1)
            for a,b in loss:
                slope=a-b;rhs=value-b
                if slope>0:low=max(low,rhs/slope)
                elif slope<0:high=min(high,rhs/slope)
                else:assert b>=value
            assert low<=high
            alpha=low;assert min(alpha*a+(1-alpha)*b for a,b in loss)==value
            wire=lambda v:[str(v[0]),str(v[1]),v[2],v[3]]
            rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=old["ratio_band"],weights=[weight_lo,weight_hi],pure_regret=str(pure),mixed_regret=str(value),improvement=str(pure-value),first=wire(eligible[i]),second=wire(eligible[j]),first_probability=str(p),endpoint_expected_regrets=list(map(str,(x,y))),dual_endpoint_weight=str(alpha),eligible_count=len(eligible),candidate_pair_crossings=len(options)-len(loss)))
    assert len(rows)==8820
    return dict(rows=rows,pair_crossing_checks=checks,dual_certificates=len(rows),prior_archive_blob=blob,scope="ordinary synthetic asymmetric endpoint penalties on expected normalized regret, exact two-action mix and supporting dual, not actual deployment or persons",phone_observed=False,causality_established=False)
def continuous_penalty_ratio():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    pins={"11":"5b97878494259424306b3e4f2417e16eb436dabb","12":"e7e37be6377acc69e152548a6b9073cd3e0e482f","21":"4175f6a3f4cdd32ff8bbbc2ca97b89091d2129a8"}
    refs={}
    key=lambda p:tuple(p[x] for x in ("floor_label","total_move_cap","down_cap","up_cap","mode"))+tuple(p["ratio_band"])
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r254-next-chain-lineage-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        refs[tag]={key(p):p for p in json.loads(raw)["asymmetric_endpoint_loss"]["rows"]}
    r=asymmetric_corridor_pareto()["rows"]
    profiles=[(i,[tuple(map(F,v["radii"])) for v in z["pareto"]]) for i,z in enumerate(r)]
    wide={i for i,z in enumerate(r) if abs(F(z["weight_endpoints"][1])-F(z["weight_endpoints"][0]))==F(3,5)}
    narrow=set(range(len(r)))-wide
    L=sorted({F(0)}|{v[0] for _,vs in profiles for v in vs});R=sorted({F(0)}|{v[1] for _,vs in profiles for v in vs})
    candidates=[]
    for l,u in itertools.product(L,R):
        ids={i for i,vs in profiles if any(a<=l and b<=u for a,b in vs)};candidates.append((l,u,len(ids&wide),len(ids&narrow)))
    summaries={tuple(z[:6]):z[6:] for z in fixed_net_score_floor_intersections()["summary"]}
    rows=[];checks=0;sample_checks=0
    for z,old in refs["11"].items():
        label,k,dl,du,mode,los,his=z;lo,hi=map(F,(los,his))
        idx=("net_possible","gross_possible","net_robust","gross_robust").index(mode)
        eligible=[(l,u,c1,c2) for l,u,c1,c2 in candidates if summaries[c1,c2,k,dl,du,label][4+idx]]
        olo=min(lo*l+u for l,u,_,_ in eligible);ohi=min(hi*l+u for l,u,_,_ in eligible)
        loss=[(lo*l+u-olo,hi*l+u-ohi) for l,u,_,_ in eligible]
        edges=[]
        if (F(0),F(0)) in loss:
            i=loss.index((F(0),F(0)));edges=[(i,i,F(1,2),F(2))]
        else:
            for i,j in itertools.permutations(range(len(loss)),2):
                a,b=loss[i];c,d=loss[j]
                if not (a<c and b>d):continue
                beta=(b-d)/(c-a+b-d)
                v=beta*a+(1-beta)*b
                if any(beta*x+(1-beta)*y<v for x,y in loss):continue
                lower=max(F(1,2),d/c)
                upper=min(F(2),b/a) if a else F(2)
                if lower<=upper:edges.append((i,j,lower,upper))
        assert edges
        def mix(i,j,t):
            a,b=loss[i];c,d=loss[j]
            if i==j:return F(0),F(1)
            p=(t*c-d)/(b-d+t*(c-a));assert 0<=p<=1
            return t*(p*a+(1-p)*c),p
        points=sorted({F(1,2),F(2)}|{x for e in edges for x in e[2:]})
        probes=sorted(set(points)|{(a+b)/2 for a,b in zip(points,points[1:])}|{F(1)})
        for t in probes:
            pred=[mix(i,j,t)[0] for i,j,a,b in edges if a<=t<=b];assert pred and len(set(pred))==1
            vals=[max(t*a,b) for a,b in loss]
            for i,j in itertools.combinations(range(len(loss)),2):
                a,b=loss[i];c,d=loss[j];den=t*(a-c)-(b-d)
                if den:
                    p=(d-t*c)/den
                    if 0<p<1:vals.append(max(t*(p*a+(1-p)*c),p*b+(1-p)*d))
            assert min(vals)==pred[0];checks+=1
            for tag,ratio,scale in (("11",F(1),1),("12",F(1,2),2),("21",F(2),1)):
                if t==ratio:assert pred[0]*scale==F(refs[tag][z]["mixed_regret"]);sample_checks+=1
        wire=lambda v:[str(v[0]),str(v[1]),v[2],v[3]]
        rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=[los,his],eligible_count=len(eligible),segments=[[wire(eligible[i]),wire(eligible[j]),list(map(str,loss[i])),list(map(str,loss[j])),str(a),str(b)] for i,j,a,b in edges],breakpoints=list(map(str,points)),probe_count=len(probes)))
    assert len(rows)==2940 and sample_checks==8820
    return dict(rows=rows,segment_columns=["first","second","first_unweighted_endpoint_losses","second_unweighted_endpoint_losses","penalty_ratio_min","penalty_ratio_max"],penalty_ratio_domain=["1/2","2"],exact_probe_checks=checks,prior_sample_checks=sample_checks,prior_archive_blobs=pins,scope="ordinary synthetic endpoint penalty ratio lower convex hull segments, exact expected regret; no actual deployment or persons",phone_observed=False,causality_established=False)

def fixed_mixture_penalty_uncertainty():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    pins={"wide":"113c11065178cf53a6a0f67fa9ecacd80ca40322","middle":"4cdcd38c01fbd104c1fcc5a4427b10cb0ef18f7f","narrow":"224aaaa47d32bdfef2476866be3a86713cabb78c"}
    prior=[]
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r255-next-lineage-scope-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        prior+=json.loads(raw)["continuous_penalty_ratio"]["rows"]
    rows=[];checks=0
    for r in prior:
        assert len(r["segments"])==1
        A,B,loss_A,loss_B,tlo,thi=r["segments"][0];a,b=map(F,loss_A);c,d=map(F,loss_B)
        assert [tlo,thi]==["1/2","2"]
        assert a==d==0 and ((b==c==0) or (b>0 and c>0))
        def informed(t):
            return t*b*c/(b+t*c) if b+c else F(0)
        for lo,hi in ((F(1,2),F(2)),(F(3,4),F(5,4)),(F(1),F(2))):
            vlo,vhi=informed(lo),informed(hi)
            # For fixed p on A, expected losses are X=(1-p)c, Y=p*b.
            # Any nonnegative feasible loss pair is weakly dominated by a point on
            # this certified axis-intercept supporting segment.
            # Informed value increasing and concave: max regret excess is at endpoints.
            lines=[(-lo*c,lo*c-vlo), (b,-vlo),(-hi*c,hi*c-vhi),(b,-vhi)]
            options={F(0),F(1)}
            for (u,v),(x,y) in itertools.combinations(lines,2):
                if u!=x:
                    p=(y-v)/(u-x)
                    if 0<=p<=1:options.add(p)
            excess,p=min((max(u*p+v for u,v in lines),p) for p in options)
            x,y=(1-p)*c,p*b
            endpoint=[max(t*x,y)-informed(t) for t in (lo,hi)]
            assert max(endpoint)==excess and excess>=0
            assert all(max(t*x,y)-informed(t)<=excess for t in (lo,(lo+hi)/2,hi))
            absolute_p=hi*c/(b+hi*c) if b+c else F(0)
            absolute=informed(hi)
            assert max(hi*(1-absolute_p)*c,absolute_p*b)==absolute
            checks+=3
            rows.append(dict(floor_label=r["floor_label"],total_move_cap=r["total_move_cap"],down_cap=r["down_cap"],up_cap=r["up_cap"],mode=r["mode"],ratio_band=r["ratio_band"],penalty_uncertainty=list(map(str,(lo,hi))),first=A,second=B,loss_A=loss_A,loss_B=loss_B,informed_endpoints=list(map(str,(vlo,vhi))),absolute_fixed_p=str(absolute_p),absolute_worst=str(absolute),informed_worst=str(vhi),excess_fixed_p=str(p),excess_worst=str(excess),excess_endpoints=list(map(str,endpoint)),candidate_probability_count=len(options)))
    assert len(rows)==8820 and checks==26460
    return dict(rows=rows,exact_checks=checks,prior_archive_blobs=pins,scope="ordinary synthetic fixed mixture vs informed penalty ratio; absolute worst and worst excess over informed are distinct, no actual deployment or persons",phone_observed=False,causality_established=False)

def finite_penalty_excess_grid():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    prior=[]
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r256-next-scope-anchor-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        prior+=json.loads(raw)["fixed_mixture_penalty_uncertainty"]["rows"]
    rows=[];checks=0;evals=0
    for r in prior:
        a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"])
        assert a==d==0
        pL=L*c/(b+L*c) if b+c else F(0);pH=H*c/(b+H*c) if b+c else F(0)
        VL=b*pL;VH=b*pH
        pstar=(H*c+VL-VH)/(b+H*c) if b+c else F(0)
        e=pH*(VH-VL)
        assert pstar==F(r["excess_fixed_p"]) and e==F(r["excess_worst"])
        prev=None;grid=[]
        def excess(p):return max(max(L*(1-p)*c,p*b)-VL,max(H*(1-p)*c,p*b)-VH)
        for n in (2,4,8,16):
            v,p=min((excess(F(j,n)),F(j,n)) for j in range(n+1));evals+=n+1
            j=(pstar*n).numerator//(pstar*n).denominator
            bound=max(b,H*c)/F(2*n);near,q=min((excess(x),x) for x in {F(j,n),F(min(n,j+1),n)})
            assert near==v and e<=v<=e+bound
            if prev is not None:assert v<=prev
            prev=v;checks+=3
            grid.append([n,str(p),str(v),str(v-e),str(bound),str(q)])
        rows.append([r["floor_label"],r["total_move_cap"],r["down_cap"],r["up_cap"],r["mode"],*r["ratio_band"],*r["penalty_uncertainty"],str(pstar),str(e),grid])
    assert len(rows)==8820 and checks==105840
    return dict(columns=["floor_label","total_move_cap","down_cap","up_cap","mode","ratio_lo","ratio_hi","penalty_lo","penalty_hi","continuous_p","continuous_excess","grids"],grid_columns=["denominator","best_p","finite_excess","gap","lipschitz_bound","adjacent_best_p"],rows=rows,exact_grid_checks=checks,grid_evaluations=evals,prior_archive_blobs=pins,scope="ordinary synthetic axis edge finite probability excess comparator, exact closed form and uniform bound; no deployed policy or persons",phone_observed=False,causality_established=False)

def exact_grid_probability_threshold():
    import hashlib,math
    from pathlib import Path
    from collections import Counter
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    pins={"wide":"f1310d4a6d0ee961df6042b2df8da2e931808810","middle":"2d0efad3bb12c3c633427f27c54bfd15dd48a6e8","narrow":"db92ec769d1a37e13f7f230e6226edb578e6df7e"}
    rows=[];summary=[];checks=0;global_step=1
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r257-next-anchor-lineage-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        prior=json.loads(raw)["finite_penalty_excess_grid"]["rows"]
        hist=Counter();step=1
        for r in prior:
            p=F(r[9]);e=F(r[10]);d=p.denominator
            assert math.gcd(p.numerator,d)==1 and (d==1)==(e==0)
            hist[d]+=1;step=math.lcm(step,d)
            for g in r[11]:
                n=g[0];assert (F(g[3])==0)==(n%d==0);checks+=1
            probes=[max(1,d-1),d,d+1,2*d]
            aligned=[n%d==0 for n in probes]
            assert aligned[1] and aligned[3] and (aligned[0] and aligned[2])==(d==1)
            checks+=4
            rows.append([*r[:9],str(p),str(e),d,probes,aligned])
        assert len(prior)==2940 and all(step%d==0 for d in hist)
        # Remove each prime factor once; at least one required denominator then fails.
        factors=[];v=step;t=2
        while t*t<=v:
            if v%t==0:
                factors.append(t)
                while v%t==0:v//=t
            t+=1
        if v>1:factors.append(v)
        cert=[[str(f),next(d for d in sorted(hist) if (step//f)%d)] for f in factors]
        summary.append(dict(band=tag,denominator_histogram=[[d,hist[d]] for d in sorted(hist)],common_exact_denominator=str(step),prime_minimality_witnesses=cert))
        global_step=math.lcm(global_step,step)
    assert len(rows)==8820 and checks==70560
    assert all(global_step%int(x["common_exact_denominator"])==0 for x in summary)
    return dict(columns=["floor_label","total_move_cap","down_cap","up_cap","mode","ratio_lo","ratio_hi","penalty_lo","penalty_hi","closed_form_p","continuous_excess","minimum_exact_grid_denominator","probe_denominators","probe_alignment"],rows=rows,band_summary=summary,global_exact_denominator=str(global_step),exact_modular_checks=checks,prior_archive_blobs=pins,scope="ordinary synthetic unique positive-excess minimizer p and modular grid exactness; zero case canonical p=0; huge common denominators computed algebraically, not enumerated or deployed",phone_observed=False,causality_established=False)

def capped_exact_grid_coverage():
    import hashlib,math
    from pathlib import Path
    from collections import Counter
    from fractions import Fraction as F
    pins={"wide":"7e8aca1b467ab08fb4fc3b3285bb9c03451de3ba","middle":"ccf06ca44f10550a729b3c2c71c9faa787ae2758","narrow":"0c08987d46ef1a95c060e2ffb03787491af130f0"}
    base=Path(__file__).resolve().parent.parent/"results";hists={}
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r258-next-lineage-scope-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        packet=json.loads(raw)["exact_grid_probability_threshold"];hist=Counter(r[11] for r in packet["rows"])
        assert hist==Counter(dict(next(x["denominator_histogram"] for x in packet["band_summary"] if x["band"]==tag)))
        hists[tag]=hist
    hists["global"]=sum(hists.values(),Counter())
    rows=[];frontiers={};checks=0
    for tag,h in hists.items():
        # Any n aligns a subset of denominators; its subset LCM m divides n,
        # achieves identical coverage, and is no larger. Enumerate LCM states only.
        candidates={1}
        for d in sorted(h):
            candidates|={math.lcm(v,d) for v in candidates}
        def coverage(n):return sum(v for d,v in h.items() if n%d==0)
        frontier=[];best=-1
        for n in sorted(candidates):
            c=coverage(n)
            if c>best:frontier.append([str(n),c]);best=c
        assert best==sum(h.values())
        frontiers[tag]=dict(unique_lcm_candidates=len(candidates),frontier=frontier)
        for cap in (16,32,64,128,256,1000,10000):
            n,c=max((entry for entry in frontier if int(entry[0])<=cap),key=lambda x:x[1])
            # Independent finite small-cap check, not huge grid enumeration.
            brute=min((-coverage(i),i) for i in range(1,cap+1))
            assert brute==(-c,int(n));checks+=cap
            rows.append(dict(band=tag,cap=cap,least_denominator=n,exact_profiles=c,total_profiles=sum(h.values()),coverage_fraction=str(F(c,sum(h.values()))),aligned_denominators=[d for d in sorted(h) if int(n)%d==0]))
    return dict(rows=rows,frontiers=frontiers,small_cap_checks=checks,prior_archive_blobs=pins,scope="ordinary synthetic maximum exact probability alignment under denominator cap, finite subset LCM frontier and bounded small-cap verification; no deployed policy or persons",phone_observed=False,causality_established=False)

def modular_residue_coverage_gap():
    import hashlib
    from pathlib import Path
    from collections import Counter
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        raw=(base/f"scm-gate002-r256-next-scope-anchor-bands{tag}.json").read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==blob
        for r in json.loads(raw)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"]);e=F(r["excess_worst"])
            assert a==d==0
            groups[p,b,c,L,H,e]+=1
    assert sum(groups.values())==8820
    rows=[];checks=0
    for n in range(1,1001):
        total=F(0);worst=F(0);aligned=0
        for (p,b,c,L,H,e),count in groups.items():
            a,d=p.numerator,p.denominator;rem=(n*a)%d
            gap=min(H*c*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            j=n*a//d;VL=b*L*c/(b+L*c) if b+c else F(0);VH=b*H*c/(b+H*c) if b+c else F(0)
            def loss(q):return max(max(L*(1-q)*c,q*b)-VL,max(H*(1-q)*c,q*b)-VH)
            assert gap==min(loss(F(j,n)),loss(F(min(n,j+1),n)))-e
            assert (gap==0)==(rem==0)
            checks+=2;aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        rows.append([n,aligned,str(total/F(8820)),str(worst)])
    frontier=[]
    for n,c,mn,mx in rows:
        mean,worst=F(mn),F(mx)
        if not any(c0>=c and F(a)<=mean and F(b)<=worst and (c0>c or F(a)<mean or F(b)<worst or n0<n) for n0,c0,a,b in rows if n0<=n):
            frontier.append([n,c,mn,mx])
    caps=[]
    for cap in (16,32,64,128,256,1000):
        scope=rows[:cap]
        cov=min(scope,key=lambda z:(-z[1],z[0]));mean=min(scope,key=lambda z:(F(z[2]),z[0]));worst=min(scope,key=lambda z:(F(z[3]),z[0]))
        caps.append(dict(cap=cap,max_coverage=cov,min_mean_gap=mean,min_worst_gap=worst))
    return dict(columns=["denominator","exact_profiles","mean_excess_gap","worst_excess_gap"],rows=rows,resource_aware_pareto=frontier,caps=caps,unique_group_count=len(groups),exact_residue_checks=checks,prior_archive_blobs=pins,scope="ordinary synthetic finite moderate denominator tradeoffs; exact modular residue formula, coverage versus gap, not deployed policy or persons",phone_observed=False,causality_established=False)

def epsilon_constrained_denominator():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results/scm-gate002-r260-next-chain-scope-bands.json").read_bytes()
    blob=hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
    assert blob=="07461a25a845661c864f4e5ee93001ab5adf04c7"
    prior=json.loads(raw)["modular_residue_coverage_gap"]
    full=[(n,c,F(m),F(w)) for n,c,m,w in prior["rows"]]
    frontier=[(n,c,F(m),F(w)) for n,c,m,w in prior["resource_aware_pareto"]]
    rows=[];checks=0;lookup={}
    coverage=(6801,7022,7243,7464,7685,7906,8127,8820)
    worst=(F(1,10),F(1,50),F(1,100),F(1,500),F(1,1000),F(1,5000),F(0))
    mean=(F(1,100),F(1,1000),F(1,10000),F(1,100000),F(0))
    for i,c in enumerate(coverage):
        for j,w in enumerate(worst):
            for k,m in enumerate(mean):
                feasible=lambda x:x[1]>=c and x[2]<=m and x[3]<=w
                actual=[x for x in full if feasible(x)]
                pf=[x for x in frontier if feasible(x)]
                best=min(actual) if actual else None
                assert best==(min(pf) if pf else None)
                if best:assert all(not feasible(x) for x in full if x[0]<best[0])
                checks+=1
                n=best[0] if best else 1001
                for prev in ((i-1,j,k),(i,j-1,k),(i,j,k-1)):
                    if prev in lookup:assert lookup[prev]<=n
                lookup[i,j,k]=n
                rows.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),minimum_N=best[0] if best else None,achieved=[best[1],str(best[2]),str(best[3])] if best else None,feasible_count=len(actual),frontier_feasible_count=len(pf),scope="N<=1000"))
    assert len(rows)==280
    return dict(rows=rows,exact_minimum_checks=checks,prior_archive_blob=blob,frontier_size=len(frontier),scope="ordinary synthetic epsilon constraints minimum denominator within N<=1000 only, no global infeasibility inference or actual deployed policy",phone_observed=False,causality_established=False)

def certified_extended_epsilon_feasibility():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    eps=read("scm-gate002-r261-next-scope-lineage-bands.json","bda58a80ba845929a839cf4e19228208bc17f71a")["epsilon_constrained_denominator"]["rows"]
    fr=read("scm-gate002-r259-next-scope-chain-bands.json","4debda19dbe2e4bf436cd0ac4dd78a434ad0940b")["capped_exact_grid_coverage"]["frontiers"]["global"]["frontier"]
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        for r in read(f"scm-gate002-r256-next-scope-anchor-bands{tag}.json",blob)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"])
            groups[p,b,H*c]+=1
    assert sum(groups.values())==8820
    def ceil(x):return -(-x.numerator//x.denominator)
    def actual(n):
        aligned=0;total=F(0);worst=F(0)
        for (p,b,h),count in groups.items():
            d=p.denominator;rem=n*p.numerator%d
            gap=min(h*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        return aligned,total/8820,worst
    full=int(fr[-1][0]);rows=[];checks=0
    for z in eps:
        c=z["coverage_floor"];w=F(z["worst_ceiling"]);m=F(z["mean_ceiling"])
        cov=min(int(n) for n,v in fr if v>=c)
        if z["minimum_N"] is not None:
            n=z["minimum_N"];lower=n;method="exact_R261_moderate";bound_base=n
        elif w==0 or m==0:
            n=full;lower=full;method="exact_zero_gap_LCM";bound_base=full
        else:
            opts=[]
            for ns,v in fr:
                if v<c:continue
                step=int(ns)
                pending=[(max(b,h),count) for (p,b,h),count in groups.items() if step%p.denominator]
                Cmax=max((x for x,_ in pending),default=F(0));Cmean=sum((x*count for x,count in pending),F(0))/8820
                N0=max(step,ceil(Cmax/(2*w)),ceil(Cmean/(2*m)))
                nn=((N0+step-1)//step)*step
                opts.append((nn,step))
            n,bound_base=min(opts);lower=max(1001,cov);method="certified_multiple_upper_bound"
        cc,mm,ww=actual(n)
        assert cc>=c and mm<=m and ww<=w and lower<=n
        checks+=1
        rows.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),prior_minimum=z["minimum_N"],certified_N=str(n),lower_bound=str(lower),certificate_method=method,base_multiple=str(bound_base),actual_coverage=cc,actual_mean=str(mm),actual_worst=str(ww),globally_minimal=lower==n))
    assert len(rows)==280
    return dict(rows=rows,exact_witness_checks=checks,prior_epsilon_blob="bda58a80ba845929a839cf4e19228208bc17f71a",scope="ordinary synthetic epsilon feasibility beyond moderate cap; positive-gap multiple bound sufficient not generally minimal; exact zero-gap global LCM necessity; not deployed policy or persons",phone_observed=False,causality_established=False)

def exact_bracket_resolution():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    eps=read("scm-gate002-r261-next-scope-lineage-bands.json","bda58a80ba845929a839cf4e19228208bc17f71a")["epsilon_constrained_denominator"]["rows"]
    fr=read("scm-gate002-r259-next-scope-chain-bands.json","4debda19dbe2e4bf436cd0ac4dd78a434ad0940b")["capped_exact_grid_coverage"]["frontiers"]["global"]["frontier"]
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        for r in read(f"scm-gate002-r256-next-scope-anchor-bands{tag}.json",blob)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"])
            groups[p,b,H*c]+=1
    assert sum(groups.values())==8820
    def ceil(x):return -(-x.numerator//x.denominator)
    def actual(n):
        aligned=0;total=F(0);worst=F(0)
        for (p,b,h),count in groups.items():
            d=p.denominator;rem=n*p.numerator%d
            gap=min(h*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        return aligned,total/8820,worst
    prior=read("scm-gate002-r262-next-lineage-scope-bands.json","4ebb82a4ea064b5a138e019b1b6ff2f22e493587")["certified_extended_epsilon_feasibility"]["rows"]
    scan={n:actual(n) for n in range(1001,1081)}
    resolutions=[]
    for z in prior:
        if z["globally_minimal"]:continue
        c=z["coverage_floor"];w=F(z["worst_ceiling"]);m=F(z["mean_ceiling"]);lo=int(z["lower_bound"]);hi=int(z["certified_N"])
        assert lo>=1001
        candidates=[n for n,(cc,mm,ww) in scan.items() if lo<=n<=hi and cc>=c and mm<=m and ww<=w]
        if not candidates:
            resolutions.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),prior_lower=str(lo),prior_upper=str(hi),minimum_N=None,checked_through=min(hi,1080)))
            continue
        n=min(candidates);cc,mm,ww=scan[n]
        resolutions.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),prior_lower=str(lo),prior_upper=str(hi),minimum_N=n,earlier_failures=n-lo,actual_coverage=cc,actual_mean=str(mm),actual_worst=str(ww)))
    assert len(prior)==280 and len(resolutions)==51
    return dict(rows=resolutions,scan=[dict(N=n,coverage=c,mean=str(m),worst=str(w)) for n,(c,m,w) in scan.items()],retained_exact=sum(z["globally_minimal"] for z in prior),new_exact=sum(z["minimum_N"] is not None for z in resolutions),prior_blob="4ebb82a4ea064b5a138e019b1b6ff2f22e493587",scope="ordinary synthetic finite exact scan with prior proved lower bounds; no actual sensing or deployment")

def exact_minimum_threshold_slack():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=read("scm-gate002-r262-next-lineage-scope-bands.json","4ebb82a4ea064b5a138e019b1b6ff2f22e493587")["certified_extended_epsilon_feasibility"]["rows"]
    new=read("scm-gate002-r263-next-scope-anchor-bands.json","a8a58a475c9071e4e3a98474851458aa8219734f")["exact_bracket_resolution"]["rows"]
    updates={(r["coverage_floor"],r["worst_ceiling"],r["mean_ceiling"]):r for r in new}
    rows=[];hist=Counter()
    for z in prior:
        c=z["coverage_floor"];w=F(z["worst_ceiling"]);m=F(z["mean_ceiling"])
        r=z if z["globally_minimal"] else updates[c,str(w),str(m)]
        n=int(r["certified_N"] if z["globally_minimal"] else r["minimum_N"])
        cc=r["actual_coverage"];ww=F(r["actual_worst"]);mm=F(r["actual_mean"])
        assert cc>=c and ww<=w and mm<=m
        # Tightening any constraints cannot create a feasible earlier N; if the exact prior N still passes, it remains minimal.
        checks={"coverage_plus_one":cc>=c+1,"worst_half":ww<=w/2,"mean_half":mm<=m/2,"joint":cc>=c+1 and ww<=w/2 and mm<=m/2}
        for a,v in checks.items():hist[a]+=int(v)
        rows.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),minimum_N=str(n),actual_coverage=cc,actual_mean=str(mm),actual_worst=str(ww),coverage_slack=cc-c,worst_slack=str(w-ww),mean_slack=str(m-mm),same_exact_minimum=checks,exact_at_full_tightening=True))
    assert len(rows)==280
    return dict(rows=rows,retains_minimum=dict(hist),full_tightening_exact=280,scope="ordinary synthetic tightening only; failed same-N tests require a new minimum search, not global infeasibility; no actual sensing or deployment")

def tightened_joint_minima():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    eps=read("scm-gate002-r261-next-scope-lineage-bands.json","bda58a80ba845929a839cf4e19228208bc17f71a")["epsilon_constrained_denominator"]["rows"]
    fr=read("scm-gate002-r259-next-scope-chain-bands.json","4debda19dbe2e4bf436cd0ac4dd78a434ad0940b")["capped_exact_grid_coverage"]["frontiers"]["global"]["frontier"]
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        for r in read(f"scm-gate002-r256-next-scope-anchor-bands{tag}.json",blob)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"])
            groups[p,b,H*c]+=1
    assert sum(groups.values())==8820
    def ceil(x):return -(-x.numerator//x.denominator)
    def actual(n):
        aligned=0;total=F(0);worst=F(0)
        for (p,b,h),count in groups.items():
            d=p.denominator;rem=n*p.numerator%d
            gap=min(h*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        return aligned,total/8820,worst
    prior=read("scm-gate002-r264-next-anchor-lineage-bands.json","7b17a957ab4d1c21842d884c22e6053f4907e562")["exact_minimum_threshold_slack"]["rows"]
    cap=2160
    scan={n:actual(n) for n in range(1,cap+1)}
    full=int(fr[-1][0]);rows=[];hist=Counter()
    for z in prior:
        c=z["coverage_floor"]+1;w=F(z["worst_ceiling"])/2;m=F(z["mean_ceiling"])/2
        old=int(z["minimum_N"])
        row=dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),prior_N=str(old),minimum_N=None,lower_bound=None,upper_bound=None)
        if c>8820:
            status="impossible_coverage"
        elif z["same_exact_minimum"]["joint"]:
            status="retained";row.update(minimum_N=str(old),lower_bound=str(old),upper_bound=str(old),actual_coverage=z["actual_coverage"],actual_mean=z["actual_mean"],actual_worst=z["actual_worst"])
        elif w==0 or m==0:
            status="exact_zero_gap_LCM";row.update(minimum_N=str(full),lower_bound=str(full),upper_bound=str(full),actual_coverage=8820,actual_mean="0",actual_worst="0")
        else:
            valid=[n for n,(cc,mm,ww) in scan.items() if n>=old and cc>=c and mm<=m and ww<=w]
            if valid:
                n=min(valid);cc,mm,ww=scan[n];status="exact_bounded_scan"
                row.update(minimum_N=str(n),lower_bound=str(n),upper_bound=str(n),actual_coverage=cc,actual_mean=str(mm),actual_worst=str(ww))
            else:
                lower=max(old,cap+1,min(int(n) for n,v in fr if v>=c))
                status="held_exact_minimum";row.update(lower_bound=str(lower),upper_bound=str(full),actual_coverage=8820,actual_mean="0",actual_worst="0")
        row["status"]=status;hist[status]+=1;rows.append(row)
    assert len(rows)==280
    return dict(rows=rows,status_counts=dict(hist),scan_cap=cap,scan_rows=len(scan),zero_gap_global_witness=str(full),scope="ordinary synthetic joint threshold tightening; held denotes proved lower bound and sufficient global witness, not impossible; no actual sensing or deployment")

def exact_coverage_lower_witnesses():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    eps=read("scm-gate002-r261-next-scope-lineage-bands.json","bda58a80ba845929a839cf4e19228208bc17f71a")["epsilon_constrained_denominator"]["rows"]
    fr=read("scm-gate002-r259-next-scope-chain-bands.json","4debda19dbe2e4bf436cd0ac4dd78a434ad0940b")["capped_exact_grid_coverage"]["frontiers"]["global"]["frontier"]
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        for r in read(f"scm-gate002-r256-next-scope-anchor-bands{tag}.json",blob)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"])
            groups[p,b,H*c]+=1
    assert sum(groups.values())==8820
    def ceil(x):return -(-x.numerator//x.denominator)
    def actual(n):
        aligned=0;total=F(0);worst=F(0)
        for (p,b,h),count in groups.items():
            d=p.denominator;rem=n*p.numerator%d
            gap=min(h*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        return aligned,total/8820,worst
    prior=read("scm-gate002-r265-next-lineage-scope-bands.json","22d549bf1fd6971c07468507e5acfc6780d8cf2e")["tightened_joint_minima"]["rows"]
    rows=[]
    for z in prior:
        if z["status"]!="held_exact_minimum":continue
        c=z["coverage_floor"];w=F(z["worst_ceiling"]);m=F(z["mean_ceiling"]);lo=int(z["lower_bound"])
        cov=min(int(n) for n,v in fr if v>=c)
        assert lo>=cov
        cc,mm,ww=actual(lo);passed=cc>=c and mm<=m and ww<=w
        rows.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),coverage_only_minimum=str(cov),prior_lower=str(lo),actual_coverage=cc,actual_mean=str(mm),actual_worst=str(ww),coverage_pass=cc>=c,mean_pass=mm<=m,worst_pass=ww<=w,minimum_N=str(lo) if passed else None,lower_bound=str(lo if passed else lo+1),upper_bound=str(lo) if passed else z["upper_bound"]))
    assert len(rows)==24
    return dict(rows=rows,new_exact=sum(r["minimum_N"] is not None for r in rows),coverage_pass=sum(r["coverage_pass"] for r in rows),mean_pass=sum(r["mean_pass"] for r in rows),worst_pass=sum(r["worst_pass"] for r in rows),prior_exact=221,prior_impossible=35,scope="ordinary synthetic exact coverage lower endpoint, gap feasibility separately checked; failure is not global impossibility; no actual sensing")

def exact_coverage_threshold_regions():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    base=Path(__file__).resolve().parent.parent/"results"
    def read(name,sha):
        raw=(base/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    eps=read("scm-gate002-r261-next-scope-lineage-bands.json","bda58a80ba845929a839cf4e19228208bc17f71a")["epsilon_constrained_denominator"]["rows"]
    fr=read("scm-gate002-r259-next-scope-chain-bands.json","4debda19dbe2e4bf436cd0ac4dd78a434ad0940b")["capped_exact_grid_coverage"]["frontiers"]["global"]["frontier"]
    pins={"wide":"15f5d8c41082799cd2f8827fb156cb713d9d91d1","middle":"6c3f4c664487a1fc87bef71315f5c636613d63e5","narrow":"ef25509f4df840d1b66fef3d74f150a426fad10d"}
    groups=Counter()
    for tag,blob in pins.items():
        for r in read(f"scm-gate002-r256-next-scope-anchor-bands{tag}.json",blob)["fixed_mixture_penalty_uncertainty"]["rows"]:
            a,b=map(F,r["loss_A"]);c,d=map(F,r["loss_B"]);L,H=map(F,r["penalty_uncertainty"]);p=F(r["excess_fixed_p"])
            groups[p,b,H*c]+=1
    assert sum(groups.values())==8820
    def ceil(x):return -(-x.numerator//x.denominator)
    def actual(n):
        aligned=0;total=F(0);worst=F(0)
        for (p,b,h),count in groups.items():
            d=p.denominator;rem=n*p.numerator%d
            gap=min(h*F(rem,d*n),b*F(d-rem,d*n)) if rem else F(0)
            aligned+=count if rem==0 else 0;total+=count*gap;worst=max(worst,gap)
        return aligned,total/8820,worst
    rows=[];previous=-1
    for ns,vc in fr:
        n=int(ns);cc,mm,ww=actual(n)
        assert cc==vc and cc>previous
        rows.append(dict(coverage_floor_min=previous+1,coverage_floor_max=cc,minimum_N=str(n),minimum_mean_ceiling=str(mm),minimum_worst_ceiling=str(ww),coverage_count=cc,strict_mean_tightening_fails=mm>0,strict_worst_tightening_fails=ww>0))
        previous=cc
    assert previous==8820
    prior=read("scm-gate002-r265-next-lineage-scope-bands.json","22d549bf1fd6971c07468507e5acfc6780d8cf2e")["tightened_joint_minima"]["rows"]
    resolved=read("scm-gate002-r266-next-scope-chain-bands.json","78d21b15bf6f5e08da0d64b0e9bb474c2fe40b91")["exact_coverage_lower_witnesses"]["rows"]
    updates={(r["coverage_floor"],r["worst_ceiling"],r["mean_ceiling"]):r for r in resolved}
    comparisons=[]
    for z in prior:
        if z["status"]=="impossible_coverage":continue
        c=z["coverage_floor"];w=F(z["worst_ceiling"]);m=F(z["mean_ceiling"])
        a=next(r for r in rows if r["coverage_floor_min"]<=c<=r["coverage_floor_max"])
        n=int(a["minimum_N"]);mn=int(z["minimum_N"] if z["minimum_N"] is not None else updates[c,str(w),str(m)]["minimum_N"])
        match=F(a["minimum_mean_ceiling"])<=m and F(a["minimum_worst_ceiling"])<=w
        assert mn>=n and match==(mn==n)
        comparisons.append(dict(coverage_floor=c,worst_ceiling=str(w),mean_ceiling=str(m),coverage_only_N=str(n),joint_N=str(mn),coverage_endpoint_sufficient=match,extra_N=str(mn-n)))
    return dict(regions=rows,comparisons=comparisons,coverage_endpoint_sufficient=sum(r["coverage_endpoint_sufficient"] for r in comparisons),prior_impossible=35,scope="ordinary synthetic exact coverage-driven lower endpoint region; both gap ceilings must meet realized thresholds; otherwise minimum strictly larger, not globally impossible")

def exact_extra_denominator_cost_sensitivity():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r267-next-chain-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="7b5225be96ae74e6503b7a351cd83cfeb7efa6e6"
    prior=json.loads(raw)["exact_coverage_threshold_regions"]["comparisons"]
    rows=[];hist=Counter();extras=Counter()
    for z in prior:
        c=int(z["coverage_only_N"]);j=int(z["joint_N"]);d=j-c;r=F(j,c)
        assert d==int(z["extra_N"]) and (d==0)==z["coverage_endpoint_sufficient"]
        rows.append(dict(coverage_floor=z["coverage_floor"],worst_ceiling=z["worst_ceiling"],mean_ceiling=z["mean_ceiling"],coverage_only_N=str(c),joint_N=str(j),extra_N=str(d),joint_over_coverage=str(r),relative_extra_N=str(r-1)))
        hist[r]+=1;extras[d]+=1
    caps=[F(1),F(3,2),F(2),F(4),F(8),F(16),F(32),F(64),F(128),F(256),F(1024)]
    return dict(rows=rows,ratio_histogram=[[str(k),v] for k,v in sorted(hist.items())],extra_histogram=[[str(k),v] for k,v in sorted(extras.items())],ratio_caps=[dict(cap=str(k),feasible_count=sum(v for r,v in hist.items() if r<=k),held_by_cap=sum(v for r,v in hist.items() if r>k)) for k in caps],positive_count=sum(v for k,v in extras.items() if k>0),max_ratio=str(max(hist)),max_extra_N=str(max(extras)),prior_impossible=35,scope="ordinary synthetic exact denominator size as abstract resource count, not measured money, energy, runtime, or physical performance")

def exact_inverse_ratio_cap_minima():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r268-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="335980c906f3f8efcaf6f00efab172195ad641bf"
    prior=json.loads(raw)["exact_extra_denominator_cost_sensitivity"]
    values=sorted(F(z["joint_over_coverage"]) for z in prior["rows"])
    hist=Counter(values);regions=[];prev=0
    for k,v in sorted(hist.items()):
        regions.append(dict(target_min=prev+1,target_max=prev+v,minimum_ratio_cap=str(k),admitted_at_cap=prev+v,admitted_strictly_below=prev))
        prev+=v
    out=[]
    for target in range(1,281):
        if target>len(values):
            out.append(dict(target=target,minimum_ratio_cap=None,admitted_at_cap=None,admitted_strictly_below=None,status="impossible_count"))
            continue
        k=values[target-1];a=sum(v for r,v in hist.items() if r<=k);b=sum(v for r,v in hist.items() if r<k)
        assert b<target<=a
        out.append(dict(target=target,minimum_ratio_cap=str(k),admitted_at_cap=a,admitted_strictly_below=b,status="exact"))
    return dict(rows=out,regions=regions,exact_count=len(values),impossible_count=280-len(values),scope="ordinary synthetic inverse stipulated ratio cap across exact feasible queries; target >245 impossible in this fixed universe, not measured costs or deployment")

def exact_joint_absolute_relative_cap_frontier():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r268-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="335980c906f3f8efcaf6f00efab172195ad641bf"
    prior=json.loads(raw)["exact_extra_denominator_cost_sensitivity"]["rows"]
    pairs=[(int(z["joint_N"]),F(z["joint_over_coverage"])) for z in prior]
    ns=sorted({n for n,r in pairs});rs=sorted({r for n,r in pairs})
    counts=[[sum(n<=a and r<=b for n,r in pairs) for b in rs] for a in ns]
    groups=[]
    for target in range(1,246):
        opts=[]
        for i,a in enumerate(ns):
            for j,b in enumerate(rs):
                count=counts[i][j]
                if count>=target and (i==0 or counts[i-1][j]<target) and (j==0 or counts[i][j-1]<target):
                    opts.append([str(a),str(b),count])
        assert opts
        if groups and groups[-1]["frontier"]==opts:
            groups[-1]["target_max"]=target
        else:groups.append(dict(target_min=target,target_max=target,frontier=opts))
    return dict(absolute_caps=list(map(str,ns)),ratio_caps=list(map(str,rs)),joint_counts=counts,regions=groups,grid_cells=len(ns)*len(rs),frontier_points=sum(len(z["frontier"]) for z in groups),exact_targets=245,impossible_targets=35,scope="ordinary synthetic joint cap on exact denominator N and ratio, Pareto minimal for stipulated target counts; no actual cost or sensing")

def exact_supported_cap_tradeoffs():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r270-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="33189435a52b9da3889a49823df94a3fb36e9abd"
    prior=json.loads(raw)["exact_joint_absolute_relative_cap_frontier"]["regions"]
    rows=[];supported=0;ties=0
    for z in prior:
        points=[(F(n),F(r),c) for n,r,c in z["frontier"]]
        for i,(n,r,c) in enumerate(points):
            lower=max(((n-a)/(b-r) for a,b,_ in points if b>r),default=F(0))
            upper=min(((a-n)/(r-b) for a,b,_ in points if b<r),default=None)
            ok=upper is None or lower<=upper
            tie=ok and upper is not None and lower==upper
            supported+=ok;ties+=tie
            witness=lower if ok and lower>0 else (upper/2 if ok and upper is not None else F(1)) if ok else None
            if ok:
                assert witness>0
                assert all(n+witness*r<=a+witness*b for a,b,_ in points)
            rows.append(dict(target_min=z["target_min"],target_max=z["target_max"],absolute_cap=str(n),ratio_cap=str(r),admitted=c,lambda_lower=str(lower),lambda_upper=None if upper is None else str(upper),supported=ok,single_weight_tie=tie,witness=None if witness is None else str(witness)))
    return dict(rows=rows,regions=len(prior),supported=supported,unsupported=len(rows)-supported,single_weight_ties=ties,scope="ordinary synthetic positive-weight scalarization N + lambda*ratio of nondominated stipulated cap points; unsupported not dominated, not actual measured cost")

def exact_unsupported_convex_certificates():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r271-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="29d503757d7803b68ddc58ca4c399e6e157f7c55"
    prior=json.loads(raw)["exact_supported_cap_tradeoffs"]["rows"]
    rows=[]
    for z in prior:
        if z["supported"]:continue
        n=F(z["absolute_cap"]);r=F(z["ratio_cap"])
        peers=[p for p in prior if p["supported"] and p["target_min"]==z["target_min"] and p["target_max"]==z["target_max"]]
        left=max((p for p in peers if F(p["absolute_cap"])<n),key=lambda p:F(p["absolute_cap"]))
        right=min((p for p in peers if F(p["absolute_cap"])>n),key=lambda p:F(p["absolute_cap"]))
        a,b=F(left["absolute_cap"]),F(left["ratio_cap"]);c,d=F(right["absolute_cap"]),F(right["ratio_cap"])
        t=(n-a)/(c-a);mix_r=(1-t)*b+t*d
        u=(b-r)/(b-d);mix_n=(1-u)*a+u*c
        assert 0<t<1 and 0<u<1 and mix_r<r and mix_n<n
        rows.append(dict(target_min=z["target_min"],target_max=z["target_max"],point=[str(n),str(r)],left=[str(a),str(b)],right=[str(c),str(d)],right_weight_at_equal_N=str(t),mixed_ratio=str(mix_r),ratio_improvement=str(r-mix_r),right_weight_at_equal_ratio=str(u),mixed_N=str(mix_n),N_improvement=str(n-mix_n),strict_both_weight_interval=[str(u),str(t)],deterministic_cap_certified=False))
    assert len(rows)==15
    return dict(rows=rows,exact_certificates=len(rows),scope="ordinary synthetic convex interpolation of cap coordinates, not a feasible deterministic cap or actual randomized deployment; interior weights strictly improve both expected coordinates")

def exact_strict_mixture_denominators():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r272-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="eec523c2e0c9d9da5ad6765e6923da1f2dc7a632"
    prior=json.loads(raw)["exact_unsupported_convex_certificates"]["rows"]
    rows=[]
    for z in prior:
        l,h=map(F,z["strict_both_weight_interval"])
        # Mediant always strictly inside; bound search with floor arithmetic, never enumerate numerator grid.
        cap=l.denominator+h.denominator
        for n in range(1,cap+1):
            k=(l*n).numerator//(l*n).denominator+1
            if F(k,n)<h:break
        t=F(k,n);assert l<t<h and t.denominator==n
        a,b=map(F,z["left"]);c,d=map(F,z["right"]);N,R=map(F,z["point"])
        mn=(1-t)*a+t*c;mr=(1-t)*b+t*d
        assert mn<N and mr<R
        rows.append(dict(target_min=z["target_min"],target_max=z["target_max"],point=z["point"],open_interval=[str(l),str(h)],minimum_denominator=n,numerator=k,weight=str(t),earlier_denominators_excluded=n-1,mediant_upper=cap,mixed_N=str(mn),mixed_ratio=str(mr),N_improvement=str(N-mn),ratio_improvement=str(R-mr),deterministic_cap_certified=False))
    assert len(rows)==15
    return dict(rows=rows,exact_certificates=len(rows),max_minimum_denominator=max(z["minimum_denominator"] for z in rows),scope="ordinary synthetic rational strict interval membership and minimum denominator certification; convex expectation only, no actual deployment or deterministic capability")

def exact_common_strict_mixture_grid():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r273-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="1b8fd7dd20b9c92e9cec521ba1ba121ac564a2d5"
    prior=json.loads(raw)["exact_strict_mixture_denominators"]["rows"]
    intervals=[tuple(map(F,z["open_interval"])) for z in prior]
    upper=math.lcm(*(z["minimum_denominator"] for z in prior))
    scan=[]
    for n in range(1,upper+1):
        feasible=[]
        for l,h in intervals:
            k=(l*n).numerator//(l*n).denominator+1
            feasible.append(k if F(k,n)<h else None)
        scan.append(dict(N=n,coverage=sum(k is not None for k in feasible),numerators=feasible))
        if all(k is not None for k in feasible):break
    assert len(scan[-1]["numerators"])==15 and scan[-1]["coverage"]==15
    n=scan[-1]["N"];rows=[]
    for z,k,(l,h) in zip(prior,scan[-1]["numerators"],intervals):
        assert l<F(k,n)<h
        rows.append(dict(target_min=z["target_min"],target_max=z["target_max"],open_interval=z["open_interval"],individual_minimum=z["minimum_denominator"],common_N=n,numerator=k,reduced_weight=str(F(k,n))))
    return dict(rows=rows,scan=scan,minimum_common_N=n,LCM_upper=upper,excluded_smaller=n-1,scope="ordinary synthetic common denominator with distinct per-interval numerators; not a single shared weight, deterministic cap, or actual deployment")

def exact_eventual_common_mixture_grid():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r274-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="9b837298dbe74dd4f410c4279c3e90afe3c16caf"
    prior=json.loads(raw)["exact_common_strict_mixture_grid"]["rows"]
    intervals=[tuple(map(F,z["open_interval"])) for z in prior]
    bounds=[(1/(h-l)).numerator//(1/(h-l)).denominator+1 for l,h in intervals]
    cap=max(bounds);scan=[];misses=[[] for _ in intervals]
    for n in range(1,cap+1):
        bad=[]
        for i,(l,h) in enumerate(intervals):
            k=(l*n).numerator//(l*n).denominator+1
            if F(k,n)>=h:bad.append(i);misses[i].append(n)
        scan.append(dict(N=n,coverage=len(intervals)-len(bad),missing_indices=bad))
    assert scan[-1]["coverage"]==len(intervals)
    thresholds=[max(v,default=0)+1 for v in misses]
    rows=[dict(index=i,target_min=z["target_min"],target_max=z["target_max"],open_interval=z["open_interval"],width=str(intervals[i][1]-intervals[i][0]),analytic_tail_bound=bounds[i],last_failure=max(misses[i],default=0),eventual_threshold=thresholds[i],all_failures=misses[i]) for i,z in enumerate(prior)]
    return dict(rows=rows,scan=scan,analytic_tail_bound=cap,exact_eventual_common_threshold=max(thresholds),last_failed_N=max(thresholds)-1,scope="ordinary synthetic open rational intervals, finite exceptions below sufficient width bound; above bound strict interior integer exists; not actual deterministic cap or deployment")

def exact_common_weight_overlap():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r275-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="e8961330c012905ad9d2c50787badc98c99dbe2e"
    prior=json.loads(raw)["exact_eventual_common_mixture_grid"]["rows"]
    intervals=[tuple(map(F,z["open_interval"])) for z in prior]
    endpoints=sorted({F(0),F(1),*(v for p in intervals for v in p)})
    def active(t):return [i for i,(l,h) in enumerate(intervals) if l<t<h]
    points=[dict(weight=str(t),indices=active(t),count=len(active(t))) for t in endpoints]
    cells=[]
    for l,h in zip(endpoints,endpoints[1:]):
        t=(l+h)/2;ii=active(t)
        cells.append(dict(open_interval=[str(l),str(h)],witness=str(t),indices=ii,count=len(ii)))
    best=max(z["count"] for z in points+cells)
    intersection=[max(l for l,h in intervals),min(h for l,h in intervals)]
    return dict(points=points,cells=cells,maximum_simultaneous=best,all15_feasible=intersection[0]<intersection[1],intersection_bounds=list(map(str,intersection)),max_cells=[z for z in cells if z["count"]==best],max_points=[z for z in points if z["count"]==best],scope="ordinary synthetic one shared rational mixture weight across distinct stipulated intervals; exact open boundary handling; not deterministic cap or actual deployment")

def exact_minimum_shared_weight_cover():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=read("scm-gate002-r276-next-anchor-lineage-bands.json","112582e10a09e8a1b95705d5f03057adb3bf2ed2")["exact_common_weight_overlap"]
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    candidates=[(F(z["witness"]),set(z["indices"])) for z in prior["cells"] if z["count"]]
    best=[];checks=[]
    for k in range(1,len(ints)+1):
        total=0;maximum=0;covers=[]
        for combo in itertools.combinations(range(len(candidates)),k):
            cover=set().union(*(candidates[i][1] for i in combo))
            total+=1;maximum=max(maximum,len(cover))
            if len(cover)==len(ints):covers.append(combo)
        checks.append(dict(k=k,combos=total,max_coverage=maximum,full_covers=len(covers)))
        if covers:best=covers;break
    # Greedy maximum pairwise-disjoint open intervals by earliest right endpoint.
    disjoint=[];right=F(-1)
    for i,(l,h) in sorted(enumerate(ints),key=lambda z:z[1][1]):
        if l>=right:disjoint.append(i);right=h
    assert len(disjoint)==k
    return dict(minimum_distinct_weights=k,disjoint_interval_indices=disjoint,checks=checks,optimal_covers=[dict(weights=[str(candidates[i][0]) for i in combo],coverage=[sorted(candidates[i][1]) for i in combo]) for combo in best],scope="ordinary synthetic finite interval stabbing; open cells cover all potential endpoint memberships; disjoint open intervals prove lower bound, not actual deterministic cap or deployment")

def exact_three_weight_common_grid():
    import hashlib,itertools,math
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    cover=read("scm-gate002-r277-next-lineage-scope-bands.json","d14f1c1440ca2935eea1311f1f661e225da644d4")["exact_minimum_shared_weight_cover"]
    prior=read("scm-gate002-r276-next-anchor-lineage-bands.json","112582e10a09e8a1b95705d5f03057adb3bf2ed2")["exact_common_weight_overlap"]
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    assert cover["minimum_distinct_weights"]==3
    # A full cover of open cells supplied by prior exact search bounds common grid via each cell's width.
    triples=[]
    for z in cover["optimal_covers"]:
        cells=[next(tuple(map(F,p["open_interval"])) for p in prior["cells"] if F(p["witness"])==F(v)) for v in z["weights"]]
        triples.append(cells)
    cap=min(max((1/(h-l)).numerator//(1/(h-l)).denominator+1 for l,h in cells) for cells in triples)
    scan=[]
    for n in range(1,cap+1):
        options=[]
        for cells in triples:
            ks=[(l*n).numerator//(l*n).denominator+1 for l,h in cells]
            if all(l<F(k,n)<h for k,(l,h) in zip(ks,cells)):options.append(ks)
        scan.append(dict(N=n,full_cell_triples=len(options)))
        if options:break
    assert options
    # Independent direct grid enumeration through the first witness, including endpoints.
    direct=[]
    for j in range(1,n+1):
        candidates=[(k,{i for i,(l,h) in enumerate(ints) if l<F(k,j)<h}) for k in range(1,j)]
        options_j=[([a[0],b[0],c[0]],len(a[1]|b[1]|c[1])) for a,b,c in itertools.combinations(candidates,3)]
        feasible=[ks for ks,v in options_j if v==15]
        direct.append(dict(N=j,triples_checked=len(options_j),max_coverage=max((v for ks,v in options_j),default=0),full_covers=feasible))
    assert all(not z["full_covers"] for z in direct[:-1]) and direct[-1]["full_covers"]
    return dict(minimum_common_N=n,weights=[str(F(k,n)) for k in direct[-1]["full_covers"][0]],scan=scan,direct=direct,analytic_width_upper=cap,scope="ordinary synthetic three distinct finite-grid weights covering fifteen open intervals; no deterministic capability or actual deployment")

def exact_eventual_three_weight_grid():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prev=read("scm-gate002-r278-next-scope-anchor-bands.json","4f9dd9711cdfa9e947089a98b0b67895d1ce6aaf")["exact_three_weight_common_grid"]
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    cap=prev["analytic_width_upper"];rows=[]
    for n in range(1,cap+1):
        candidates=[(k,sum(1<<i for i,(l,h) in enumerate(ints) if l<F(k,n)<h)) for k in range(1,n)]
        count=0;full=[];maxcov=0
        for (a,x),(b,y),(c,z) in itertools.combinations(candidates,3):
            count+=1;cover=(x|y|z).bit_count();maxcov=max(maxcov,cover)
            if cover==15:full.append([a,b,c])
        rows.append(dict(N=n,triples_checked=count,max_coverage=maxcov,full_covers=full))
    assert rows[-1]["full_covers"]
    failures=[z["N"] for z in rows if not z["full_covers"]]
    last=max(failures,default=0)
    return dict(rows=rows,width_tail_bound=cap,last_failure=last,exact_eventual_threshold=last+1,failures=failures,triples_checked=sum(z["triples_checked"] for z in rows),scope="ordinary synthetic three-weight finite grid; width guarantee from prior full-cell triple above bound, exhaustive finite exceptions; no actual deterministic cap or deployment")

def exact_grid_cardinality_coverage_frontier():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    prior=read("scm-gate002-r279-next-anchor-lineage-bands.json","6e964ffedc5d36a50cdfa75bfed7a4bb8ab40da8")["exact_eventual_three_weight_grid"]
    rows=[];checks=0
    for n in range(1,prior["width_tail_bound"]+1):
        cand=[(a,sum(1<<i for i,(l,h) in enumerate(ints) if l<F(a,n)<h)) for a in range(1,n)]
        for k in range(1,4):
            best=0;wit=[]
            for group in itertools.combinations(cand,k):
                checks+=1;mask=0
                for _,v in group:mask|=v
                c=mask.bit_count()
                if c>best:best=c;wit=[a for a,_ in group]
            rows.append(dict(N=n,K=k,max_coverage=best,numerators=wit))
    regions=[]
    for target in range(1,16):
        opts=[]
        for z in rows:
            if z["max_coverage"]<target:continue
            if any(p["max_coverage"]>=target and p["N"]<=z["N"] and p["K"]<=z["K"] and (p["N"],p["K"])!=(z["N"],z["K"]) for p in rows):continue
            opts.append(dict(N=z["N"],K=z["K"],coverage=z["max_coverage"],numerators=z["numerators"]))
        assert opts
        regions.append(dict(target=target,frontier=opts))
    return dict(rows=rows,targets=regions,triples_pairs_single_checks=checks,frontier_points=sum(len(z["frontier"]) for z in regions),scope="ordinary synthetic minimum grid denominator and distinct weights tradeoff for coverage targets; restricted to K<=3, N>40 dominated within this restriction by known witnesses; larger K not assessed")

def exact_unrestricted_grid_cover_dp():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    prior=read("scm-gate002-r280-next-lineage-scope-bands.json","f78c779b8270611c089cfb64fbaf7420da1429f7")["exact_grid_cardinality_coverage_frontier"]
    rows=[];checks=0
    for n in range(1,41):
        dp={0:()}
        for a in range(1,n):
            mask=sum(1<<i for i,(l,h) in enumerate(ints) if l<F(a,n)<h)
            if not mask:continue
            for old,ks in list(dp.items()):
                checks+=1;new=old|mask;v=ks+(a,)
                if new not in dp or (len(v),v)<(len(dp[new]),dp[new]):dp[new]=v
        best={}
        for mask,ks in dp.items():
            for target in range(1,mask.bit_count()+1):
                if target not in best or (len(ks),ks)<(len(best[target]),best[target]):best[target]=ks
        rows.append(dict(N=n,reachable_masks=len(dp),targets=[dict(target=t,K=len(best[t]),numerators=list(best[t])) for t in sorted(best)]))
    frontiers=[]
    for target in range(1,16):
        opts=[];min_k=16
        for z in rows:
            a=next((p for p in z["targets"] if p["target"]==target),None)
            if a and a["K"]<min_k:
                min_k=a["K"];opts.append(dict(N=z["N"],K=min_k,numerators=a["numerators"]))
        assert opts
        frontiers.append(dict(target=target,frontier=opts))
    prior_set={(x["target"],p["N"],p["K"]) for x in prior["targets"] for p in x["frontier"]}
    now={(x["target"],p["N"],p["K"]) for x in frontiers for p in x["frontier"]}
    assert prior_set<=now
    return dict(rows=rows,targets=frontiers,dp_transitions=checks,frontier_points=len(now),new_points=[list(x) for x in sorted(now-prior_set)],scope="ordinary synthetic exact unrestricted cardinality mask DP; N>40 dominated because all targets with feasible K<=3 already attained by40, and max attainable for lower K bounded by continuous overlap")

def exact_shared_weight_perturbation_slack():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    prior=read("scm-gate002-r281-next-scope-chain-bands.json","4f64ebd3384d1916225e95443f32be4a84684063")["exact_unrestricted_grid_cover_dp"]
    def certificate(n,ks):
        weights=[F(k,n) for k in ks]
        margins=[max((min(t-l,h-t) for t in weights),default=F(0)) for l,h in ints]
        covered=[i for i,r in enumerate(margins) if r>0]
        rad=min(margins[i] for i in covered)
        critical=[i for i in covered if margins[i]==rad]
        # At the boundary, each weight can independently move to nearest exterior of one critical interval.
        l,h=ints[critical[0]];bad=[t if not l<t<h else (l if t-l<=h-t else h) for t in weights]
        assert all(abs(a-b)<=rad for a,b in zip(weights,bad)) and all(not l<t<h for t in bad)
        return dict(N=n,K=len(ks),numerators=ks,covered=covered,slack_by_interval=list(map(str,margins)),strict_radius_supremum=str(rad),critical_indices=critical,boundary_counterexample=list(map(str,bad)),scope="all listed initially covered intervals stay covered for independent perturbations strictly below radius; boundary counterexample loses at least one listed interval")
    rows=[]
    for z in prior["rows"]:
        full=next((p for p in z["targets"] if p["target"]==15),None)
        if full:rows.append(certificate(z["N"],full["numerators"]))
    frontier=[]
    for z in prior["targets"]:
        for p in z["frontier"]:
            frontier.append(dict(target=z["target"],**certificate(p["N"],p["numerators"])))
    return dict(full_grid_witnesses=rows,frontier_witnesses=frontier,full_count=len(rows),frontier_count=len(frontier),scope="ordinary synthetic exact per-witness robust radius, not optimized across alternative witnesses, no physical tolerance or actual deployment")

def exact_maximin_weight_radius():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    prev=read("scm-gate002-r282-next-chain-lineage-bands.json","ab3535bfc8912721722b79ee6477e7ca73d10cbb")["exact_shared_weight_perturbation_slack"]
    def optimize(z,target):
        n=z["N"];K=z["K"]
        margins=[(a,[min(F(a,n)-l,h-F(a,n)) for l,h in ints]) for a in range(1,n)]
        levels=sorted({v for a,vs in margins for v in vs if v>0})
        checks=0
        def query(r):
            nonlocal checks
            dp={0:()}
            for a,vs in margins:
                mask=sum(1<<i for i,v in enumerate(vs) if v>=r)
                if not mask:continue
                for old,ks in list(dp.items()):
                    checks+=1
                    if len(ks)>=K:continue
                    new=old|mask;v=ks+(a,)
                    if new not in dp or (len(v),v)<(len(dp[new]),dp[new]):dp[new]=v
            mask,ks=max(dp.items(),key=lambda x:(x[0].bit_count(),-len(x[1]),tuple(-a for a in x[1])))
            return mask.bit_count(),ks,mask
        lo=0;hi=len(levels)-1;answer=None
        while lo<=hi:
            mid=(lo+hi)//2;c,ks,mask=query(levels[mid])
            if c>=target:answer=(mid,c,ks,mask);lo=mid+1
            else:hi=mid-1
        assert answer is not None
        idx,c,ks,mask=answer;r=levels[idx];prior=F(z["strict_radius_supremum"])
        assert r>=prior
        next_r=levels[idx+1] if idx+1<len(levels) else None
        next_cov=query(next_r)[0] if next_r is not None else 0
        assert next_cov<target
        return dict(N=n,K=K,target=target,prior_radius=str(prior),maximum_radius=str(r),improvement=str(r-prior),numerators=list(ks),covered_at_radius=[i for i in range(15) if mask>>i&1],next_candidate=None if next_r is None else str(next_r),next_candidate_coverage=next_cov,dp_transitions=checks)
    full=[optimize(z,15) for z in prev["full_grid_witnesses"]]
    frontier=[optimize(z,z["target"]) for z in prev["frontier_witnesses"]]
    return dict(full_grid=full,frontier=frontier,improved_full=sum(F(z["improvement"])>0 for z in full),improved_frontier=sum(F(z["improvement"])>0 for z in frontier),scope="ordinary synthetic exact finite-grid maximin guaranteed interval count for radius strictly below optimum, not physical safety or actual deployment; no claim about correlated perturbations")

def exact_robust_radius_resource_frontier():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    base=Path(__file__).resolve().parent.parent/"results"
    def read(path,sha):
        raw=(base/path).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    ints=[tuple(map(F,z["open_interval"])) for z in read("scm-gate002-r275-next-scope-anchor-bands.json","e8961330c012905ad9d2c50787badc98c99dbe2e")["exact_eventual_common_mixture_grid"]["rows"]]
    prev=read("scm-gate002-r283-next-lineage-scope-bands.json","84e6d7c55b607e4417c2787a6037b06c3926eca9")["exact_maximin_weight_radius"]
    rows=[];checks=0;levels_total=0;vals={}
    for n in range(1,41):
        margins=[(a,[min(F(a,n)-l,h-F(a,n)) for l,h in ints]) for a in range(1,n)]
        levels=sorted({v for a,vs in margins for v in vs if v>0});levels_total+=len(levels)
        best={}
        for r in levels:
            masks={}
            for a,vs in margins:
                mask=sum(1<<i for i,v in enumerate(vs) if v>=r)
                if mask:masks.setdefault(mask,a)
            dp={0:()}
            for mask,a in masks.items():
                for old,ks in list(dp.items()):
                    checks+=1
                    if len(ks)>=4:continue
                    new=old|mask;v=tuple(sorted(ks+(a,)))
                    if new not in dp or (len(v),v)<(len(dp[new]),dp[new]):dp[new]=v
            for mask,ks in dp.items():
                for k in range(max(1,len(ks)),5):
                    for target in range(1,mask.bit_count()+1):
                        best[k,target]=(r,ks)
        for k in range(1,5):
            v=[str(best[k,t][0]) if (k,t) in best else None for t in range(1,16)]
            rows.append(dict(N=n,K=k,radii=v))
            for t in range(1,16):
                if (k,t) in best:vals[n,k,t]=best[k,t]
    frontier=[]
    for t in range(1,16):
        cand=[(n,k,r,ks) for (n,k,j),(r,ks) in vals.items() if j==t]
        active=[]
        for n,k,r,ks in cand:
            if any(a<=n and b<=k and v>=r and (a,b,v)!=(n,k,r) for a,b,v,_ in cand):continue
            active.append(dict(N=n,K=k,radius=str(r),numerators=list(ks)))
        frontier.append(dict(target=t,points=active))
    for z in prev["full_grid"]+prev["frontier"]:
        assert vals[z["N"],z["K"],z["target"]][0]==F(z["maximum_radius"])
    return dict(rows=rows,frontiers=frontier,grid_profiles=len(rows),radius_levels=levels_total,dp_transitions=checks,frontier_points=sum(len(z["points"]) for z in frontier),prior_optima_verified=32,scope="ordinary synthetic exact robust count lower guarantee for strict radius; grid N<=40 and at most K<=4 only, no claim global outside bounded resource box or physical capability")

def exact_inverse_robust_radius_thresholds():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r284-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="e031f7c911484edf4b1cb9dee38ded25d6148db4"
    prior=json.loads(raw)["exact_robust_radius_resource_frontier"]
    rows=[];checks=0
    for t in range(1,16):
        prof=[(z["N"],z["K"],F(z["radii"][t-1])) for z in prior["rows"] if z["radii"][t-1] is not None]
        # Strict guarantee for closed perturbation cap d requires d < exact radius supremum.
        levels=[F(0)]+sorted({r for n,k,r in prof})
        pf=[(z["N"],z["K"],F(z["radius"])) for z in prior["frontiers"][t-1]["points"]]
        for i,d in enumerate(levels):
            valid=[(n,k) for n,k,r in prof if r>d]
            frontier=sorted((n,k) for n,k in valid if not any(a<=n and b<=k and (a,b)!=(n,k) for a,b in valid))
            cand=[(n,k) for n,k,r in pf if r>d]
            via=sorted((n,k) for n,k in cand if not any(a<=n and b<=k and (a,b)!=(n,k) for a,b in cand))
            assert frontier==via;checks+=1
            rows.append(dict(target=t,cap_lower=str(d),cap_upper=None if i+1==len(levels) else str(levels[i+1]),resource_frontier=[list(p) for p in frontier],feasible_profiles=len(valid),status="feasible_in_box" if frontier else "held_in_box"))
    return dict(rows=rows,exact_checks=checks,feasible=sum(z["status"]=="feasible_in_box" for z in rows),held=sum(z["status"]=="held_in_box" for z in rows),scope="ordinary synthetic inverse resource frontier for closed perturbation cap d in half-open [lower,upper), strict radius supremum must exceed d, bounded N<=40 K<=4, held not globally impossible")

def exact_inverse_threshold_scalarization():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r285-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="166f2d6bd69b5866054fdaf0a01a58e764ea5645"
    prior=json.loads(raw)["exact_inverse_robust_radius_thresholds"]["rows"]
    rows=[];supported=0;unsupported=0;ties=0
    for z in prior:
        pts=z["resource_frontier"];out=[]
        for n,k in pts:
            lo=max((F(n-a,b-k) for a,b in pts if b>k),default=F(0))
            hi=min((F(a-n,k-b) for a,b in pts if b<k),default=None)
            ok=hi is None or lo<=hi
            tie=ok and hi is not None and lo==hi
            w=lo if ok and lo>0 else (hi/2 if ok and hi is not None else F(1)) if ok else None
            if ok:assert w>0 and all(n+w*k<=a+w*b for a,b in pts)
            supported+=ok;unsupported+=not ok;ties+=tie
            out.append(dict(N=n,K=k,lambda_lower=str(lo),lambda_upper=None if hi is None else str(hi),supported=ok,single_weight_tie=tie,witness=None if w is None else str(w)))
        rows.append(dict(target=z["target"],cap_lower=z["cap_lower"],cap_upper=z["cap_upper"],status=z["status"],points=out))
    return dict(rows=rows,regions=len(rows),supported=supported,unsupported=unsupported,single_weight_ties=ties,held=sum(not z["points"] for z in rows),scope="ordinary synthetic formal objective N+lambda*K for lambda>0 on bounded inverse robustness resource frontiers; closed perturbation cap regions, no measured resource cost or deployment")

def exact_global_lambda_region_sensitivity():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from collections import Counter
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r286-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="8bdd1fde98ba1c6c82b0fb125350c5034c35a279"
    prior=json.loads(raw)["exact_inverse_threshold_scalarization"]["rows"]
    breaks=sorted({F(p[z]) for r in prior for p in r["points"] for z in ("lambda_lower","lambda_upper") if p[z] is not None and F(p[z])>0})
    bounds=[F(0)]+breaks;scenarios=[]
    for a,b in zip(bounds,bounds[1:]):scenarios.append(("open_cell",a,b,(a+b)/2))
    scenarios.append(("open_cell",bounds[-1],None,bounds[-1]+1))
    scenarios += [("point",a,a,a) for a in breaks]
    rows=[];checks=0
    for kind,a,b,l in scenarios:
        tie=0;min_n=max_n=min_k=max_k=0;hist=Counter();total=F(0)
        for z in prior:
            if not z["points"]:continue
            pts=[(p["N"],p["K"]) for p in z["points"]]
            val=min(n+l*k for n,k in pts)
            got=sorted((n,k) for n,k in pts if n+l*k==val)
            via=sorted((p["N"],p["K"]) for p in z["points"] if p["supported"] and F(p["lambda_lower"])<=l and (p["lambda_upper"] is None or l<=F(p["lambda_upper"])))
            assert got==via;checks+=1
            tie+=len(got)>1;min_n+=min(n for n,k in got);max_n+=max(n for n,k in got);min_k+=min(k for n,k in got);max_k+=max(k for n,k in got);total+=val
            hist[tuple(got)]+=1
        rows.append(dict(kind=kind,lower=str(a),upper=None if b is None else str(b),lambda_witness=str(l),tied_bands=tie,total_N_min=min_n,total_N_max=max_n,total_K_min=min_k,total_K_max=max_k,formal_total_at_witness=str(total),choice_histogram=[dict(choices=[list(p) for p in key],bands=v) for key,v in sorted(hist.items())]))
    return dict(rows=rows,breakpoints=list(map(str,breaks)),open_cells=len(breaks)+1,point_atoms=len(breaks),argmin_checks=checks,feasible_bands=572,held_bands=15,scope="ordinary synthetic common formal lambda; band count summaries are unweighted enumeration, not a probability or measured resource cost")

def exact_aggregate_formal_envelope():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r287-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="a5414c59fc57cb1e95f53f635a3ba45587b5539b"
    prior=json.loads(raw)["exact_global_lambda_region_sensitivity"]["rows"]
    cells=[z for z in prior if z["kind"]=="open_cell"];atoms={F(z["lambda_witness"]):z for z in prior if z["kind"]=="point"}
    segments=[];checks=[];area=F(0)
    for i,z in enumerate(cells):
        a=F(z["lower"]);b=F(z["upper"]) if z["upper"] is not None else None
        n=z["total_N_min"];k=z["total_K_min"];assert n==z["total_N_max"] and k==z["total_K_max"]
        assert F(z["formal_total_at_witness"])==n+k*F(z["lambda_witness"])
        if b is not None:
            integ=n*(b-a)+F(k,2)*(b*b-a*a);area+=integ
        else:integ=None
        segments.append(dict(lower=str(a),upper=None if b is None else str(b),intercept_N=n,slope_K=k,left_value=str(n+k*a),right_value=None if b is None else str(n+k*b),integral=None if integ is None else str(integ)))
        if i:
            p=segments[-2];l=F(p["right_value"]);r=n+k*a;atom=atoms[a]
            assert l==r==F(atom["formal_total_at_witness"])
            assert p["slope_K"]>=k and atom["total_K_max"]==p["slope_K"] and atom["total_K_min"]==k
            checks.append(dict(lambda_break=str(a),value=str(r),left_slope=p["slope_K"],right_slope=k,slope_drop=p["slope_K"]-k,tied_bands=atom["tied_bands"]))
    t=segments[-1];a=F(t["lower"]);b=F(40)
    tail=t["intercept_N"]*(b-a)+F(t["slope_K"],2)*(b*b-a*a)
    return dict(segments=segments,continuity=checks,finite_integral_to_last_break=str(area),last_break=str(a),tail_integral_last_break_to_40=str(tail),integral_0_to_40=str(area+tail),slope_drop=sum(z["slope_drop"] for z in checks),scope="ordinary synthetic unweighted sum of572 feasible formal N+lambda*K minima;15 held omitted not zero cost, zero is right-limit, integral is formal not measured cost or probability")

def exact_inverse_aggregate_formal_budget():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r288-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="daacb2741ef742b413b45f8a9a67f5e19b3a50b9"
    seg=json.loads(raw)["exact_aggregate_formal_envelope"]["segments"]
    first=F(seg[0]["left_value"])
    budgets={first-1,first,F(seg[-1]["intercept_N"])+40*seg[-1]["slope_K"]}
    for z in seg:
        budgets.add(F(z["left_value"]))
        if z["right_value"] is not None:budgets.add((F(z["left_value"])+F(z["right_value"]))/2)
    rows=[]
    for budget in sorted(budgets):
        if budget<=first:
            rows.append(dict(budget=str(budget),lambda_exact=None,status="below_infimum" if budget<first else "open_domain_infimum",segments=[],reconstructed=None))
            continue
        candidates=[]
        for i,z in enumerate(seg):
            l=(budget-z["intercept_N"])/z["slope_K"]
            if l>0 and l>=F(z["lower"]) and (z["upper"] is None or l<=F(z["upper"])):candidates.append((i,l))
        assert candidates and len({l for i,l in candidates})==1
        l=candidates[0][1]
        computed=min(z["intercept_N"]+z["slope_K"]*l for z in seg)
        assert computed==budget
        rows.append(dict(budget=str(budget),lambda_exact=str(l),status="unique_positive",segments=[i for i,_ in candidates],reconstructed=str(computed)))
    assert len(rows)==49 and sum(r["status"]=="unique_positive" for r in rows)==47
    return dict(rows=rows,positive=47,below_or_boundary=2,source_segments=len(seg),scope="formal aggregate equality across572 feasible inverse bands,15 held excluded; lambda>0, no actual cost or empirical sensing")

def exact_target_balanced_formal_weights():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=load_pin("scm-gate002-r286-next-lineage-scope-bands.json","8bdd1fde98ba1c6c82b0fb125350c5034c35a279")["exact_inverse_threshold_scalarization"]["rows"]
    queries=load_pin("scm-gate002-r289-next-lineage-scope-bands.json","2e98369c03a3300fdc8d6c54c4e6a17057d8a258")["exact_inverse_aggregate_formal_budget"]["rows"]
    group={t:[z for z in prior if z["target"]==t and z["status"]=="feasible_in_box"] for t in range(1,16)}
    counts=[len(group[t]) for t in group];assert sum(counts)==572 and len(prior)==587
    probes=[(F(0),F(5779))]+[(F(z["lambda_exact"]),F(z["budget"])) for z in queries if z["lambda_exact"] is not None]
    rows=[]
    for l,budget in probes:
        totals=[sum(min(p["N"]+l*p["K"] for p in z["points"]) for z in group[t]) for t in group]
        assert sum(totals)==budget
        means=[a/n for a,n in zip(totals,counts)]
        equal_band=budget/572
        equal_target=sum(means)/15
        rows.append(dict(lambda_exact=str(l),aggregate=str(budget),equal_band_mean=str(equal_band),equal_target_mean=str(equal_target),target_minus_band=str(equal_target-equal_band),target_means=[str(x) for x in means]))
    assert len(rows)==48
    return dict(rows=rows,feasible_counts=counts,held_count=15,equal_target_weight="1/15",equal_band_weight="1/572",negative_gap=sum(F(z["target_minus_band"])<0 for z in rows),positive_gap=sum(F(z["target_minus_band"])>0 for z in rows),zero_gap=sum(F(z["target_minus_band"])==0 for z in rows),scope="ordinary synthetic normalized formal scalar envelope sensitivity; held bands excluded, no measured costs/probability")

def exact_continuous_normalized_gap():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=load_pin("scm-gate002-r286-next-lineage-scope-bands.json","8bdd1fde98ba1c6c82b0fb125350c5034c35a279")["exact_inverse_threshold_scalarization"]["rows"]
    seg=load_pin("scm-gate002-r288-next-anchor-lineage-bands.json","daacb2741ef742b413b45f8a9a67f5e19b3a50b9")["exact_aggregate_formal_envelope"]["segments"]
    samples=load_pin("scm-gate002-r290-next-scope-anchor-bands.json","5e8ba0ba9201fdbb0a0964d2fd45c2729e71d86f")["exact_target_balanced_formal_weights"]["rows"]
    groups={t:[z for z in prior if z["target"]==t and z["status"]=="feasible_in_box"] for t in range(1,16)}
    assert sum(map(len,groups.values()))==572
    def gap(l):
        totals=[sum(min(p["N"]+l*p["K"] for p in z["points"]) for z in zs) for zs in groups.values()]
        return sum(x/len(zs) for x,zs in zip(totals,groups.values()))/15-sum(totals)/572
    rows=[];roots=set();checks=0
    for i,z in enumerate(seg):
        a=F(z["lower"]);b=F(z["upper"]) if z["upper"] is not None else None
        x=(a+b)/2 if b is not None else a+1
        coeff=[]
        for zs in groups.values():
            p=[min(z["points"],key=lambda p:p["N"]+x*p["K"]) for z in zs]
            coeff.append((len(zs),sum(z["N"] for z in p),sum(z["K"] for z in p)))
        c=sum(F(n,count) for count,n,k in coeff)/15-F(sum(n for count,n,k in coeff),572)
        d=sum(F(k,count) for count,n,k in coeff)/15-F(sum(k for count,n,k in coeff),572)
        assert c+d*x==gap(x) and c+d*a==gap(a)
        if b is not None:assert c+d*b==gap(b)
        if i:assert F(rows[-1]["right_gap"])==c+d*a
        zero=-c/d if d else None
        if zero is not None and zero>0 and zero>=a and (b is None or zero<=b):roots.add(zero)
        assert c or d
        rows.append(dict(lower=str(a),upper=None if b is None else str(b),intercept=str(c),slope=str(d),left_gap=str(c+d*a),right_gap=None if b is None else str(c+d*b),root_in_closed_cell=str(zero) if zero in roots and zero>=a and (b is None or zero<=b) else None))
    for z in samples:
        l=F(z["lambda_exact"]);expected=F(z["target_minus_band"]);assert gap(l)==expected
        candidates=[r for r in rows if l>=F(r["lower"]) and (r["upper"] is None or l<=F(r["upper"]))]
        assert all(F(r["intercept"])+l*F(r["slope"])==expected for r in candidates)
        checks+=1
    return dict(rows=rows,roots=[str(x) for x in sorted(roots)],sample_checks=checks,held_count=15,positive_domain=True,scope="ordinary synthetic difference of target-balanced and equally band-weighted formal mean; zero domain excluded, no actual cost or sensing")

def exact_normalized_gap_integrals():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r291-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="14d01dbc357f7efeeefd200d4227139aa2797dfc"
    prior=json.loads(raw)["exact_continuous_normalized_gap"]
    root=F(prior["roots"][0]);assert len(prior["roots"])==1
    rows=[]
    for limit in sorted({F(x) for x in (1,5,10,20,30,35,40,50,100)}|{root}):
        pos=F(0);neg=F(0);signed=F(0);values={};count=0
        for z in prior["rows"]:
            a=F(z["lower"]);b=min(limit,F(z["upper"])) if z["upper"] is not None else limit
            if b<a:continue
            c=F(z["intercept"]);d=F(z["slope"])
            for x in (a,b):values[x]=c+d*x
            edges=[a]+([root] if a<root<b else [])+[b]
            for x,y in zip(edges,edges[1:]):
                if x==y:continue
                area=(y-x)*(c+d*(x+y)/2)
                assert area==(y-x)*c+d*(y*y-x*x)/2
                signed+=area;pos+=max(F(0),area);neg+=max(F(0),-area);count+=1
        assert signed==pos-neg
        lo=min(values.values());hi=max(values.values())
        rows.append(dict(limit=str(limit),signed_integral=str(signed),positive_integral=str(pos),negative_magnitude=str(neg),absolute_integral=str(pos+neg),signed_mean=str(signed/limit),absolute_mean=str((pos+neg)/limit),min_gap=str(lo),max_gap=str(hi),min_lambda=[str(x) for x,g in sorted(values.items()) if g==lo],max_lambda=[str(x) for x,g in sorted(values.items()) if g==hi],pieces=count))
    return dict(rows=rows,crossover=str(root),source_segments=len(prior["rows"]),scope="ordinary synthetic integration in stipulated positive lambda domain using zero only as a right-limit endpoint; no measured costs, probability, sensing")

def exact_cumulative_integral_zero():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    tail=load_pin("scm-gate002-r291-next-anchor-lineage-bands.json","14d01dbc357f7efeeefd200d4227139aa2797dfc")["exact_continuous_normalized_gap"]["rows"][-1]
    prior=load_pin("scm-gate002-r292-next-lineage-scope-bands.json","5cd961b0b40066e0bed37e1319c6cebc29d42854")["exact_normalized_gap_integrals"]
    by={F(z["limit"]):F(z["signed_integral"]) for z in prior["rows"]}
    base=F(tail["lower"]);c=F(tail["intercept"]);d=F(tail["slope"]);a=by[base]
    assert base==35 and d<0 and c+d*base<0 and a>0
    def cumulative(x):return a+c*(x-base)+d*(x*x-base*base)/2
    checks=[]
    for x in (F(40),F(50),F(100)):
        assert cumulative(x)==by[x]
        checks.append(dict(lambda_exact=str(x),integral=str(by[x])))
    lo=F(50);hi=F(100);assert cumulative(lo)>0>cumulative(hi)
    rows=[]
    for step in range(1,65):
        mid=(lo+hi)/2
        val=cumulative(mid)
        assert val!=0
        if val>0:lo=mid
        else:hi=mid
        assert cumulative(lo)>0>cumulative(hi)
        if step in (8,16,24,32,48,64):
            rows.append(dict(step=step,lower=str(lo),upper=str(hi),width=str(hi-lo),lower_value=str(cumulative(lo)),upper_value=str(cumulative(hi))))
    return dict(rows=rows,prior_checks=checks,base=str(base),base_integral=str(a),linear=str(c),quadratic=str(d/2),constant=str(a-c*base-d*base*base/2),initial_lower="50",initial_upper="100",gap_root=prior["crossover"],unique_positive_cumulative_zero=True,scope="ordinary synthetic exact rational bracket for zero of formal cumulative normalized gap, not measured costs, probability or sensing")

def exact_cumulative_discriminant_certificate():
    import hashlib,math
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r293-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="ee8842b975ad70d4adc6358cba7d4341e41a8caf"
    p=json.loads(raw)["exact_cumulative_integral_zero"]
    base=F(p["base"]);A=F(p["quadratic"]);B=F(p["linear"])+2*A*base;C=F(p["base_integral"])
    assert A<0 and B<0 and C>0
    D=B*B-4*A*C;assert D>0
    n=math.isqrt(D.numerator);d=math.isqrt(D.denominator)
    rational=n*n==D.numerator and d*d==D.denominator
    assert not rational
    old=p["rows"][-1];oldlo=F(old["lower"]);oldhi=F(old["upper"])
    rows=[]
    def q(l):
        x=l-base
        return A*x*x+B*x+C
    for k in (8,16,24,32):
        scale=10**k
        j=math.isqrt(D.numerator*scale*scale//D.denominator)
        lo=F(j,scale);hi=F(j+1,scale)
        assert lo*lo<D<hi*hi
        # A negative, hence (-B-sqrt(D))/(2*A) is positive shifted root.
        poslo=base+(-B-lo)/(2*A);poshi=base+(-B-hi)/(2*A)
        neglo=base+(-B+hi)/(2*A);neghi=base+(-B+lo)/(2*A)
        assert base<poslo<poshi and q(poslo)>0>q(poshi) and neglo<neghi<base
        rows.append(dict(digits=k,sqrt_lower=str(lo),sqrt_upper=str(hi),positive_lower=str(poslo),positive_upper=str(poshi),positive_width=str(poshi-poslo),other_lower=str(neglo),other_upper=str(neghi),lower_value=str(q(poslo)),upper_value=str(q(poshi)),inside_r293=oldlo<=poslo and poshi<=oldhi))
    assert rows[-1]["inside_r293"] and F(rows[-1]["positive_width"])<oldhi-oldlo
    return dict(rows=rows,shift=str(base),A=str(A),B=str(B),C=str(C),discriminant=str(D),numerator_is_square=n*n==D.numerator,denominator_is_square=d*d==D.denominator,sqrt_rational=rational,unique_in_tail=True,scope="ordinary synthetic exact algebraic certificate for formal cumulative normalized gap; other algebraic root out of tail, no measured costs or sensing")

def exact_cumulative_coefficient_boxes():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r294-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="1615865ec30ee9669ee5eb963f4e28fe217644cb"
    p=json.loads(raw)["exact_cumulative_discriminant_certificate"]
    base=F(p["shift"]);coef=[F(p[k]) for k in ("A","B","C")]
    rows=[];envelopes=[]
    def val(c,x):return c[0]*x*x+c[1]*x+c[2]
    for e in map(F,("0","1/100","1/20","1/10","1/4","1/2")):
        cases=[]
        for signs in itertools.product((-1,1),repeat=3):
            c=[a+sign*e*abs(a) for a,sign in zip(coef,signs)]
            assert c[0]<0 and c[1]<0 and c[2]>0
            lo=F(0);hi=F(200);assert val(c,lo)>0>val(c,hi)
            for i in range(48):
                x=(lo+hi)/2;v=val(c,x)
                if v>0:lo=x
                elif v<0:hi=x
                else:lo=hi=x;break
            assert val(c,lo)>=0>=val(c,hi)
            cases.append((signs,c,lo,hi))
            rows.append(dict(epsilon=str(e),signs=list(signs),coefficients=list(map(str,c)),lambda_lower=str(base+lo),lambda_upper=str(base+hi),lower_value=str(val(c,lo)),upper_value=str(val(c,hi))))
        low=cases[0][2];high=cases[-1][3]
        assert all(val(c,low)>=0>=val(c,high) for _,c,_,_ in cases)
        assert low==min(lo for _,_,lo,_ in cases) and high==max(hi for _,_,_,hi in cases)
        envelopes.append(dict(epsilon=str(e),lambda_lower=str(base+low),lambda_upper=str(base+high),width=str(high-low),corner_checks=len(cases),corner_low_signs=[-1,-1,-1],corner_high_signs=[1,1,1],strict_monotone=True))
    return dict(rows=rows,envelopes=envelopes,corner_checks=len(rows),scope="ordinary synthetic independent relative boxes on exact shifted quadratic coefficients; monotone in coefficients for x>=0; not measured costs, probability, actual sensing or uncertainty")


def exact_coupled_coefficient_scaling():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    old=load_pin("scm-gate002-r295-next-lineage-scope-bands.json","a8cf3cd65585fcbb9f3242885a6fb352d6263814")["exact_cumulative_coefficient_boxes"]["envelopes"]
    base=F(p["shift"]);A=F(p["A"]);B=F(p["B"]);C=F(p["C"])
    baseline=(F(old[0]["lambda_lower"]),F(old[0]["lambda_upper"]))
    rows=[];comparisons=[]
    for prior in old:
        e=F(prior["epsilon"]);ends={}
        for mode in ("COMMON_ALL","GROUP_AB_FIXED_C","FIX_AB_SCALE_C"):
            pairs=[]
            for sign in (-1,1):
                scale=1+sign*e;assert scale>0
                a,b,c=(A*scale,B*scale,C*scale) if mode=="COMMON_ALL" else ((A*scale,B*scale,C) if mode=="GROUP_AB_FIXED_C" else (A,B,C*scale))
                assert a<0 and b<0 and c>0
                def val(x):return a*x*x+b*x+c
                lo=F(0);hi=F(200);assert val(lo)>0>val(hi)
                for i in range(48):
                    x=(lo+hi)/2;v=val(x)
                    if v>0:lo=x
                    elif v<0:hi=x
                    else:lo=hi=x;break
                assert val(lo)>=0>=val(hi)
                pair=(base+lo,base+hi);pairs.append(pair)
                if mode=="COMMON_ALL":
                    assert (a/scale,b/scale,c/scale)==(A,B,C) and pair==baseline
                rows.append(dict(epsilon=str(e),mode=mode,sign=sign,scale=str(scale),lambda_lower=str(pair[0]),lambda_upper=str(pair[1]),lower_value=str(val(lo)),upper_value=str(val(hi)),normalized_coefficients=[str(a/c),str(b/c)]))
            ends[mode]=(min(x[0] for x in pairs),max(x[1] for x in pairs))
        ind=(F(prior["lambda_lower"]),F(prior["lambda_upper"]))
        assert all(ind[0]<=z[0]<=baseline[0]<=baseline[1]<=z[1]<=ind[1] for z in ends.values())
        assert ends["COMMON_ALL"]==baseline
        widths={k:str(z[1]-z[0]) for k,z in ends.items()}
        comparisons.append(dict(epsilon=str(e),independent=list(map(str,ind)),independent_width=str(ind[1]-ind[0]),coupled={k:list(map(str,z)) for k,z in ends.items()},widths=widths,root_invariant_common=True))
    assert len(rows)==36 and len(comparisons)==6
    return dict(rows=rows,comparisons=comparisons,scope="ordinary synthetic comparison of independent coefficient boxes vs positive common or grouped scaling; common scale cancels exactly, finite bisection width not physical uncertainty; no actual costs or sensing")

def exact_normalized_ratio_polygon():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    prior=load_pin("scm-gate002-r295-next-lineage-scope-bands.json","a8cf3cd65585fcbb9f3242885a6fb352d6263814")["exact_cumulative_coefficient_boxes"]["envelopes"]
    base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    rows=[];profiles=[];mappings=[]
    for z in prior:
        e=F(z["epsilon"]);l=1-e;h=1+e;L=l/h;H=h/l
        def witness(u,v):return max(l,l/u,l/v),min(h,h/u,h/v)
        def root(u,v):
            def val(x):return 1-alpha*u*x*x-beta*v*x
            lo=F(0);hi=F(200);assert val(lo)>0>val(hi)
            for i in range(48):
                x=(lo+hi)/2;g=val(x)
                if g>0:lo=x
                elif g<0:hi=x
                else:lo=hi=x;break
            return base+lo,base+hi
        candidates=[(L,L),(F(1),L),(H,F(1)),(H,H),(F(1),H),(L,F(1)),(L,H),(H,L)]
        boxes=[]
        for i,(u,v) in enumerate(candidates):
            a,b=witness(u,v);feasible=a<=b
            assert feasible==(L<=u<=H and L<=v<=H and L<=u/v<=H)
            assert feasible==(i<6 or not e)
            band=root(u,v)
            if feasible:boxes.append(band)
            rows.append(dict(epsilon=str(e),candidate=i,u=str(u),v=str(v),denominator_lower=str(a),denominator_upper=str(b),feasible=feasible,lambda_bracket=list(map(str,band)),scope="infeasible corners are counterfactual algebra only"))
        for sa,sb,sc in itertools.product((l,h),repeat=3):
            u=sa/sc;v=sb/sc;a,b=witness(u,v);assert a<=sc<=b
            mappings.append(dict(epsilon=str(e),scales=list(map(str,(sa,sb,sc))),ratio=list(map(str,(u,v))),denominator_witness=str(sc)))
        expected=(F(z["lambda_lower"]),F(z["lambda_upper"]))
        actual=(min(x[0] for x in boxes),max(x[1] for x in boxes))
        assert actual==expected and actual==(root(H,H)[0],root(L,L)[1])
        profiles.append(dict(epsilon=str(e),ratio_lower=str(L),ratio_upper=str(H),distinct_vertices=len(set(candidates[:6])),rejected_cross_corners=sum(not (witness(u,v)[0]<=witness(u,v)[1]) for u,v in candidates[6:]),root_envelope=list(map(str,actual)),prior_exact_match=True))
    return dict(rows=rows,corner_mappings=mappings,profiles=profiles,scope="ordinary synthetic shared denominator normalized ratio polygon; rectangle overstates ratio tuples though root extrema coincide, no physical uncertainty, costs or sensing")

def exact_conditional_ratio_strip():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    prior=load_pin("scm-gate002-r297-next-anchor-lineage-bands.json","abea596d8164ec48203e5c8003b80ed0a6db3cd8")["exact_normalized_ratio_polygon"]["profiles"]
    base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    strips=[("1/4","1/3"),("1/2","3/4"),("3/4","1"),("1","1"),("1","4/3"),("4/3","2"),("2","3"),("4","5")]
    rows=[];checks=0
    def val(u,v,l):
        x=l-base
        return 1-alpha*u*x*x-beta*v*x
    def root(u,v):
        lo=base;hi=base+200;assert val(u,v,lo)>0>val(u,v,hi)
        for i in range(48):
            x=(lo+hi)/2;g=val(u,v,x)
            if g>0:lo=x
            elif g<0:hi=x
            else:lo=hi=x;break
        return lo,hi
    for z in prior:
        e=F(z["epsilon"]);L=F(z["ratio_lower"]);H=F(z["ratio_upper"]);l=1-e;h=1+e
        for a,b in strips:
            a=F(a);b=F(b);assert 0<a<=b
            planes=[(1,0,H),(-1,0,-L),(0,1,H),(0,-1,-L),(-1,L,0),(1,-H,0),(-1,a,0),(1,-b,0)]
            vertices=set()
            for (x,y,z1),(p,q,z2) in itertools.combinations(planes,2):
                d=x*q-p*y
                if not d:continue
                u=F(z1*q-z2*y,d);v=F(x*z2-p*z1,d)
                if all(c*u+d*v<=k for c,d,k in planes):vertices.add((u,v))
            assert bool(vertices)==(max(a,L)<=min(b,H))
            details=[];bounds=[]
            for u,v in sorted(vertices):
                lo=max(l,l/u,l/v);hi=min(h,h/u,h/v);assert lo<=hi and a<=u/v<=b
                band=root(u,v);bounds.append(band)
                details.append(dict(u=str(u),v=str(v),ratio=str(u/v),denominator_witness=[str(lo),str(hi)],root_bracket=list(map(str,band))))
            if bounds:
                lo=min(x[0] for x in bounds);hi=max(x[1] for x in bounds)
                assert all(val(u,v,lo)>=0>=val(u,v,hi) for u,v in vertices)
                assert F(z["root_envelope"][0])<=lo<=hi<=F(z["root_envelope"][1])
                checks+=len(vertices)
                env=[str(lo),str(hi)]
            else:env=None
            rows.append(dict(epsilon=str(e),strip=[str(a),str(b)],feasible=bool(vertices),vertices=details,root_envelope=env))
    return dict(rows=rows,feasible=sum(z["feasible"] for z in rows),held=sum(not z["feasible"] for z in rows),vertex_sign_checks=checks,scope="ordinary synthetic additional ratio-strip constraint, exact feasible closed polygon and monotone root envelopes; held means mathematical infeasibility only, no actual costs or sensing")

def exact_analytic_ratio_extrema():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    prior=load_pin("scm-gate002-r298-next-lineage-scope-bands.json","7bbf1939315bbfbdfa0238e02f3dc7011515f023")["exact_conditional_ratio_strip"]["rows"]
    base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    def root(u,v):
        def val(x):return 1-alpha*u*x*x-beta*v*x
        lo=F(0);hi=F(200);assert val(lo)>0>val(hi)
        for _ in range(48):
            x=(lo+hi)/2;g=val(x)
            if g>0:lo=x
            elif g<0:hi=x
            else:lo=hi=x;break
        return base+lo,base+hi
    rows=[];probes=[]
    for j,z in enumerate(prior):
        e=F(z["epsilon"]);L=(1-e)/(1+e);H=1/L;a,b=map(F,z["strip"])
        low=max(a,L);high=min(b,H)
        assert (low<=high)==z["feasible"]
        if low>high:
            rows.append(dict(profile=j,epsilon=str(e),strip=z["strip"],feasible=False,clipped=None,root_envelope=None,prior_match=True));continue
        t=max(low,min(F(1),high))
        def fixed(t):
            v0=max(L,L/t);v1=min(H,H/t);assert v0<=v1
            small=(t*v0,v0);large=(t*v1,v1)
            return small,large,(root(*large)[0],root(*small)[1])
        small,large,env=fixed(t)
        assert list(map(str,env))==z["root_envelope"]
        for u in (low,(low+high)/2,high):
            p0,p1,br=fixed(u)
            assert all(x<=y for x,y in zip(small,p0)) and all(x>=y for x,y in zip(large,p1))
            assert env[0]<=br[0]<=br[1]<=env[1]
            probes.append(dict(profile=j,ratio=str(u),small_pair=list(map(str,p0)),large_pair=list(map(str,p1)),root_envelope=list(map(str,br))))
        rows.append(dict(profile=j,epsilon=str(e),strip=z["strip"],feasible=True,clipped=list(map(str,(low,high))),nearest_one=str(t),small_pair=list(map(str,small)),large_pair=list(map(str,large)),root_envelope=list(map(str,env)),prior_match=True))
    assert len(rows)==48 and len(probes)==72
    return dict(rows=rows,probes=probes,formula_checks=len(rows),scope="ordinary synthetic analytic ray endpoints and closest-to-one strip extremizer; exact prior geometry agreement, no actual costs or sensing")

def exact_ratio_individual_caps():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    prior=load_pin("scm-gate002-r298-next-lineage-scope-bands.json","7bbf1939315bbfbdfa0238e02f3dc7011515f023")["exact_conditional_ratio_strip"]["rows"]
    base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    def val(u,v,t):
        x=t-base
        return 1-alpha*u*x*x-beta*v*x
    def root(u,v):
        lo=base;hi=base+200;assert val(u,v,lo)>0>val(u,v,hi)
        for _ in range(48):
            t=(lo+hi)/2;g=val(u,v,t)
            if g>0:lo=t
            elif g<0:hi=t
            else:lo=hi=t;break
        return lo,hi
    rows=[];checks=0
    for j,z in enumerate(prior):
        e=F(z["epsilon"]);L=(1-e)/(1+e);H=1/L;a,b=map(F,z["strip"]);a=max(a,L);b=min(b,H)
        for mode in ("NONE","U_MAX_1","V_MIN_1","U_MAX_1_V_MIN_1","U_MIN_1_V_MAX_1"):
            u0,u1,v0,v1=L,H,L,H
            if mode in ("U_MAX_1","U_MAX_1_V_MIN_1"):u1=F(1)
            if mode in ("V_MIN_1","U_MAX_1_V_MIN_1"):v0=F(1)
            if mode=="U_MIN_1_V_MAX_1":u0=F(1);v1=F(1)
            tl=max(a,u0/v1);th=min(b,u1/v0)
            planes=[(1,0,u1),(-1,0,-u0),(0,1,v1),(0,-1,-v0),(-1,a,0),(1,-b,0)]
            vertices=set()
            for (x,y,k),(p,q,n) in itertools.combinations(planes,2):
                d=x*q-p*y
                if not d:continue
                u=F(k*q-n*y,d);v=F(x*n-p*k,d)
                if all(c*u+d*v<=k for c,d,k in planes):vertices.add((u,v))
            feasible=tl<=th
            assert feasible==bool(vertices)
            if feasible:
                small=(max(u0,a*v0),max(v0,u0/b));large=(min(u1,b*v1),min(v1,u1/a))
                assert small in vertices and large in vertices
                assert all(small[0]<=u<=large[0] and small[1]<=v<=large[1] for u,v in vertices)
                lo=root(*large)[0];hi=root(*small)[1]
                assert all(val(u,v,lo)>=0>=val(u,v,hi) for u,v in vertices)
                checks+=len(vertices)
                env=[str(lo),str(hi)]
                assert F(z["root_envelope"][0])<=lo<=hi<=F(z["root_envelope"][1])
            else:small=large=env=None
            if mode=="NONE":assert env==z["root_envelope"]
            rows.append(dict(profile=j,mode=mode,feasible=feasible,ratio=None if not feasible else [str(tl),str(th)],small=None if small is None else list(map(str,small)),large=None if large is None else list(map(str,large)),vertices=len(vertices),root_envelope=env))
    return dict(rows=rows,feasible=sum(z["feasible"] for z in rows),held=sum(not z["feasible"] for z in rows),vertex_sign_checks=checks,baseline_matches=len(prior),scope="ordinary synthetic exact strip plus individual normalized coefficient caps; no physical uncertainty, costs or sensing")

def exact_continuous_cap_thresholds():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    strips=load_pin("scm-gate002-r298-next-lineage-scope-bands.json","7bbf1939315bbfbdfa0238e02f3dc7011515f023")["exact_conditional_ratio_strip"]["rows"]
    prior=load_pin("scm-gate002-r300-next-anchor-lineage-bands.json","3480bd915c4312d9b8da2fc2a38a0c2091925f73")["exact_ratio_individual_caps"]["rows"]
    by={(z["profile"],z["mode"]):z for z in prior};base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    def root(u,v):
        def val(x):return 1-alpha*u*x*x-beta*v*x
        lo=F(0);hi=F(200);assert val(lo)>0>val(hi)
        for _ in range(48):
            x=(lo+hi)/2;g=val(x)
            if g>0:lo=x
            elif g<0:hi=x
            else:lo=hi=x;break
        return base+lo,base+hi
    rows=[];probes=[];prior_checks=0
    for j,z in enumerate(strips):
        e=F(z["epsilon"]);L=(1-e)/(1+e);H=1/L;a,b=map(F,z["strip"]);a=max(a,L);b=min(b,H);old=by[j,"NONE"]
        for mode in ("U_MAX","U_MIN","V_MAX","V_MIN"):
            if not old["feasible"]:
                rows.append(dict(profile=j,mode=mode,status="baseline_held",feasibility_threshold=None,retention_threshold=None));continue
            small=tuple(map(F,old["small"]));large=tuple(map(F,old["large"]));idx=0 if mode[0]=="U" else 1;upper=mode.endswith("MAX")
            ft=small[idx] if upper else large[idx];rt=large[idx] if upper else small[idx]
            rows.append(dict(profile=j,mode=mode,status="baseline_feasible",feasibility_threshold=str(ft),retention_threshold=str(rt),feasible_relation=">=" if upper else "<=",retain_relation=">=" if upper else "<="))
            for c in sorted({L,H,F(1),ft,rt,(ft+rt)/2}):
                u0,u1,v0,v1=L,H,L,H
                if mode=="U_MAX":u1=c
                if mode=="U_MIN":u0=c
                if mode=="V_MAX":v1=c
                if mode=="V_MIN":v0=c
                f=max(a,u0/v1)<=min(b,u1/v0);assert f==(c>=ft if upper else c<=ft)
                retain=f and (c>=rt if upper else c<=rt)
                if f:
                    lo=(max(u0,a*v0),max(v0,u0/b));hi=(min(u1,b*v1),min(v1,u1/a))
                    assert all(x<=y for x,y in zip(lo,hi))
                    assert retain==(lo==small and hi==large)
                    env=list(map(str,(root(*hi)[0],root(*lo)[1])))
                    if retain:assert env==old["root_envelope"]
                else:env=None
                if c==1 and mode in ("U_MAX","V_MIN"):
                    assert env==by[j,mode+"_1"]["root_envelope"];prior_checks+=1
                probes.append(dict(profile=j,mode=mode,cap=str(c),feasible=f,retains_baseline=retain,root_envelope=env))
    return dict(rows=rows,probes=probes,prior_checks=prior_checks,feasible_baselines=sum(x["status"]=="baseline_feasible" for x in rows),held_baselines=sum(x["status"]=="baseline_held" for x in rows),scope="ordinary synthetic continuous one-coordinate cap thresholds, retained exact extremal pairs versus finite numerical root brackets; no actual uncertainty, cost or sensing")

def exact_joint_cap_threshold_regions():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    p=load_pin("scm-gate002-r294-next-anchor-lineage-bands.json","1615865ec30ee9669ee5eb963f4e28fe217644cb")["exact_cumulative_discriminant_certificate"]
    strips=load_pin("scm-gate002-r298-next-lineage-scope-bands.json","7bbf1939315bbfbdfa0238e02f3dc7011515f023")["exact_conditional_ratio_strip"]["rows"]
    old=load_pin("scm-gate002-r300-next-anchor-lineage-bands.json","3480bd915c4312d9b8da2fc2a38a0c2091925f73")["exact_ratio_individual_caps"]["rows"]
    single=load_pin("scm-gate002-r301-next-lineage-scope-bands.json","c4da330e15cc3f099b93f940cdf57761722397fd")["exact_continuous_cap_thresholds"]["rows"]
    by={(z["profile"],z["mode"]):z for z in old};sb={(z["profile"],z["mode"]):z for z in single}
    base=F(p["shift"]);alpha=-F(p["A"])/F(p["C"]);beta=-F(p["B"])/F(p["C"])
    def root(u,v):
        def val(x):return 1-alpha*u*x*x-beta*v*x
        lo=F(0);hi=F(200)
        for _ in range(48):
            x=(lo+hi)/2;g=val(x)
            if g>0:lo=x
            elif g<0:hi=x
            else:lo=hi=x;break
        return base+lo,base+hi
    rows=[];total={k:0 for k in "HJFR"};prior_checks=0
    for j,z in enumerate(strips):
        e=F(z["epsilon"]);L=(1-e)/(1+e);H=1/L;a,b=map(F,z["strip"]);a=max(a,L);b=min(b,H);pre=by[j,"NONE"]
        for um,vm in (("MAX","MAX"),("MIN","MIN"),("MAX","MIN"),("MIN","MAX")):
            if not pre["feasible"]:
                rows.append(dict(profile=j,mode=[um,vm],baseline_held=True));continue
            small=tuple(map(F,pre["small"]));large=tuple(map(F,pre["large"]))
            U=sorted({L,H,F(1),small[0],large[0],(small[0]+large[0])/2});V=sorted({L,H,F(1),small[1],large[1],(small[1]+large[1])/2})
            su=sb[j,"U_"+um];sv=sb[j,"V_"+vm];fu,ru=F(su["feasibility_threshold"]),F(su["retention_threshold"]);fv,rv=F(sv["feasibility_threshold"]),F(sv["retention_threshold"])
            codes=[];counts={k:0 for k in "HJFR"};witness=None;one_env=None
            for cu in U:
                code=""
                for cv in V:
                    single_ok=(cu>=fu if um=="MAX" else cu<=fu) and (cv>=fv if vm=="MAX" else cv<=fv)
                    cross=(cu>=a*cv if um=="MAX" and vm=="MIN" else cu<=b*cv if um=="MIN" and vm=="MAX" else True)
                    retain=(cu>=ru if um=="MAX" else cu<=ru) and (cv>=rv if vm=="MAX" else cv<=rv)
                    u0,u1=(L,cu) if um=="MAX" else (cu,H);v0,v1=(L,cv) if vm=="MAX" else (cv,H)
                    f=max(a,u0/v1)<=min(b,u1/v0)
                    assert f==(single_ok and cross) and (not retain or f)
                    if f:
                        lo=(max(u0,a*v0),max(v0,u0/b));hi=(min(u1,b*v1),min(v1,u1/a))
                        assert retain==(lo==small and hi==large)
                    if cu==cv==1 and um!=vm:
                        mode="U_MAX_1_V_MIN_1" if um=="MAX" else "U_MIN_1_V_MAX_1"
                        env=list(map(str,(root(*hi)[0],root(*lo)[1]))) if f else None
                        assert env==by[j,mode]["root_envelope"];prior_checks+=1;one_env=env
                    k=("R" if retain else "F") if f else ("J" if single_ok else "H")
                    if k=="J" and witness is None:witness=[str(cu),str(cv)]
                    code+=k;counts[k]+=1;total[k]+=1
                codes.append(code)
            rows.append(dict(profile=j,mode=[um,vm],baseline_held=False,u_caps=list(map(str,U)),v_caps=list(map(str,V)),matrix=codes,counts=counts,first_joint_only_hold=witness,one_envelope=one_env))
    return dict(rows=rows,total_counts=total,probes=sum(total.values()),prior_checks=prior_checks,scope="ordinary synthetic simultaneous single-coordinate cap feasibility and retention; H single hold, J joint-only hold, F feasible tighter, R retained; no actual costs, uncertainty or sensing")

def exact_joint_cap_region_areas():
    import hashlib,itertools
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    strips=load_pin("scm-gate002-r298-next-lineage-scope-bands.json","7bbf1939315bbfbdfa0238e02f3dc7011515f023")["exact_conditional_ratio_strip"]["rows"]
    prior=load_pin("scm-gate002-r302-next-scope-anchor-bands.json","5bae198bf5fb251d6485f93180af27a4593a06e8")["exact_joint_cap_threshold_regions"]
    single=load_pin("scm-gate002-r301-next-lineage-scope-bands.json","c4da330e15cc3f099b93f940cdf57761722397fd")["exact_continuous_cap_thresholds"]["rows"]
    sb={(z["profile"],z["mode"]):z for z in single}
    def inside(pt,planes):return all(a*pt[0]+b*pt[1]<=c for a,b,c in planes)
    def polygon(planes):
        pts=set()
        for (a,b,c),(d,e,f) in itertools.combinations(planes,2):
            det=a*e-d*b
            if not det:continue
            pt=(F(c*e-f*b,det),F(a*f-d*c,det))
            if inside(pt,planes):pts.add(pt)
        pts=sorted(pts)
        def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        def chain(points):
            ans=[]
            for p in points:
                while len(ans)>=2 and cross(ans[-2],ans[-1],p)<=0:ans.pop()
                ans.append(p)
            return ans
        hull=pts if len(pts)<=1 else chain(pts)[:-1]+chain(reversed(pts))[:-1]
        area=abs(sum((a[0]*b[1]-a[1]*b[0] for a,b in zip(hull,hull[1:]+hull[:1])),F(0)))/2
        dim=-1 if not hull else (0 if len(hull)==1 else (1 if not area else 2))
        return dict(area=str(area),dimension=dim,vertices=[list(map(str,p)) for p in hull]),area
    rows=[];checks=0;total={k:0 for k in "HJFR"}
    for z in prior["rows"]:
        j=z["profile"];um,vm=z["mode"];p=strips[j];eps=F(p["epsilon"]);L=(1-eps)/(1+eps);H=1/L;a,b=map(F,p["strip"]);a=max(a,L);b=min(b,H)
        domain=[(1,0,H),(-1,0,-L),(0,1,H),(0,-1,-L)]
        D,da=polygon(domain)
        if z["baseline_held"]:S=J=R=dict(area="0",dimension=-1,vertices=[]);sa=ja=ra=F(0)
        else:
            su=sb[j,"U_"+um];sv=sb[j,"V_"+vm]
            fu,ru=F(su["feasibility_threshold"]),F(su["retention_threshold"]);fv,rv=F(sv["feasibility_threshold"]),F(sv["retention_threshold"])
            us=1 if um=="MIN" else -1;vs=1 if vm=="MIN" else -1
            sp=domain+[(us,0,us*fu),(0,vs,vs*fv)]
            jp=sp+([(-1,a,0)] if um=="MAX" and vm=="MIN" else ([(1,-b,0)] if um=="MIN" and vm=="MAX" else []))
            rp=domain+[(us,0,us*ru),(0,vs,vs*rv)]
            S,sa=polygon(sp);J,ja=polygon(jp);R,ra=polygon(rp)
            assert all(inside(tuple(map(F,pt)),jp) for pt in R["vertices"])
            for u,row in zip(map(F,z["u_caps"]),z["matrix"]):
                for v,k in zip(map(F,z["v_caps"]),row):
                    pt=(u,v);calc="R" if inside(pt,rp) else ("F" if inside(pt,jp) else ("J" if inside(pt,sp) else "H"))
                    assert calc==k;checks+=1;total[k]+=1
        areas=dict(H=da-sa,J=sa-ja,F=ja-ra,R=ra)
        assert min(areas.values())>=0 and sum(areas.values())==da
        rows.append(dict(profile=j,mode=[um,vm],domain=D,single=S,joint=J,retained=R,areas={k:str(v) for k,v in areas.items()},fractions=None if not da else {k:str(v/da) for k,v in areas.items()},baseline_held=z["baseline_held"]))
    assert checks==prior["probes"] and total==prior["total_counts"]
    return dict(rows=rows,grid_checks=checks,domain_dimensions={str(d):sum(z["domain"]["dimension"]==d for z in rows) for d in (0,1,2)},scope="ordinary synthetic exact geometric area in stipulated cap square; zero-area domains explicit, area fractions not probabilities or measured uncertainty/cost/sensing")

def exact_dimensional_boundary_metrics():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r303-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="7db560e4cab61a169ba905536da47a99b0f62842"
    prior=json.loads(raw)["exact_joint_cap_region_areas"]["rows"];rows=[];counts={}
    def metric(z):
        pts=[tuple(map(F,p)) for p in z["vertices"]];dim=z["dimension"]
        if dim==-1:
            assert not pts
            return dict(dimension=-1,span=None,l1_boundary=None,intrinsic_l1=None,edge_squared_lengths=[],point_count=0)
        sx=max(p[0] for p in pts)-min(p[0] for p in pts);sy=max(p[1] for p in pts)-min(p[1] for p in pts)
        if dim==0:
            assert len(pts)==1 and sx==sy==0
            return dict(dimension=0,span=["0","0"],l1_boundary=None,intrinsic_l1=None,edge_squared_lengths=[],point_count=1)
        edges=list(zip(pts,pts[1:]+pts[:1])) if dim==2 else [(pts[0],pts[-1])]
        ds=[(abs(a[0]-b[0]),abs(a[1]-b[1])) for a,b in edges]
        l1=sum((a+b for a,b in ds),F(0))
        assert l1==(2 if dim==2 else 1)*(sx+sy)
        return dict(dimension=dim,span=list(map(str,(sx,sy))),l1_boundary=str(l1) if dim==2 else None,intrinsic_l1=str(l1) if dim==1 else None,edge_squared_lengths=[str(a*a+b*b) for a,b in ds],point_count=0)
    for z in prior:
        mm={key:metric(z[key]) for key in ("domain","single","joint","retained")}
        d=mm["domain"];r=mm["retained"];dim=r["dimension"];counts[str(dim)]=counts.get(str(dim),0)+1
        if dim>=0:
            assert all(F(x)<=F(y) for x,y in zip(r["span"],d["span"]))
        norm=None;kind="empty"
        if dim==2:
            norm=z["fractions"]["R"];kind="area_fraction"
            assert F(r["l1_boundary"])<=F(d["l1_boundary"])
        elif dim==1:
            assert sum(F(x)>0 for x in r["span"])==1 and d["dimension"]==2
            norm=str(F(r["intrinsic_l1"])/F(d["span"][0]));kind="axis_line_length_over_domain_side"
        elif dim==0:
            kind="point_present"
        rows.append(dict(profile=z["profile"],mode=z["mode"],regions=mm,retention_metric_kind=kind,retention_metric=norm,zero_area_nonempty=dim in (0,1)))
    assert counts=={"-1":96,"0":78,"1":12,"2":6}
    return dict(rows=rows,retention_dimensions=counts,zero_area_nonempty=sum(z["zero_area_nonempty"] for z in rows),scope="ordinary synthetic geometry exact L1 boundary/intrinsic segment metrics with squared Euclidean edge evidence; dimensions and units distinct, no actual costs, probability or sensing")

def exact_retained_erosion_margins():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=load_pin("scm-gate002-r303-next-anchor-lineage-bands.json","7db560e4cab61a169ba905536da47a99b0f62842")["exact_joint_cap_region_areas"]["rows"]
    metrics=load_pin("scm-gate002-r304-next-lineage-scope-bands.json","ac23d2be4eb3f5522a49beccb94391c75f029070")["exact_dimensional_boundary_metrics"]["rows"]
    rows=[];counts={"ambient_positive":0,"intrinsic_positive":0}
    for z,m in zip(prior,metrics):
        assert z["profile"]==m["profile"] and z["mode"]==m["mode"]
        pts=[tuple(map(F,p)) for p in z["retained"]["vertices"]];dim=z["retained"]["dimension"]
        if not pts:
            rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=-1,ambient_radius=None,intrinsic_radius=None,probes=[]));continue
        a,b=min(x[0] for x in pts),max(x[0] for x in pts)
        c,d=min(x[1] for x in pts),max(x[1] for x in pts)
        x,y=b-a,d-c
        assert [str(x),str(y)]==m["regions"]["retained"]["span"] and dim==int(x>0)+int(y>0)
        assert set(pts)=={(u,v) for u in (a,b) for v in (c,d)}
        side=F(m["regions"]["domain"]["span"][0]);step=side/100 if side else F(1,100)
        ambient=min(x,y)/2;intrinsic=min(k for k in (x,y) if k>0)/2 if dim else F(0)
        center=((a+b)/2,(c+d)/2);probes=[]
        for mode,r in (("ambient",ambient),("intrinsic",intrinsic)):
            counts[mode+"_positive"]+=int(r>0)
            active=(True,True) if mode=="ambient" else (x>0,y>0)
            for delta in sorted({F(0),r/2,r,r+step}):
                # Point intrinsic erosion is defined here as radius zero, not vacuous success at positive radius.
                ax=delta if active[0] else F(0);ay=delta if active[1] else F(0)
                lo=(a+ax,c+ay);hi=(b-ax,d-ay)
                ok=lo[0]<=hi[0] and lo[1]<=hi[1] and (mode!="intrinsic" or dim>0 or delta==0)
                assert ok==(delta<=r)
                nd=int(hi[0]>lo[0])+int(hi[1]>lo[1]) if ok else -1
                if ok:assert all(l<=k<=h for l,k,h in zip(lo,center,hi))
                probes.append(dict(mode=mode,delta=str(delta),dimension=nd,bounds=[list(map(str,lo)),list(map(str,hi))] if ok else None))
        rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=dim,center=list(map(str,center)),ambient_radius=str(ambient),intrinsic_radius=str(intrinsic),ambient_normalized=str(ambient/side) if side else None,intrinsic_normalized=str(intrinsic/side) if side else None,probes=probes))
    assert counts=={"ambient_positive":6,"intrinsic_positive":18}
    return dict(rows=rows,positive_radii=counts,probe_count=sum(len(z["probes"]) for z in rows),scope="ordinary synthetic closed L-infinity erosion of retained cap rectangles; ambient perturbation includes both coordinates, intrinsic line includes its own axis only, point radius stipulated zero; no real uncertainty costs or sensing")

def exact_anisotropic_retained_erosion():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def load_pin(name,sha):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)
    prior=load_pin("scm-gate002-r303-next-anchor-lineage-bands.json","7db560e4cab61a169ba905536da47a99b0f62842")["exact_joint_cap_region_areas"]["rows"]
    old=load_pin("scm-gate002-r305-next-scope-anchor-bands.json","88daaa8b6e015f4bdc13d9a6bc844b41dff8c564")["exact_retained_erosion_margins"]["rows"]
    rows=[];counts={str(d):0 for d in (-1,0,1,2)};old_checks=0
    for z,m in zip(prior,old):
        assert z["profile"]==m["profile"] and z["mode"]==m["mode"]
        pts=[tuple(map(F,p)) for p in z["retained"]["vertices"]];dim=z["retained"]["dimension"]
        if not pts:
            rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=-1,radii=None,probes=[]));continue
        lo=(min(x[0] for x in pts),min(x[1] for x in pts));hi=(max(x[0] for x in pts),max(x[1] for x in pts))
        r=tuple((h-l)/2 for l,h in zip(lo,hi))
        assert min(r)==F(m["ambient_radius"])
        domain=[tuple(map(F,p)) for p in z["domain"]["vertices"]];side=max(p[0] for p in domain)-min(p[0] for p in domain);step=side/100 if side else F(1,100)
        def calc(du,dv):
            ds=(du,dv);a=tuple(x+y for x,y in zip(lo,ds));b=tuple(x-y for x,y in zip(hi,ds))
            feasible=all(x<=y for x,y in zip(a,b))
            assert feasible==all(x<=y for x,y in zip(ds,r))
            if not feasible:return -1,None,None
            d=sum(x<y for x,y in zip(a,b));area=(b[0]-a[0])*(b[1]-a[1])
            assert (area>0)==(d==2)
            return d,[list(map(str,a)),list(map(str,b))],str(area)
        probes=[]
        for du in sorted({F(0),r[0]/2,r[0],r[0]+step}):
            for dv in sorted({F(0),r[1]/2,r[1],r[1]+step}):
                d,b,area=calc(du,dv);counts[str(d)]+=1
                probes.append(dict(delta=[str(du),str(dv)],dimension=d,bounds=b,area=area))
        for p in m["probes"]:
            t=F(p["delta"])
            if p["mode"]=="ambient":du=dv=t
            elif dim==0:du=dv=t  # stipulated point intrinsic nonzero held
            else:du=t if r[0]>0 else F(0);dv=t if r[1]>0 else F(0)
            d,b,area=calc(du,dv);assert d==p["dimension"] and b==p["bounds"];old_checks+=1
        rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=dim,radii=list(map(str,r)),probes=probes))
    assert old_checks==432 and sum(counts.values())==504
    return dict(rows=rows,counts=counts,prior_diagonal_intrinsic_checks=old_checks,probe_count=sum(counts.values()),scope="ordinary synthetic independent L-infinity coordinate radii and dimension transitions; no actual uncertainty costs or sensing")

def exact_budgeted_anisotropic_frontier():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r306-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="7f5b3891d2ca631c642604dce7fc36898aa8a5e1"
    prior=json.loads(raw)["exact_anisotropic_retained_erosion"]["rows"]
    rows=[];total={"held":0,"feasible":0,"positive_area":0,"zero_area":0}
    for z in prior:
        if z["radii"] is None:
            rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=-1,probes=[]));continue
        ru,rv=map(F,z["radii"]);probes=[]
        for omega in map(F,("1/2","1","2")):
            M=ru+omega*rv
            budgets=sorted({F(0),M/4,M/2,3*M/4,M,5*M/4}) if M else [F(0),F(1,100)]
            for B in budgets:
                lo=max(F(0),B-omega*rv);hi=min(ru,B)
                if lo>hi:
                    assert B>M;total["held"]+=1
                    probes.append(dict(weight=str(omega),spent=str(B),limit=str(M),feasible=False));continue
                assert 0<=B<=M;total["feasible"]+=1
                def area(x):return 4*(ru-x)*(rv-(B-x)/omega)
                x0=(B+ru-omega*rv)/2;x=max(lo,min(hi,x0));y=(B-x)/omega
                top=area(x);bottom=min(area(lo),area(hi));assert top>=bottom>=0
                assert top>=area((lo+hi)/2)
                assert x+omega*y==B and 0<=x<=ru and 0<=y<=rv
                assert (top>0)==(ru>0 and rv>0 and B<M)
                total["positive_area" if top>0 else "zero_area"]+=1
                dim=int(ru>x)+int(rv>y)
                probes.append(dict(weight=str(omega),spent=str(B),limit=str(M),feasible=True,u_interval=list(map(str,(lo,hi))),stationary=str(x0),maximizer=list(map(str,(x,y))),maximum_area=str(top),minimum_area=str(bottom),dimension_at_max=dim,endpoint_areas=list(map(str,(area(lo),area(hi))))))
        rows.append(dict(profile=z["profile"],mode=z["mode"],dimension=z["dimension"],radii=list(map(str,(ru,rv))),probes=probes))
    assert total["held"]+total["feasible"]==792
    return dict(rows=rows,counts=total,probe_count=792,scope="ordinary synthetic equality-spent formal budget du+omega*dv, not monetary, resource, actual uncertainty or sensing; concave remaining area exact extrema")

def exact_continuous_budget_phases():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r307-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="d0778710f1b1a7c082ccc18ff104e235e0f72a3a"
    prior=json.loads(raw)["exact_budgeted_anisotropic_frontier"]["rows"]
    rows=[];checks=0;segments=0;positive=0;held=0
    def ev(c,x):return c[0]+c[1]*x+c[2]*x*x
    for z in prior:
        if not z["probes"]:continue
        ru,rv=map(F,z["radii"])
        for o in map(F,("1/2","1","2")):
            m=min(ru,o*rv);H=max(ru,o*rv);M=m+H
            edges=sorted({F(0),m,H-m,M})
            def formula(B):
                T=M-B
                return (4*m*(T-m)/o if T>=2*m else T*T/o, F(0) if T<=H else 4*H*(T-H)/o)
            bands=[]
            for a,b in zip(edges,edges[1:]):
                x=(a+b)/2
                cmax=(4*m*H/o,-4*m/o,F(0)) if x<=H-m else (M*M/o,-2*M/o,1/o)
                cmin=(4*H*m/o,-4*H/o,F(0)) if x<=m else (F(0),F(0),F(0))
                for v in (a,x,b):
                    assert (ev(cmax,v),ev(cmin,v))==formula(v)
                assert all(c[1]+2*c[2]*v<=0 for c in (cmax,cmin) for v in (a,b))
                if bands:
                    assert F(bands[-1]["max_right"])==ev(cmax,a) and F(bands[-1]["min_right"])==ev(cmin,a)
                bands.append(dict(lower=str(a),upper=str(b),max_coeff=list(map(str,cmax)),min_coeff=list(map(str,cmin)),max_left=str(ev(cmax,a)),max_right=str(ev(cmax,b)),min_left=str(ev(cmin,a)),min_right=str(ev(cmin,b)),max_mid=str(ev(cmax,x)),min_mid=str(ev(cmin,x))))
                segments+=1
            for p in z["probes"]:
                if F(p["weight"])!=o:continue
                B=F(p["spent"]);f=0<=B<=M;assert f==p["feasible"]
                if f:
                    mx,mn=formula(B);assert mx==F(p["maximum_area"]) and mn==F(p["minimum_area"])
                    positive+=int(mx>0)
                else:held+=1
                checks+=1
            rows.append(dict(profile=z["profile"],mode=z["mode"],weight=str(o),m=str(m),H=str(H),limit=str(M),breakpoints=list(map(str,edges)),switch_order="coincident" if H==2*m else ("max_then_min" if H<2*m else "min_then_max"),segments=bands,dimension=z["dimension"]))
    assert len(rows)==288 and checks==792 and positive==72 and held==288
    return dict(rows=rows,prior_checks=checks,segment_count=segments,positive_prior=positive,held_prior=held,scope="ordinary synthetic continuous equality-budget area envelopes in residual coordinates; closed-form piecewise coefficients, no actual monetary/resource cost, sensing or uncertainty")

def exact_inverse_retained_area_thresholds():
    import hashlib
    from pathlib import Path
    from math import isqrt
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r308-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="71e2ca4926beda885c98d876b4a7f2d7aa2f8980"
    prior=json.loads(raw)["exact_continuous_budget_phases"]["rows"]
    rows=[];held=[];checks=0;counts={}
    for z in prior:
        m,H,o,M=map(F,(z["m"],z["H"],z["weight"],z["limit"]))
        A=4*m*H/o
        ident=dict(profile=z["profile"],mode=z["mode"],weight=str(o),m=str(m),H=str(H),limit=str(M),baseline_area=str(A))
        if not A:
            held.append(dict(**ident,status="undefined_normalization"));continue
        def area(B):
            T=M-B
            return (4*m*(T-m)/o if T>=2*m else T*T/o,F(0) if T<=H else 4*H*(T-H)/o)
        def prior_area(B,which):
            for seg in z["segments"]:
                if F(seg["lower"])<=B<=F(seg["upper"]):
                    c=list(map(F,seg[which+"_coeff"]))
                    return c[0]+c[1]*B+c[2]*B*B
            raise AssertionError(B)
        for p in sorted({F(0),F(1,16),F(1,4),F(1,2),F(3,4),F(1),m/H}):
            target=p*A;rad=None
            worst=M if not p else m*(1-p)
            if not p:
                lo=hi=M;kind="zero_inclusive"
            elif p>=m/H:
                lo=hi=H*(1-p);kind="linear"
            else:
                rad=4*p*m*H
                rn,rd=isqrt(rad.numerator),isqrt(rad.denominator)
                if rn*rn==rad.numerator and rd*rd==rad.denominator:
                    lo=hi=M-F(rn,rd);kind="quadratic_rational"
                else:
                    D=10**24;n=isqrt(rad.numerator*D*D//rad.denominator)
                    assert F(n,D)**2<rad<F(n+1,D)**2
                    lo=M-F(n+1,D);hi=M-F(n,D);kind="quadratic_surd"
            for B in (lo,hi,worst):
                assert 0<=B<=M
                assert area(B)==(prior_area(B,"max"),prior_area(B,"min"));checks+=1
            assert area(lo)[0]>=target>=area(hi)[0] and area(worst)[1]==target
            assert (lo<=hi and worst<=hi)
            if lo<hi:assert area(lo)[0]>target>area(hi)[0]
            counts[kind]=counts.get(kind,0)+1
            rows.append(dict(**ident,p=str(p),target_area=str(target),switch_fraction=str(m/H),kind=kind,possible_lower=str(lo),possible_upper=str(hi),possible_exact=str(lo) if lo==hi else None,surd_radicand=str(rad) if rad is not None else None,guaranteed_limit=str(worst),max_lower=str(area(lo)[0]),max_upper=str(area(hi)[0]),min_guaranteed=str(area(worst)[1])))
    assert len(held)==270 and len({json.dumps([r["profile"],r["mode"],r["weight"]],sort_keys=True) for r in rows})==18 and checks==3*len(rows)
    return dict(rows=rows,held=held,prior_checks=checks,kind_counts=counts,scope="ordinary synthetic inverse inclusive retained-area fractions; normalized denominator zero held; formal coordinate budget only, not actual cost or sensing")

def exact_joint_threshold_budget_bands():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    phase=read("scm-gate002-r308-next-scope-anchor-bands.json","71e2ca4926beda885c98d876b4a7f2d7aa2f8980","exact_continuous_budget_phases")
    prior=read("scm-gate002-r309-next-anchor-lineage-bands.json","0bcdedeb38fdfb4cd885951fb7c508efb7f08160","exact_inverse_retained_area_thresholds")
    def key(z):return json.dumps([z["profile"],z["mode"],z["weight"]],sort_keys=True)
    groups={}
    for z in prior["rows"]:groups.setdefault(key(z),[]).append(z)
    rows=[];counts={};comparisons=0
    for z in phase["rows"]:
        if key(z) not in groups:continue
        m,H,o,M=map(F,(z["m"],z["H"],z["weight"],z["limit"]))
        A=4*m*H/o
        th=sorted(groups[key(z)],key=lambda p:F(p["p"]))
        edges=list(map(F,z["breakpoints"]))
        def area(B):
            for seg in z["segments"]:
                if F(seg["lower"])<=B<=F(seg["upper"]):
                    def ev(which):
                        c=list(map(F,seg[which+"_coeff"]))
                        return c[0]+c[1]*B+c[2]*B*B
                    return ev("max"),ev("min")
            raise AssertionError(B)
        def inverse_check(B,p,all_alloc):
            if all_alloc:return B<=F(p["guaranteed_limit"])
            if p["possible_exact"] is not None:return B<=F(p["possible_exact"])
            assert p["kind"]=="quadratic_surd"
            return (M-B)**2>=F(p["surd_radicand"])
        for pL,pH in zip(th,th[1:]):
            a,b=map(F,(pL["p"],pH["p"]))
            for BL,BH in zip(edges,edges[1:]):
                flags={}
                for pn,p in (("exists_threshold",pL),("all_thresholds",pH)):
                    for bn,B in (("exists_budget",BL),("all_budgets",BH)):
                        for an,idx in (("exists_allocation",0),("all_allocations",1)):
                            k=pn+"/"+bn+"/"+an
                            ok=area(B)[idx]>=F(p["p"])*A
                            assert ok==inverse_check(B,p,idx==1);comparisons+=1
                            flags[k]=ok;counts[k]=counts.get(k,0)+int(ok)
                assert all(not val or flags["exists_threshold/exists_budget/exists_allocation"] for val in flags.values())
                assert not flags["all_thresholds/all_budgets/all_allocations"] or all(flags.values())
                rows.append(dict(profile=z["profile"],mode=z["mode"],weight=z["weight"],p_band=[str(a),str(b)],B_band=[str(BL),str(BH)],baseline_area=str(A),area_at_lower=list(map(str,area(BL))),area_at_upper=list(map(str,area(BH))),flags=flags))
    assert len(groups)==18 and len(prior["held"])==270 and len(rows)==324 and comparisons==2592
    return dict(rows=rows,held_zero_baseline=len(prior["held"]),independent_endpoint_comparisons=comparisons,true_counts=counts,scope="ordinary synthetic independent inclusive rectangular threshold and formal-budget bands, all/exists quantifiers evaluated via monotonic endpoint extrema; no actual cost, sensing, or device")

def exact_coupled_threshold_budget_paths():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    phase=read("scm-gate002-r308-next-scope-anchor-bands.json","71e2ca4926beda885c98d876b4a7f2d7aa2f8980","exact_continuous_budget_phases")
    prior=read("scm-gate002-r310-next-lineage-scope-bands.json","6e581a676c2315a1b5ed0a0fe3eb409ab9099bfc","exact_joint_threshold_budget_bands")
    def key(z):return json.dumps([z["profile"],z["mode"],z["weight"]],sort_keys=True)
    by={key(z):z for z in phase["rows"]}
    rows=[];counts={};tightened={};checks=0;interior=0
    for z in prior["rows"]:
        pL,pH=map(F,z["p_band"]);BL,BH=map(F,z["B_band"]);A=F(z["baseline_area"])
        seg=next(s for s in by[key(z)]["segments"] if F(s["lower"])==BL and F(s["upper"])==BH)
        for direction,first,last in (("increasing",pL,pH),("decreasing",pH,pL)):
            beta=(last-first)/(BH-BL);alpha=first-beta*BL
            assert alpha+beta*BL==first and alpha+beta*BH==last
            f={};results={}
            for alloc,which,idx in (("exists_allocation","max",0),("all_allocations","min",1)):
                c=list(map(F,seg[which+"_coeff"]))
                d=(c[0]-A*alpha,c[1]-A*beta,c[2])
                def ev(B):return d[0]+d[1]*B+d[2]*B*B
                candidates=[BL,BH];stationary=None
                if d[2]:
                    v=-d[1]/(2*d[2])
                    if BL<v<BH:
                        candidates.append(v);stationary=str(v);interior+=1
                        assert ev(v)==d[0]-d[1]*d[1]/(4*d[2])
                values=[ev(x) for x in candidates]
                mn,mx=min(values),max(values)
                assert ev(BL)==F(z["area_at_lower"][idx])-A*first
                assert ev(BH)==F(z["area_at_upper"][idx])-A*last
                for x in (BL,(BL+BH)/2,BH):
                    p=alpha+beta*x
                    assert pL<=p<=pH
                    assert ev(x)==c[0]+c[1]*x+c[2]*x*x-A*p
                    assert mn<=ev(x)<=mx;checks+=1
                e="exists_path/"+alloc;u="all_path/"+alloc
                f[e]=mx>=0;f[u]=mn>=0
                er=z["flags"]["exists_threshold/exists_budget/"+alloc]
                ur=z["flags"]["all_thresholds/all_budgets/"+alloc]
                assert not f[e] or er
                assert not ur or f[u]
                tightened[e]=tightened.get(e,0)+int(er and not f[e])
                tightened[u]=tightened.get(u,0)+int(f[u] and not ur)
                results[alloc]=dict(margin_coeff=list(map(str,d)),stationary=stationary,minimum=str(mn),maximum=str(mx),min_witness=str(candidates[values.index(mn)]),max_witness=str(candidates[values.index(mx)]),endpoint_margins=[str(values[0]),str(values[1])])
            for k,v in f.items():counts[k]=counts.get(k,0)+int(v)
            rows.append(dict(profile=z["profile"],mode=z["mode"],weight=z["weight"],p_band=z["p_band"],B_band=z["B_band"],direction=direction,p_coeff=list(map(str,(alpha,beta))),flags=f,allocation=results))
    assert len(rows)==648 and checks==3888 and prior["held_zero_baseline"]==270
    return dict(rows=rows,held_zero_baseline=prior["held_zero_baseline"],direct_margin_checks=checks,interior_stationary=interior,true_counts=counts,strict_rectangle_refinements=tightened,scope="ordinary synthetic coupled linear threshold and equality-budget paths, exact rational extrema; no actual cost, sensing, or device")

def exact_coupled_path_feasible_sets():
    import hashlib
    from pathlib import Path
    from math import isqrt
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r311-next-scope-anchor-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="8c40ab36bd6a728e0d9a743f0a9ccc9486a6e312"
    prior=json.loads(raw)["exact_coupled_threshold_budget_paths"]
    rows=[];counts={};roots_count={};checks=0
    for z in prior["rows"]:
        BL,BH=map(F,z["B_band"])
        for alloc,a in z["allocation"].items():
            c0,c1,c2=map(F,a["margin_coeff"])
            def ev(x):return c0+c1*x+c2*x*x
            def exact(x):return (x,x)
            def root(l,r):
                fl,fr=ev(l),ev(r);assert fl*fr<0
                if not c2:
                    x=-c0/c1;assert l<x<r and ev(x)==0
                    return exact(x),"linear",None
                D=c1*c1-4*c2*c0;assert D>0
                sn,sd=isqrt(D.numerator),isqrt(D.denominator)
                if sn*sn==D.numerator and sd*sd==D.denominator:
                    sq=F(sn,sd)
                    possible=[(-c1+t*sq)/(2*c2) for t in (-1,1) if l<(-c1+t*sq)/(2*c2)<r]
                    assert len(possible)==1 and ev(possible[0])==0
                    return exact(possible[0]),"quadratic_rational",D
                for _ in range(96):
                    mid=(l+r)/2
                    fm=ev(mid);assert fm
                    if fm*ev(l)>0:l=mid
                    else:r=mid
                assert ev(l)*ev(r)<0 and r-l<=(BH-BL)/2**96
                return (l,r),"quadratic_surd",D
            edges=sorted({BL,BH}|({F(a["stationary"])} if a["stationary"] is not None else set()))
            segments=[];certs=[]
            for l,r in zip(edges,edges[1:]):
                fl,fr=ev(l),ev(r)
                if fl>=0 and fr>=0:segments.append((exact(l),exact(r)))
                elif fl<0 and fr<0:pass
                elif not fl:segments.append((exact(l),exact(l)))
                elif not fr:segments.append((exact(r),exact(r)))
                else:
                    rr,kind,D=root(l,r)
                    certs.append(dict(kind=kind,lower=str(rr[0]),upper=str(rr[1]),discriminant=str(D) if D is not None else None,lower_margin=str(ev(rr[0])),upper_margin=str(ev(rr[1]))))
                    roots_count[kind]=roots_count.get(kind,0)+1
                    segments.append((exact(l),rr) if fl>0 else (rr,exact(r)))
                checks+=1
            merged=[]
            for l,r in segments:
                if merged and merged[-1][1]==l:merged[-1]=(merged[-1][0],r)
                else:merged.append((l,r))
            low=sum((max(F(0),r[0]-l[1]) for l,r in merged),F(0))/(BH-BL)
            high=sum((r[1]-l[0] for l,r in merged),F(0))/(BH-BL)
            all_domain=merged==[(exact(BL),exact(BH))]
            assert 0<=low<=high<=1
            assert bool(merged)==z["flags"]["exists_path/"+alloc]
            assert all_domain==z["flags"]["all_path/"+alloc]
            positive=sum(l!=r for l,r in merged);points=len(merged)-positive
            status="full" if all_domain else "empty" if not merged else "isolated_only" if not positive else "mixed_points_intervals" if points else "one_interval" if positive==1 else "two_intervals"
            counts[status]=counts.get(status,0)+1
            rows.append(dict(profile=z["profile"],mode=z["mode"],weight=z["weight"],p_band=z["p_band"],B_band=z["B_band"],direction=z["direction"],allocation=alloc,margin_coeff=a["margin_coeff"],status=status,intervals=[dict(lower=list(map(str,l)),upper=list(map(str,r))) for l,r in merged],isolated_points=points,positive_intervals=positive,fraction_lower=str(low),fraction_upper=str(high),fraction_exact=str(low) if low==high else None,crossing_roots=certs))
    assert len(rows)==1296 and prior["held_zero_baseline"]==270 and checks==1296+prior["interior_stationary"]
    return dict(rows=rows,held_zero_baseline=270,monotone_segments=checks,status_counts=counts,crossing_root_counts=roots_count,scope="ordinary synthetic exact feasible closed sets and bounded path length fractions; not probabilities, actual cost, sensing, or device")

def exact_simultaneous_coupled_path_sets():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r312-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="9e9725778a45129df22a6cd3d81c5f774bf299aa"
    prior=json.loads(raw)["exact_coupled_path_feasible_sets"]
    groups={}
    for z in prior["rows"]:
        key=json.dumps([z[k] for k in ("profile","mode","weight","p_band","B_band","allocation")],sort_keys=True)
        groups.setdefault(key,{})[z["direction"]]=z
    def merge(rs):
        out=[]
        for l,r in sorted(rs):
            if l>r:continue
            if out and l<=out[-1][1]:out[-1]=(out[-1][0],max(out[-1][1],r))
            else:out.append((l,r))
        return out
    def intersect(a,b):return merge([(max(l,x),min(r,y)) for l,r in a for x,y in b])
    def convert(z,outer):
        return merge([(F(v["lower"][0 if outer else 1]),F(v["upper"][1 if outer else 0])) for v in z["intervals"]])
    def length(rs):return sum((r-l for l,r in rs),F(0))
    def contains(rs,x):return any(l<=x<=r for l,r in rs)
    def serial(rs):return [[str(l),str(r)] for l,r in rs]
    rows=[];checks=0;counts={}
    for pair in groups.values():
        i,d=pair["increasing"],pair["decreasing"]
        BL,BH=map(F,i["B_band"]);C=(BL+BH)/2;span=BH-BL
        sets={}
        for outer in (False,True):
            I,D=convert(i,outer),convert(d,outer)
            U=merge(I+D);V=intersect(I,D)
            pieceU=merge(intersect(I,[(BL,C)])+intersect(D,[(C,BH)]))
            pieceV=merge(intersect(D,[(BL,C)])+intersect(I,[(C,BH)]))
            assert U==pieceU and V==pieceV
            assert length(U)+length(V)==length(I)+length(D);checks+=3
            sets[outer]=(U,V)
        for n,label in enumerate(("union","intersection")):
            inner,outer=sets[False][n],sets[True][n]
            assert intersect(inner,outer)==inner
            lo,hi=length(inner)/span,length(outer)/span
            assert 0<=lo<=hi<=1
            status="full" if inner==[(BL,BH)] else "empty" if not outer else "isolated_only" if hi==0 and inner else "positive_length" if lo>0 else "boundary_uncertain"
            counts[label+"/"+status]=counts.get(label+"/"+status,0)+1
            for B in (BL,(BL+C)/2,C,(C+BH)/2,BH):
                def ev(z):
                    a,b,c=map(F,z["margin_coeff"])
                    return a+b*B+c*B*B
                v=(max if n==0 else min)(ev(i),ev(d))>=0
                assert not contains(inner,B) or v
                assert not v or contains(outer,B)
                checks+=1
            rows.append(dict(profile=i["profile"],mode=i["mode"],weight=i["weight"],p_band=i["p_band"],B_band=i["B_band"],allocation=i["allocation"],operation=label,midpoint=str(C),inner_intervals=serial(inner),outer_intervals=serial(outer),status=status,fraction_lower=str(lo),fraction_upper=str(hi),fraction_exact=str(lo) if lo==hi else None))
        u,v=rows[-2:]
        a=F(u["fraction_lower"])+F(v["fraction_lower"]);b=F(u["fraction_upper"])+F(v["fraction_upper"])
        p=F(i["fraction_lower"])+F(d["fraction_lower"]);q=F(i["fraction_upper"])+F(d["fraction_upper"])
        assert a<=q and p<=b;checks+=1
    assert len(groups)==648 and len(rows)==1296 and checks==11016 and prior["held_zero_baseline"]==270
    return dict(rows=rows,paired_paths=len(groups),held_zero_baseline=270,exact_set_checks=checks,status_counts=counts,scope="ordinary synthetic simultaneous path set union and intersection, certified inner/outer intervals and normalized geometric lengths; no probability, actual cost, sensing, device")

def exact_exclusive_coupled_path_sets():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    prior=read("scm-gate002-r312-next-anchor-lineage-bands.json","9e9725778a45129df22a6cd3d81c5f774bf299aa","exact_coupled_path_feasible_sets")
    sim=read("scm-gate002-r313-next-lineage-scope-bands.json","f8109d918f694726652fc13d77ae24262d57e401","exact_simultaneous_coupled_path_sets")
    def key(z):return json.dumps([z[k] for k in ("profile","mode","weight","p_band","B_band","allocation")],sort_keys=True)
    groups={};both={}
    for z in prior["rows"]:groups.setdefault(key(z),{})[z["direction"]]=z
    for z in sim["rows"]:both.setdefault(key(z),{})[z["operation"]]=z
    def contains(rs,x):return any((l<x or l==x and cl) and (x<r or x==r and cr) for l,r,cl,cr in rs)
    def combine(a,b,op):
        edges=sorted({x for l,r,cl,cr in a+b for x in (l,r)})
        out=[]
        def add(t):
            l,r,cl,cr=t
            if out and out[-1][1]==l and (out[-1][3] or cl):
                L,R,CL,CR=out[-1];out[-1]=(L,r,CL,cr)
            else:out.append(t)
        for j,x in enumerate(edges):
            if op(contains(a,x),contains(b,x)):add((x,x,True,True))
            if j+1<len(edges):
                y=edges[j+1];mid=(x+y)/2
                if op(contains(a,mid),contains(b,mid)):add((x,y,False,False))
        return out
    def convert(z,outer):
        out=[]
        for v in z["intervals"]:
            l=F(v["lower"][0 if outer else 1]);r=F(v["upper"][1 if outer else 0])
            if l<=r:out.append((l,r,True,True))
        return out
    def length(rs):return sum((r-l for l,r,cl,cr in rs),F(0))
    def serial(rs):return [[str(l),str(r),cl,cr] for l,r,cl,cr in rs]
    diff=lambda a,b:a and not b
    union=lambda a,b:a or b
    rows=[];counts={};checks=0;open_count=0
    for k,pair in groups.items():
        i,d=pair["increasing"],pair["decreasing"]
        BL,BH=map(F,i["B_band"]);C=(BL+BH)/2;span=BH-BL
        I0,I1,D0,D1=convert(i,False),convert(i,True),convert(d,False),convert(d,True)
        il,ih=combine(I0,D1,diff),combine(I1,D0,diff)
        dl,dh=combine(D0,I1,diff),combine(D1,I0,diff)
        sl,sh=combine(il,dl,union),combine(ih,dh,union)
        assert not any(r>C or r==C and cr for l,r,cl,cr in il)
        assert not any(l<C or l==C and cl for l,r,cl,cr in dl)
        assert length(sl)==length(il)+length(dl);checks+=3
        def ev(z,B):
            a,b,c=map(F,z["margin_coeff"])
            return a+b*B+c*B*B>=0
        for label,inner,outer,op in (("increasing_only",il,ih,diff),("decreasing_only",dl,dh,lambda a,b:b and not a),("symmetric_difference",sl,sh,lambda a,b:a!=b)):
            assert not combine(inner,outer,diff)
            lo,hi=length(inner)/span,length(outer)/span
            assert 0<=lo<=hi<=1;checks+=2
            for B in (BL,(BL+C)/2,C,(C+BH)/2,BH):
                v=op(ev(i,B),ev(d,B))
                assert not contains(inner,B) or v
                assert not v or contains(outer,B);checks+=1
            status="empty" if not outer else "isolated_only" if hi==0 and inner else "positive_length" if lo>0 else "boundary_uncertain"
            counts[label+"/"+status]=counts.get(label+"/"+status,0)+1
            open_count+=sum((not cl)+(not cr) for l,r,cl,cr in inner)
            rows.append(dict(profile=i["profile"],mode=i["mode"],weight=i["weight"],p_band=i["p_band"],B_band=i["B_band"],allocation=i["allocation"],operation=label,midpoint=str(C),inner_intervals=serial(inner),outer_intervals=serial(outer),status=status,fraction_lower=str(lo),fraction_upper=str(hi),fraction_exact=str(lo) if lo==hi else None))
        U,V=both[k]["union"],both[k]["intersection"]
        lo=max(F(0),F(U["fraction_lower"])-F(V["fraction_upper"]))
        hi=F(U["fraction_upper"])-F(V["fraction_lower"])
        assert lo<=length(sh)/span and length(sl)/span<=hi;checks+=1
    assert len(groups)==648 and len(rows)==1944 and checks==16200 and prior["held_zero_baseline"]==270
    return dict(rows=rows,paired_paths=len(groups),held_zero_baseline=270,exact_set_checks=checks,inner_open_endpoints=open_count,status_counts=counts,scope="ordinary synthetic exclusive path geometry, explicit open/closed endpoints and certified inner/outer lengths; no probability, actual cost, sensing, device")

def exact_coupled_path_overlap_ratios():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    sim=read("scm-gate002-r313-next-lineage-scope-bands.json","f8109d918f694726652fc13d77ae24262d57e401","exact_simultaneous_coupled_path_sets")
    exc=read("scm-gate002-r314-next-scope-anchor-bands.json","a6345a92f11a3729181a90a3da0fb57e4a0478aa","exact_exclusive_coupled_path_sets")
    def key(z):return json.dumps([z[k] for k in ("profile","mode","weight","p_band","B_band","allocation")],sort_keys=True)
    groups={}
    for z in sim["rows"]+exc["rows"]:groups.setdefault(key(z),{})[z["operation"]]=z
    def bracket(z):return F(z["fraction_lower"]),F(z["fraction_upper"])
    def ser(a):return list(map(str,a))
    rows=[];counts={};checks=0
    for g in groups.values():
        U,I,X=g["union"],g["intersection"],g["symmetric_difference"]
        ul,uh=bracket(U);il,ih=bracket(I);xl,xh=bracket(X)
        al,ah=bracket(g["increasing_only"]);bl,bh=bracket(g["decreasing_only"])
        assert max(ul,il+xl)<=min(uh,ih+xh)
        assert max(xl,al+bl)<=min(xh,ah+bh);checks+=2
        ident={k:U[k] for k in ("profile","mode","weight","p_band","B_band","allocation")}
        if ul==0:
            assert uh==0 and ih==xh==0
            status="zero_union_empty" if U["status"]=="empty" else "zero_union_isolated"
            counts[status]=counts.get(status,0)+1
            rows.append(dict(**ident,status=status,union_fraction=ser((ul,uh)),intersection_fraction=ser((il,ih)),exclusive_fraction=ser((xl,xh)),overlap=None,dissimilarity=None));continue
        ratio=(max(F(0),il/uh),min(F(1),ih/ul))
        complement=(max(F(0),1-xh/ul),min(F(1),1-xl/uh))
        parts=(il/(il+xh) if il+xh else F(0),ih/(ih+xl) if ih+xl else F(1))
        lo=max(ratio[0],complement[0],parts[0]);hi=min(ratio[1],complement[1],parts[1])
        assert 0<=lo<=hi<=1
        assert lo>=ratio[0] and hi<=ratio[1]
        assert lo>=complement[0] and hi<=complement[1]
        assert lo>=parts[0] and hi<=parts[1];checks+=4
        dlo,dhi=1-hi,1-lo
        assert lo+dhi==hi+dlo==1
        if il==ih==0:assert lo==hi==0
        if xl==xh==0:assert lo==hi==1
        status="exact_zero" if lo==hi==0 else "exact_one" if lo==hi==1 else "exact_interior" if lo==hi else "certified_bracket"
        counts[status]=counts.get(status,0)+1
        rows.append(dict(**ident,status=status,union_fraction=ser((ul,uh)),intersection_fraction=ser((il,ih)),exclusive_fraction=ser((xl,xh)),raw_ratio_bounds=ser(ratio),complement_ratio_bounds=ser(complement),partition_ratio_bounds=ser(parts),overlap=ser((lo,hi)),dissimilarity=ser((dlo,dhi)),exact_overlap=str(lo) if lo==hi else None))
    assert len(rows)==648 and checks==2784 and sim["held_zero_baseline"]==exc["held_zero_baseline"]==270
    assert sum(counts[k] for k in ("zero_union_empty","zero_union_isolated"))==276
    return dict(rows=rows,paired_paths=648,held_zero_baseline=270,exact_ratio_checks=checks,status_counts=counts,scope="ordinary synthetic overlap/dissimilarity of one-dimensional feasible sets by geometric length; undefined zero union denominator held; no probability, actual cost, sensing, device")

def exact_overlap_floor_threshold_classes():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r315-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="35efca960fe3a4e409656b656c23e0cdbd3cf5f0"
    prior=json.loads(raw)["exact_coupled_path_overlap_ratios"]
    floors=list(map(F,("1/64","1/16","1/4","1/2","1")))
    thresholds=list(map(F,("0","1/4","1/2","3/4","1")))
    rows=[];counts={};floor_counts={str(f):{} for f in floors};table={str(f):{str(t):{} for t in thresholds} for f in floors};checks=0;cells=0
    def bump(d,k):d[k]=d.get(k,0)+1
    def classify(l,h):return "pass" if l>=0 else "fail" if h<0 else "unresolved"
    for z in prior["rows"]:
        ident={k:z[k] for k in ("profile","mode","weight","p_band","B_band","allocation")}
        ul,uh=map(F,z["union_fraction"])
        if z["overlap"] is None:
            assert ul==uh==0;bump(counts,z["status"])
            rows.append(dict(**ident,status=z["status"],ratio=None,floor_classes=None,matrix=None));continue
        assert ul>0
        jl,jh=map(F,z["overlap"]);il,ih=map(F,z["intersection_fraction"]);xl,xh=map(F,z["exclusive_fraction"])
        tc=[];margin_classes=[]
        for t in thresholds:
            cls=classify(jl-t,jh-t)
            direct=classify(il-t*uh,ih-t*ul)
            comp=classify((1-t)*ul-xh,(1-t)*uh-xl)
            assert not ((direct=="pass" or comp=="pass") and cls=="fail")
            assert not ((direct=="fail" or comp=="fail") and cls=="pass")
            if ul==uh and il==ih:assert direct==cls
            if ul==uh and xl==xh:assert comp==cls
            tc.append(cls);margin_classes.append([direct,comp]);checks+=2
        fc=[];matrix=[]
        for f in floors:
            fs=classify(ul-f,uh-f)
            fs={"pass":"floor_met","fail":"floor_below","unresolved":"floor_unresolved"}[fs]
            fc.append(fs);bump(floor_counts[str(f)],fs)
            r=[]
            for t,cls in zip(thresholds,tc):
                v=cls if fs=="floor_met" else fs
                r.append(v);bump(counts,v);bump(table[str(f)][str(t)],v);cells+=1
            matrix.append(r)
        for x,y in zip(fc,fc[1:]):
            assert not (x=="floor_below" and y=="floor_met")
        for x,y in zip(tc,tc[1:]):
            assert not (x=="fail" and y=="pass")
        rows.append(dict(**ident,status="positive_union",union_fraction=z["union_fraction"],ratio=z["overlap"],floor_classes=fc,threshold_classes=tc,independent_margin_classes=margin_classes,matrix=matrix))
    assert len(rows)==648 and cells==9300 and checks==3720 and prior["held_zero_baseline"]==270
    return dict(rows=rows,floors=list(map(str,floors)),thresholds=list(map(str,thresholds)),positive_cells=cells,held_zero_baseline=270,independent_margin_checks=checks,status_counts=counts,floor_counts=floor_counts,cell_counts=table,scope="ordinary synthetic denominator floor and inclusive overlap threshold classes, zero denominator held, geometric only; no actual cost, probability, sensing, device")

def exact_overlap_joint_breakpoint_frontiers():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    prior=read("scm-gate002-r315-next-anchor-lineage-bands.json","35efca960fe3a4e409656b656c23e0cdbd3cf5f0","exact_coupled_path_overlap_ratios")
    grid=read("scm-gate002-r316-next-lineage-scope-bands.json","95f5fff872f97be2cbd585a98011cf20a7396fe4","exact_overlap_floor_threshold_classes")
    positive=[z for z in prior["rows"] if z["overlap"] is not None]
    pairs=[[(F(z["union_fraction"][i]),F(z["overlap"][i])) for z in positive] for i in (0,1)]
    assert len(positive)==372 and all(a<=b and c<=d for (a,c),(b,d) in zip(*pairs))
    profiles={};checks=0
    for label,ps in zip(("guaranteed_lower","outer_possible_upper"),pairs):
        floors=sorted({f for f,t in ps},reverse=True)
        ts=sorted({t for f,t in ps},reverse=True);tid={t:i for i,t in enumerate(ts)}
        fronts=[[] for _ in ps];best=[None]*len(ps);floor_counts=[];dominated=0;admitted=0
        for fi,f in enumerate(floors):
            ratings=sorted([t for u,t in ps if u>=f],reverse=True)
            floor_counts.append(len(ratings))
            for j,t in enumerate(ratings):
                admitted+=1
                if best[j] is None or t>best[j]:
                    support=sum(v>=t for v in ratings)
                    assert support>=j+1
                    if fronts[j]:
                        assert fi>fronts[j][-1][0] and tid[t]<fronts[j][-1][1]
                    fronts[j].append([fi,tid[t],support]);best[j]=t
                else:
                    assert fronts[j] and fronts[j][-1][0]<fi and best[j]>=t;dominated+=1
                checks+=1
        assert all(row for row in fronts)
        points=sum(map(len,fronts));assert points+dominated==admitted
        profiles[label]=dict(floors=list(map(str,floors)),thresholds=list(map(str,ts)),floor_eligible_counts=floor_counts,frontiers=[dict(target=k+1,points=row) for k,row in enumerate(fronts)],point_count=points,dominated_at_lower_floor=dominated,admitted_floor_target_cases=admitted)
    lower=profiles["guaranteed_lower"]
    cross=0
    for row in lower["frontiers"]:
        for fi,ti,support in row["points"]:
            f,t=F(lower["floors"][fi]),F(lower["thresholds"][ti])
            assert sum(u>=f and v>=t for u,v in pairs[1])>=support>=row["target"];cross+=1
    prior_checks=0
    for f in map(F,grid["floors"]):
        for t in map(F,grid["thresholds"]):
            lo=sum(u>=f and v>=t for u,v in pairs[0]);hi=sum(u>=f and v>=t for u,v in pairs[1])
            cell=grid["cell_counts"][str(f)][str(t)]
            assert lo==hi==cell.get("pass",0);prior_checks+=2
    assert len(positive)==372 and prior_checks==50 and prior["held_zero_baseline"]==270
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,profiles=profiles,dominance_checks=checks,cross_envelope_checks=cross,prior_grid_checks=prior_checks,scope="ordinary synthetic inclusive joint floor/overlap threshold breakpoint frontiers for each target 1..372, ordinal bound envelopes; outer possible counts are upper certificates only, no probability, real cost, sensing or device")

def exact_overlap_frontier_scalarization():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    prior=read("scm-gate002-r315-next-anchor-lineage-bands.json","35efca960fe3a4e409656b656c23e0cdbd3cf5f0","exact_coupled_path_overlap_ratios")
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    positive=[z for z in prior["rows"] if z["overlap"] is not None]
    weights=list(map(F,("0","1/16","1/8","1/4","1/3","1/2","2/3","3/4","7/8","15/16","1")))
    profiles={};checks=0;evals=0
    for index,label in enumerate(("guaranteed_lower","outer_possible_upper")):
        ps=[(F(z["union_fraction"][index]),F(z["overlap"][index])) for z in positive]
        p=front["profiles"][label];fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]))
        alternative=[[None]*len(ps) for _ in weights]
        for t in ts:
            eligible=sorted([u for u,v in ps if v>=t],reverse=True)
            for wi,a in enumerate(weights):
                for j,f in enumerate(eligible):
                    v=a*f+(1-a)*t;evals+=1
                    old=alternative[wi][j]
                    if old is None or v>old:alternative[wi][j]=v
        rows=[];ties=0;examined=0;supported=0;unsupported=0
        for j,row in enumerate(p["frontiers"]):
            pts=[(fs[fi],ts[ti],support) for fi,ti,support in row["points"]]
            out=[];selected=set()
            for wi,a in enumerate(weights):
                values=[a*f+(1-a)*t for f,t,_ in pts];examined+=len(values)
                best=max(values);ix=[i for i,v in enumerate(values) if v==best]
                assert best==alternative[wi][j];checks+=1
                selected.update(ix);ties+=int(len(ix)>1)
                out.append(dict(score=str(best),optimal_indices=ix))
            assert out[0]["optimal_indices"]==[len(pts)-1] and out[-1]["optimal_indices"]==[0]
            supported+=len(selected);unsupported+=len(pts)-len(selected)
            rows.append(dict(target=j+1,results=out,selected_point_indices=sorted(selected)))
        assert len(rows)==372 and supported+unsupported==p["point_count"]
        profiles[label]=dict(rows=rows,tied_cells=ties,point_evaluations=examined,selected_on_weight_grid=supported,not_selected_on_weight_grid=unsupported)
    cross=0;strict=0;changed=0
    lo,hi=(profiles[k]["rows"] for k in ("guaranteed_lower","outer_possible_upper"))
    for a,b in zip(lo,hi):
        for x,y in zip(a["results"],b["results"]):
            assert F(x["score"])<=F(y["score"]);cross+=1
            strict+=int(F(x["score"])<F(y["score"]))
            changed+=int(x["optimal_indices"]!=y["optimal_indices"])
    assert checks==8184 and cross==4092 and len(positive)==372
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,weights=list(map(str,weights)),profiles=profiles,independent_score_checks=checks,independent_alternative_evaluations=evals,cross_envelope_checks=cross,strict_outer_score_cells=strict,changed_optimal_index_cells=changed,scope="ordinary synthetic rational convex scalarization of inclusive overlap/floor thresholds across all target frontiers; finite declared weight grid only, outer upper not joint feasibility, no probability, actual cost, sensing or device")

def exact_overlap_continuous_weight_support():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    prior=read("scm-gate002-r318-next-anchor-lineage-bands.json","ef20c28641318ce770cf6b922c0995ebe2824315","exact_overlap_frontier_scalarization")
    weights=list(map(F,prior["weights"]))
    profiles={};pairs=0;checks=0;grid_checks=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]))
        rows=[];counts={};boundary_ties=0;max_tie=0
        for row,old in zip(p["frontiers"],prior["profiles"][label]["rows"]):
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,support in row["points"]]
            spans=[];selected=set(old["selected_point_indices"])
            for i,(a,b) in enumerate(lines):
                lo,hi=F(0),F(1);valid=True
                for j,(c,d) in enumerate(lines):
                    if i==j:continue
                    z=b-d;k=c-a;pairs+=1
                    if z>0:lo=max(lo,k/z)
                    elif z<0:hi=min(hi,k/z)
                    elif k>0:valid=False
                if not valid or lo>hi:
                    assert i not in selected
                    status="never_supported";bounds=None
                else:
                    assert 0<=lo<=hi<=1
                    bounds=[str(lo),str(hi)]
                    status=("singleton" if lo==hi else "interval")+("_grid_selected" if i in selected else "_grid_missed")
                counts[status]=counts.get(status,0)+1
                spans.append(dict(index=i,status=status,bounds=bounds))
            def active(x):return [z["index"] for z in spans if z["bounds"] is not None and F(z["bounds"][0])<=x<=F(z["bounds"][1])]
            def best(x):
                vals=[a+b*x for a,b in lines];v=max(vals)
                return [i for i,t in enumerate(vals) if t==v]
            edges=sorted({F(0),F(1)}|{F(y) for z in spans if z["bounds"] is not None for y in z["bounds"]})
            for x in edges:
                a=active(x);assert a==best(x) and a
                boundary_ties+=int(len(a)>1);max_tie=max(max_tie,len(a));checks+=1
            for l,r in zip(edges,edges[1:]):
                x=(l+r)/2;a=active(x)
                assert a==best(x) and len(a)==1;checks+=1
            for x,v in zip(weights,old["results"]):
                assert active(x)==v["optimal_indices"];grid_checks+=1
            rows.append(dict(target=row["target"],support=spans,boundaries=list(map(str,edges))))
        assert len(rows)==372 and sum(counts.values())==p["point_count"]
        profiles[label]=dict(rows=rows,status_counts=counts,boundary_ties=boundary_ties,max_tie=max_tie)
    lo,hi=(profiles[k]["rows"] for k in ("guaranteed_lower","outer_possible_upper"))
    changed_status=0;changed_bounds=0
    for a,b in zip(lo,hi):
        assert len(a["support"])==len(b["support"])
        for x,y in zip(a["support"],b["support"]):
            changed_status+=int(x["status"]!=y["status"])
            changed_bounds+=int(x["bounds"]!=y["bounds"])
    assert grid_checks==8184
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,profiles=profiles,pair_inequalities=pairs,direct_boundary_midpoint_checks=checks,prior_grid_checks=grid_checks,changed_support_status=changed_status,changed_support_bounds=changed_bounds,scope="ordinary synthetic continuous rational weight support on 0..1 for joint overlap floor frontier; grid-unselected distinct from never-supported, no probability, actual cost, sensing or device")

def exact_overlap_finite_grid_regret():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from math import ceil
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    grid=read("scm-gate002-r318-next-anchor-lineage-bands.json","ef20c28641318ce770cf6b922c0995ebe2824315","exact_overlap_frontier_scalarization")
    support=read("scm-gate002-r319-next-lineage-scope-bands.json","f8805544f8246e376a96fcbda964a43d3e5c78e7","exact_overlap_continuous_weight_support")
    weights=list(map(F,grid["weights"]))
    midpoints=[(a+b)/2 for a,b in zip(weights,weights[1:])]
    radius=max(b-a for a,b in zip(weights,weights[1:]))/2
    assert radius==F(1,12)
    profiles={};checks=0;crossings=0;segments=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]));rows=[]
        positive_restricted=positive_nearest=unattained=0
        for row,z,sp in zip(p["frontiers"],grid["profiles"][label]["rows"],support["profiles"][label]["rows"]):
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,_ in row["points"]]
            selected=z["selected_point_indices"]
            def ev(i,x):a,b=lines[i];return a+b*x
            def opt(x):return max(ev(i,x) for i in range(len(lines)))
            def restr(x):return max(ev(i,x) for i in selected)
            def policy(x):return min(range(len(weights)),key=lambda i:(abs(weights[i]-x),weights[i]))
            def pick(w):return min(z["results"][w]["optimal_indices"])
            full_edges=set(map(F,sp["boundaries"]))
            cross=set()
            for a,i in enumerate(selected):
                for j in selected[a+1:]:
                    ai,bi=lines[i];aj,bj=lines[j]
                    if bi!=bj:
                        x=(aj-ai)/(bi-bj)
                        if 0<x<1:cross.add(x)
            crossings+=len(cross)
            r_edges=sorted(full_edges|cross)
            r_values=[opt(x)-restr(x) for x in r_edges]
            assert all(v>=0 for v in r_values)
            r_max=max(r_values);r_witness=r_edges[r_values.index(r_max)];r_int=F(0)
            for a,b,va,vb in zip(r_edges,r_edges[1:],r_values,r_values[1:]):
                x=(a+b)/2;vm=opt(x)-restr(x)
                assert vm==(va+vb)/2;checks+=1;segments+=1
                r_int+=(b-a)*(va+vb)/2
            n_edges=sorted(full_edges|set(midpoints));n_int=F(0);limits=[];actual=[]
            slopes=[b for a,b in lines];span=max(slopes)-min(slopes)
            bound=span*radius
            for x in n_edges:
                i=policy(x);gap=opt(x)-ev(pick(i),x);actual.append((x,gap))
                assert 0<=gap<=span*abs(x-weights[i]);checks+=1
            for a,b in zip(n_edges,n_edges[1:]):
                x=(a+b)/2;wi=policy(x);i=pick(wi)
                va,vb=opt(a)-ev(i,a),opt(b)-ev(i,b);vm=opt(x)-ev(i,x)
                assert vm==(va+vb)/2
                assert all(0<=v<=span*abs(t-weights[wi]) for t,v in ((a,va),(b,vb),(x,vm)))
                assert all(opt(t)-restr(t)<=v for t,v in ((a,va),(b,vb),(x,vm)))
                n_int+=(b-a)*(va+vb)/2;limits.extend([(a,va),(b,vb)]);actual.append((x,vm));checks+=3;segments+=1
            n_sup=max(v for x,v in limits+actual)
            att=[x for x,v in actual if v==n_sup]
            witness=min(att) if att else None
            lim=min(x for x,v in limits+actual if v==n_sup)
            assert 0<=r_max<=n_sup<=bound and 0<=r_int<=n_int
            assert all(opt(x)==restr(x) for x in weights)
            positive_restricted+=int(r_max>0);positive_nearest+=int(n_sup>0);unattained+=int(witness is None)
            N=max(1,ceil(span/(2*F(1,100))))
            assert span/(2*N)<=F(1,100)
            rows.append(dict(target=row["target"],restricted_maximum=str(r_max),restricted_witness=str(r_witness),restricted_integral=str(r_int),restricted_segments=len(r_edges)-1,nearest_supremum=str(n_sup),nearest_attained=witness is not None,nearest_witness=str(witness) if witness is not None else None,nearest_limit_at=str(lim),nearest_integral=str(n_int),nearest_segments=len(n_edges)-1,slope_span=str(span),nearest_bound=str(bound),uniform_grid_N_sufficient_for_1_100=N))
        assert len(rows)==372
        profiles[label]=dict(rows=rows,positive_restricted=positive_restricted,positive_nearest=positive_nearest,unattained_nearest_suprema=unattained,max_restricted=str(max(F(x["restricted_maximum"]) for x in rows)),max_nearest=str(max(F(x["nearest_supremum"]) for x in rows)),max_uniform_N=max(x["uniform_grid_N_sufficient_for_1_100"] for x in rows))
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,weights=list(map(str,weights)),grid_radius=str(radius),profiles=profiles,piecewise_checks=checks,candidate_restricted_crossings=crossings,affine_segments=segments,scope="ordinary synthetic formal score regret: adaptive restricted envelope versus nearest-grid preselected policy (tie lower grid weight and smallest point index), exact affine pieces and integrals, not real cost/probability/sensing/device")

def exact_overlap_uniform_grid_minima():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from math import ceil
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    prior=read("scm-gate002-r320-next-scope-anchor-bands.json","6667409aa881530085bd2537f0baa74994c4f439","exact_overlap_finite_grid_regret")
    eps=list(map(F,("1/20","1/40","1/50","1/100")))
    profiles={};evaluations=0;midpoint_checks=0;queries=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]));rows=[]
        for row,old in zip(p["frontiers"],prior["profiles"][label]["rows"]):
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,_ in row["points"]]
            def ev(i,x):a,b=lines[i];return a+b*x
            slopes=[b for a,b in lines];span=max(slopes)-min(slopes)
            assert span==F(old["slope_span"])
            sufficient=[max(1,ceil(span/(2*e))) for e in eps]
            assert sufficient[-1]==old["uniform_grid_N_sufficient_for_1_100"]
            tests=[]
            for N in range(1,max(sufficient)+1):
                choices=[]
                for j in range(N+1):
                    x=F(j,N);values=[ev(i,x) for i in range(len(lines))]
                    choices.append(values.index(max(values)));evaluations+=len(values)
                vmax=F(0);witness=(F(0),"endpoint");attained=True
                for j in range(N):
                    x=F(2*j+1,2*N);best=max(ev(i,x) for i in range(len(lines)));evaluations+=len(lines)
                    a,b=best-ev(choices[j],x),best-ev(choices[j+1],x)
                    assert 0<=a<=span/(2*N) and 0<=b<=span/(2*N);midpoint_checks+=2
                    for v,side in ((a,"lower_grid_actual"),(b,"upper_grid_limit")):
                        if v>vmax:vmax=v;witness=(x,side);attained=side=="lower_grid_actual"
                        elif v==vmax and side=="lower_grid_actual":
                            if not attained:witness=(x,side)
                            attained=True
                tests.append(dict(N=N,supremum=str(vmax),witness=str(witness[0]),side=witness[1],attained=attained))
            minima=[]
            for e,S in zip(eps,sufficient):
                eligible=[v for v in tests if F(v["supremum"])<=e]
                v=eligible[0];n=v["N"]
                assert n<=S and F(tests[S-1]["supremum"])<=e
                assert all(F(x["supremum"])>e for x in tests[:n-1]);queries+=1
                minima.append(dict(epsilon=str(e),minimum_N=n,sufficient_N=S,regret=v["supremum"],failed_earlier_N=n-1,attained=v["attained"]))
            rows.append(dict(target=row["target"],slope_span=str(span),tests=tests,minima=minima))
        summaries=[]
        for j,e in enumerate(eps):
            maxS=max(r["minima"][j]["sufficient_N"] for r in rows)
            scan=[]
            for N in range(1,maxS+1):
                failures=[];analytic=0
                for r in rows:
                    if N<=len(r["tests"]):
                        if F(r["tests"][N-1]["supremum"])>e:failures.append(r["target"])
                    else:
                        assert F(r["slope_span"])/(2*N)<=e;analytic+=1
                scan.append(dict(N=N,failed_targets=len(failures),failure_example=failures[0] if failures else None,analytic_passes=analytic))
            globalN=next(x["N"] for x in scan if not x["failed_targets"])
            summaries.append(dict(epsilon=str(e),common_minimum_N=globalN,common_sufficient_N=maxS,max_individual_minimum=max(r["minima"][j]["minimum_N"] for r in rows),strict_individual_savings=sum(r["minima"][j]["minimum_N"]<r["minima"][j]["sufficient_N"] for r in rows),scan=scan))
        assert len(rows)==372
        for r in rows:r["tests"]=[[x[f] for f in ("N","supremum","witness","side","attained")] for x in r["tests"]]
        profiles[label]=dict(rows=rows,summary=summaries,test_fields=["N","supremum","witness","side","attained"])
    assert queries==2976
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,epsilons=list(map(str,eps)),profiles=profiles,minimum_queries=queries,score_evaluations=evaluations,midpoint_gap_checks=midpoint_checks,scope="ordinary synthetic exact minimum uniform nearest-grid denominator (first passing N, not assumed monotone), common and individual thresholds vs analytic sufficient slope-span bounds; formal score only, no probability, actual cost, sensing or device")

def exact_eventual_uniform_grid_thresholds():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r321-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="f2c9d1da399d7cfa4878f941d94171e1003e7a9d"
    prior=json.loads(raw)["exact_overlap_uniform_grid_minima"]
    eps=list(map(F,prior["epsilons"]))
    profiles={};query=0;finite_checks=0;common_checks=0;analytic_checks=0
    for label,p in prior["profiles"].items():
        rows=[]
        assert p["test_fields"]==["N","supremum","witness","side","attained"]
        for r in p["rows"]:
            span=F(r["slope_span"]);tests=r["tests"];minima=[]
            for e,old in zip(eps,r["minima"]):
                S=old["sufficient_N"]
                assert span/(2*S)<=e
                bad=[n for n,g,x,side,att in tests[:S] if F(g)>e]
                good=[n for n,g,x,side,att in tests[:S] if F(g)<=e]
                assert good and good[0]==old["minimum_N"] and S in good
                E=max(bad,default=0)+1;assert E<=S and all(n in good for n in range(E,S+1))
                earlier=[n for n in good if n<E]
                later_bad=[n for n in bad if n>good[0]]
                if bad:
                    last=tests[E-2];assert last[0]==E-1 and F(last[1])>e
                else:last=None
                minima.append(dict(epsilon=str(e),first_N=good[0],eventual_N=E,sufficient_N=S,earlier_passes=earlier,failures_after_first=later_bad,last_failure=last))
                query+=1;finite_checks+=S
            rows.append(dict(target=r["target"],slope_span=r["slope_span"],thresholds=minima))
        summaries=[]
        for j,e in enumerate(eps):
            S=max(r["thresholds"][j]["sufficient_N"] for r in rows)
            scan=[]
            for N in range(1,S+1):
                fail=[];analytic=0;known=[]
                for r in p["rows"]:
                    if N<=len(r["tests"]):
                        test=r["tests"][N-1];assert test[0]==N
                        if F(test[1])>e:fail.append(r["target"]);known.append((F(test[1]),r["target"],test))
                    else:
                        assert F(r["slope_span"])/(2*N)<=e;analytic+=1;analytic_checks+=1
                    common_checks+=1
                old=p["summary"][j]["scan"][N-1]
                assert len(fail)==old["failed_targets"] and (fail[0] if fail else None)==old["failure_example"] and analytic==old["analytic_passes"]
                peak=max((x[0] for x in known),default=None)
                witness=next((x for x in known if x[0]==peak),None)
                scan.append(dict(N=N,failed_targets=len(fail),analytic_passes=analytic,max_failed_regret=str(peak) if peak is not None else None,witness_target=witness[1] if witness else None,witness_test=witness[2] if witness else None))
            successes=[x["N"] for x in scan if not x["failed_targets"]]
            failures=[x["N"] for x in scan if x["failed_targets"]]
            first=min(successes);E=max(failures,default=0)+1
            assert E==max(r["thresholds"][j]["eventual_N"] for r in rows)
            assert first==p["summary"][j]["common_minimum_N"] and all(n in successes for n in range(E,S+1))
            assert all(F(r["slope_span"])/(2*S)<=e for r in rows)
            summaries.append(dict(epsilon=str(e),common_first_N=first,common_eventual_N=E,common_sufficient_N=S,max_individual_first=max(r["thresholds"][j]["first_N"] for r in rows),max_individual_eventual=max(r["thresholds"][j]["eventual_N"] for r in rows),nonmonotone_individuals=sum(r["thresholds"][j]["first_N"]<r["thresholds"][j]["eventual_N"] for r in rows),earlier_common_passes=[n for n in successes if n<E],failures_after_first=[n for n in failures if n>first],last_common_failure=scan[E-2] if E>1 else None,scan=scan))
        profiles[label]=dict(rows=rows,summary=summaries)
    assert query==2976
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,epsilons=prior["epsilons"],profiles=profiles,individual_eventual_queries=query,individual_finite_checks=finite_checks,common_finite_checks=common_checks,common_analytic_pass_checks=analytic_checks,scope="ordinary synthetic eventual uniform-grid pass threshold with every finite exception and analytic sufficient tail; formal score only, no probability, actual cost, sensing or device")

def exact_nonuniform_candidate_grid_minimax():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    grid=read("scm-gate002-r318-next-anchor-lineage-bands.json","ef20c28641318ce770cf6b922c0995ebe2824315","exact_overlap_frontier_scalarization")
    prev=read("scm-gate002-r322-next-lineage-scope-bands.json","ce1895a5af5bf1669883841e228f5cf60bc066f4","exact_eventual_uniform_grid_thresholds")
    nodes=sorted({F(i,32) for i in range(33)}|set(map(F,grid["weights"])))
    N=len(nodes);assert N==35
    edges=[(i,j,(nodes[i]+nodes[j])/2) for i in range(N) for j in range(i+1,N)]
    mids=sorted({m for i,j,m in edges})
    costs={};checks=0;score_evals=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]))
        agg=[(F(0),None,None) for e in edges]
        for row in p["frontiers"]:
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,_ in row["points"]]
            def ev(k,x):a,b=lines[k];return a+b*x
            choices=[]
            for x in nodes:
                vals=[ev(k,x) for k in range(len(lines))]
                choices.append(vals.index(max(vals)));score_evals+=len(vals)
            best={}
            for x in mids:
                best[x]=max(ev(k,x) for k in range(len(lines)));score_evals+=len(lines)
            span=max(b for a,b in lines)-min(b for a,b in lines)
            for ei,(i,j,x) in enumerate(edges):
                a,b=best[x]-ev(choices[i],x),best[x]-ev(choices[j],x)
                assert 0<=a<=span*(nodes[j]-nodes[i])/2 and 0<=b<=span*(nodes[j]-nodes[i])/2
                checks+=2
                v=max(a,b);side="lower_grid_actual" if a>=b else "upper_grid_limit"
                if agg[ei][1] is None or v>agg[ei][0]:agg[ei]=(v,row["target"],side)
        costs[label]=agg
    lo,hi=(costs[k] for k in ("guaranteed_lower","outer_possible_upper"))
    costs["combined_both_envelopes"]=[(max(a[0],b[0]),a[1] if a[0]>=b[0] else b[1],a[2] if a[0]>=b[0] else b[2]) for a,b in zip(lo,hi)]
    eps=list(map(F,prev["epsilons"]));graphs={};transitions=0
    for label,agg in costs.items():
        E={(i,j):v for (i,j,x),(v,target,side) in zip(edges,agg)}
        # Exact k-edge bottleneck DP; witness ties deterministic on predecessor path.
        states={(0,0):(F(0),[0])};bottleneck=[]
        for k in range(1,N):
            for j in range(k,N):
                options=[]
                for i in range(k-1,j):
                    if (k-1,i) not in states:continue
                    c,path=states[k-1,i];options.append((max(c,E[i,j]),path+[j]));transitions+=1
                if options:states[k,j]=min(options,key=lambda x:(x[0],x[1]))
            v,path=states[k,N-1];assert len(path)==k+1 and max(E[a,b] for a,b in zip(path,path[1:]))==v
            bottleneck.append(dict(edges=k,bottleneck=str(v),path=path))
        answers=[]
        for e in eps:
            shortest={0:[0]}
            for j in range(1,N):
                options=[shortest[i]+[j] for i in range(j) if i in shortest and E[i,j]<=e]
                if options:shortest[j]=min(options,key=lambda x:(len(x),x))
            path=shortest[N-1];k=len(path)-1;worst=max(E[a,b] for a,b in zip(path,path[1:]))
            assert k==next(r["edges"] for r in bottleneck if F(r["bottleneck"])<=e)
            assert worst<=e and all(F(r["bottleneck"])>e for r in bottleneck[:k-1])
            answers.append(dict(epsilon=str(e),minimum_edges=k,path=path,threshold_path_bottleneck=str(worst),optimal_fixed_k_bottleneck=bottleneck[k-1]["bottleneck"],fixed_k_path=bottleneck[k-1]["path"]))
        graphs[label]=dict(edge_costs=[dict(i=i,j=j,midpoint=str(x),cost=str(v),witness_target=target,witness_side=side) for (i,j,x),(v,target,side) in zip(edges,agg)],exact_k_bottleneck=bottleneck,threshold_shortest_paths=answers)
    assert checks==2*372*2*len(edges)
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,candidate_nodes=list(map(str,nodes)),edge_count=len(edges),distinct_midpoints=len(mids),target_midpoint_side_checks=checks,score_evaluations=score_evals,dp_transitions=transitions,graphs=graphs,scope="ordinary synthetic finite rational nonuniform grid candidate graph; exact nearest-grid midpoint edge supremum and DAG shortest path/bottleneck certificates; candidate-restricted only, no real cost, probability, sensing or device")

def exact_nested_candidate_grid_densification():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    grid=read("scm-gate002-r318-next-anchor-lineage-bands.json","ef20c28641318ce770cf6b922c0995ebe2824315","exact_overlap_frontier_scalarization")
    prev=read("scm-gate002-r322-next-lineage-scope-bands.json","ce1895a5af5bf1669883841e228f5cf60bc066f4","exact_eventual_uniform_grid_thresholds")
    old=read("scm-gate002-r323-next-scope-anchor-bands.json","410fceeefd4e675a8120c774b625fbc21471d054","exact_nonuniform_candidate_grid_minimax")
    old_nodes=list(map(F,old["candidate_nodes"]))
    nodes=sorted({F(i,64) for i in range(65)}|set(old_nodes))
    remap=[nodes.index(x) for x in old_nodes];old_edge_checks=0;old_bottleneck_checks=0
    N=len(nodes);assert N==67 and len(remap)==35
    edges=[(i,j,(nodes[i]+nodes[j])/2) for i in range(N) for j in range(i+1,N)]
    mids=sorted({m for i,j,m in edges})
    costs={};checks=0;score_evals=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]))
        agg=[(F(0),None,None) for e in edges]
        for row in p["frontiers"]:
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,_ in row["points"]]
            def ev(k,x):a,b=lines[k];return a+b*x
            choices=[]
            for x in nodes:
                vals=[ev(k,x) for k in range(len(lines))]
                choices.append(vals.index(max(vals)));score_evals+=len(vals)
            best={}
            for x in mids:
                best[x]=max(ev(k,x) for k in range(len(lines)));score_evals+=len(lines)
            span=max(b for a,b in lines)-min(b for a,b in lines)
            for ei,(i,j,x) in enumerate(edges):
                a,b=best[x]-ev(choices[i],x),best[x]-ev(choices[j],x)
                assert 0<=a<=span*(nodes[j]-nodes[i])/2 and 0<=b<=span*(nodes[j]-nodes[i])/2
                checks+=2
                v=max(a,b);side="lower_grid_actual" if a>=b else "upper_grid_limit"
                if agg[ei][1] is None or v>agg[ei][0]:agg[ei]=(v,row["target"],side)
        costs[label]=agg
    lo,hi=(costs[k] for k in ("guaranteed_lower","outer_possible_upper"))
    costs["combined_both_envelopes"]=[(max(a[0],b[0]),a[1] if a[0]>=b[0] else b[1],a[2] if a[0]>=b[0] else b[2]) for a,b in zip(lo,hi)]
    eps=list(map(F,prev["epsilons"]));graphs={};transitions=0
    for label,agg in costs.items():
        E={(i,j):v for (i,j,x),(v,target,side) in zip(edges,agg)}
        old_graph=old["graphs"][label]
        for e in old_graph["edge_costs"]:
            assert E[remap[e["i"]],remap[e["j"]]]==F(e["cost"]);old_edge_checks+=1
        # Exact k-edge bottleneck DP; witness ties deterministic on predecessor path.
        states={(0,0):(F(0),[0])};bottleneck=[]
        for k in range(1,N):
            for j in range(k,N):
                options=[]
                for i in range(k-1,j):
                    if (k-1,i) not in states:continue
                    c,path=states[k-1,i];options.append((max(c,E[i,j]),path+[j]));transitions+=1
                if options:states[k,j]=min(options,key=lambda x:(x[0],x[1]))
            v,path=states[k,N-1];assert len(path)==k+1 and max(E[a,b] for a,b in zip(path,path[1:]))==v
            bottleneck.append(dict(edges=k,bottleneck=str(v),path=path))
        improvements=[]
        for pre,new in zip(old_graph["exact_k_bottleneck"],bottleneck):
            assert F(new["bottleneck"])<=F(pre["bottleneck"]);old_bottleneck_checks+=1
            if F(new["bottleneck"])<F(pre["bottleneck"]):improvements.append(new["edges"])
        answers=[]
        for e in eps:
            shortest={0:[0]}
            for j in range(1,N):
                options=[shortest[i]+[j] for i in range(j) if i in shortest and E[i,j]<=e]
                if options:shortest[j]=min(options,key=lambda x:(len(x),x))
            path=shortest[N-1];k=len(path)-1;worst=max(E[a,b] for a,b in zip(path,path[1:]))
            assert k==next(r["edges"] for r in bottleneck if F(r["bottleneck"])<=e)
            assert worst<=e and all(F(r["bottleneck"])>e for r in bottleneck[:k-1])
            old_k=next(r["minimum_edges"] for r in old_graph["threshold_shortest_paths"] if F(r["epsilon"])==e)
            assert k<=old_k
            answers.append(dict(epsilon=str(e),minimum_edges=k,prior_minimum_edges=old_k,edge_savings=old_k-k,path=path,threshold_path_bottleneck=str(worst),optimal_fixed_k_bottleneck=bottleneck[k-1]["bottleneck"],fixed_k_path=bottleneck[k-1]["path"]))
        graphs[label]=dict(edge_costs=[dict(i=i,j=j,midpoint=str(x),cost=str(v),witness_target=target,witness_side=side) for (i,j,x),(v,target,side) in zip(edges,agg)],exact_k_bottleneck=bottleneck,threshold_shortest_paths=answers,strict_prior_fixed_k_improvements=improvements)
    assert checks==2*372*2*len(edges) and old_edge_checks==1785 and old_bottleneck_checks==102
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,candidate_nodes=list(map(str,nodes)),old_node_remap=remap,old_edge_checks=old_edge_checks,old_bottleneck_checks=old_bottleneck_checks,edge_count=len(edges),distinct_midpoints=len(mids),target_midpoint_side_checks=checks,score_evaluations=score_evals,dp_transitions=transitions,graphs=graphs,scope="ordinary synthetic nested rational nonuniform grid candidate graph (i/64 plus preserved prior nodes); exact nearest-grid midpoint edge supremum and DAG shortest path/bottleneck certificates; candidate-restricted only, no real cost, probability, sensing or device")

def exact_targeted_candidate_grid_refinement():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    front=read("scm-gate002-r317-next-scope-anchor-bands.json","b3f0f15513d95e164beee02061f20a55c2f69c33","exact_overlap_joint_breakpoint_frontiers")
    grid=read("scm-gate002-r318-next-anchor-lineage-bands.json","ef20c28641318ce770cf6b922c0995ebe2824315","exact_overlap_frontier_scalarization")
    prev=read("scm-gate002-r322-next-lineage-scope-bands.json","ce1895a5af5bf1669883841e228f5cf60bc066f4","exact_eventual_uniform_grid_thresholds")
    old=read("scm-gate002-r324-next-anchor-lineage-bands.json","1701c0024f1ede8ad85db21232cb06bacf969ce9","exact_nested_candidate_grid_densification")
    old_nodes=list(map(F,old["candidate_nodes"]))
    combined=old["graphs"]["combined_both_envelopes"]
    old_edges={(x["i"],x["j"]):x for x in combined["edge_costs"]}
    gaps=set();refinement_witnesses=[]
    for p in combined["threshold_shortest_paths"]:
        path=p["fixed_k_path"];peak=F(p["optimal_fixed_k_bottleneck"])
        for i,j in zip(path,path[1:]):
            e=old_edges[i,j]
            if F(e["cost"])!=peak:continue
            x=(old_nodes[i]+old_nodes[j])/2;assert x==F(e["midpoint"])
            near=[(a,b) for a,b in zip(old_nodes,old_nodes[1:]) if a<=x<=b]
            assert 1<=len(near)<=2
            gaps.update(near)
            refinement_witnesses.append(dict(epsilon=p["epsilon"],edge=[i,j],midpoint=str(x),target=e["witness_target"],side=e["witness_side"],adjacent_gaps=[[str(a),str(b)] for a,b in near]))
    added=sorted({(a+b)/2 for a,b in gaps}-set(old_nodes));assert len(added)==7
    nodes=sorted(set(old_nodes)|set(added))
    remap=[nodes.index(x) for x in old_nodes];old_edge_checks=0;old_bottleneck_checks=0
    N=len(nodes);assert N==74 and len(remap)==67
    edges=[(i,j,(nodes[i]+nodes[j])/2) for i in range(N) for j in range(i+1,N)]
    mids=sorted({m for i,j,m in edges})
    costs={};checks=0;score_evals=0
    for label,p in front["profiles"].items():
        fs=list(map(F,p["floors"]));ts=list(map(F,p["thresholds"]))
        agg=[(F(0),None,None) for e in edges]
        for row in p["frontiers"]:
            lines=[(ts[ti],fs[fi]-ts[ti]) for fi,ti,_ in row["points"]]
            def ev(k,x):a,b=lines[k];return a+b*x
            choices=[]
            for x in nodes:
                vals=[ev(k,x) for k in range(len(lines))]
                choices.append(vals.index(max(vals)));score_evals+=len(vals)
            best={}
            for x in mids:
                best[x]=max(ev(k,x) for k in range(len(lines)));score_evals+=len(lines)
            span=max(b for a,b in lines)-min(b for a,b in lines)
            for ei,(i,j,x) in enumerate(edges):
                a,b=best[x]-ev(choices[i],x),best[x]-ev(choices[j],x)
                assert 0<=a<=span*(nodes[j]-nodes[i])/2 and 0<=b<=span*(nodes[j]-nodes[i])/2
                checks+=2
                v=max(a,b);side="lower_grid_actual" if a>=b else "upper_grid_limit"
                if agg[ei][1] is None or v>agg[ei][0]:agg[ei]=(v,row["target"],side)
        costs[label]=agg
    lo,hi=(costs[k] for k in ("guaranteed_lower","outer_possible_upper"))
    costs["combined_both_envelopes"]=[(max(a[0],b[0]),a[1] if a[0]>=b[0] else b[1],a[2] if a[0]>=b[0] else b[2]) for a,b in zip(lo,hi)]
    eps=list(map(F,prev["epsilons"]));graphs={};transitions=0
    for label,agg in costs.items():
        E={(i,j):v for (i,j,x),(v,target,side) in zip(edges,agg)}
        old_graph=old["graphs"][label]
        for e in old_graph["edge_costs"]:
            assert E[remap[e["i"]],remap[e["j"]]]==F(e["cost"]);old_edge_checks+=1
        # Exact k-edge bottleneck DP; witness ties deterministic on predecessor path.
        states={(0,0):(F(0),[0])};bottleneck=[]
        for k in range(1,N):
            for j in range(k,N):
                options=[]
                for i in range(k-1,j):
                    if (k-1,i) not in states:continue
                    c,path=states[k-1,i];options.append((max(c,E[i,j]),path+[j]));transitions+=1
                if options:states[k,j]=min(options,key=lambda x:(x[0],x[1]))
            v,path=states[k,N-1];assert len(path)==k+1 and max(E[a,b] for a,b in zip(path,path[1:]))==v
            bottleneck.append(dict(edges=k,bottleneck=str(v),path=path))
        improvements=[]
        for pre,new in zip(old_graph["exact_k_bottleneck"],bottleneck):
            assert F(new["bottleneck"])<=F(pre["bottleneck"]);old_bottleneck_checks+=1
            if F(new["bottleneck"])<F(pre["bottleneck"]):improvements.append(new["edges"])
        answers=[]
        for e in eps:
            shortest={0:[0]}
            for j in range(1,N):
                options=[shortest[i]+[j] for i in range(j) if i in shortest and E[i,j]<=e]
                if options:shortest[j]=min(options,key=lambda x:(len(x),x))
            path=shortest[N-1];k=len(path)-1;worst=max(E[a,b] for a,b in zip(path,path[1:]))
            assert k==next(r["edges"] for r in bottleneck if F(r["bottleneck"])<=e)
            assert worst<=e and all(F(r["bottleneck"])>e for r in bottleneck[:k-1])
            old_k=next(r["minimum_edges"] for r in old_graph["threshold_shortest_paths"] if F(r["epsilon"])==e)
            assert k<=old_k
            answers.append(dict(epsilon=str(e),minimum_edges=k,prior_minimum_edges=old_k,edge_savings=old_k-k,path=path,threshold_path_bottleneck=str(worst),optimal_fixed_k_bottleneck=bottleneck[k-1]["bottleneck"],fixed_k_path=bottleneck[k-1]["path"]))
        graphs[label]=dict(edge_costs=[dict(i=i,j=j,midpoint=str(x),cost=str(v),witness_target=target,witness_side=side) for (i,j,x),(v,target,side) in zip(edges,agg)],exact_k_bottleneck=bottleneck,threshold_shortest_paths=answers,strict_prior_fixed_k_improvements=improvements)
    assert checks==2*372*2*len(edges) and old_edge_checks==6633 and old_bottleneck_checks==198
    return dict(positive_pairs=372,held_zero_union=276,held_zero_baseline=270,candidate_nodes=list(map(str,nodes)),added_nodes=list(map(str,added)),refinement_witnesses=refinement_witnesses,old_node_remap=remap,old_edge_checks=old_edge_checks,old_bottleneck_checks=old_bottleneck_checks,edge_count=len(edges),distinct_midpoints=len(mids),target_midpoint_side_checks=checks,score_evaluations=score_evals,dp_transitions=transitions,graphs=graphs,scope="ordinary synthetic targeted rational candidate refinement (bisect prior adjacent gaps containing fixed-k bottleneck midpoints); exact nearest-grid midpoint edge supremum and DAG shortest path/bottleneck certificates; candidate-restricted only, no real cost, probability, sensing or device")

def exact_bounded_candidate_pruning():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from bisect import bisect_right
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r325-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="a493631e9da23daea098829be2dd5007337b1454"
    prior=json.loads(raw)["exact_targeted_candidate_grid_refinement"]
    nodes=list(map(F,prior["candidate_nodes"]));added=[nodes.index(F(x)) for x in prior["added_nodes"]]
    baseline=[i for i in range(len(nodes)) if i not in added]
    assert len(nodes)==74 and len(added)==7 and len(baseline)==67
    labels=list(prior["graphs"]);eps=[F(x["epsilon"]) for x in prior["graphs"][labels[0]]["threshold_shortest_paths"]]
    ks=[x["minimum_edges"] for x in prior["graphs"][labels[0]]["threshold_shortest_paths"]]
    assert ks==[5,7,10,16]
    prepared={}
    for name,g in prior["graphs"].items():
        values=sorted({F(x["cost"]) for x in g["edge_costs"]});ranks={x:i for i,x in enumerate(values)}
        E=[[-1]*len(nodes) for _ in nodes]
        for e in g["edge_costs"]:E[e["i"]][e["j"]]=ranks[F(e["cost"])]
        er=[bisect_right(values,e)-1 for e in eps]
        old=[F(x["optimal_fixed_k_bottleneck"]) for x in g["threshold_shortest_paths"]]
        prepared[name]=(values,E,er,old)
    cache={};transitions=0;short_checks=0;certificates=0
    def evaluate(allowed):
        nonlocal transitions,short_checks,certificates
        key=tuple(allowed)
        if key in cache:return cache[key]
        out={};keep_all=True
        for name,(values,E,er,old) in prepared.items():
            n=len(allowed);end=n-1;M=[[E[a][b] for b in allowed] for a in allowed]
            shortest=[]
            for cap in er:
                dist=[n+1]*n;paths=[None]*n;dist[0]=0;paths[0]=[allowed[0]]
                for j in range(1,n):
                    for i in range(j):
                        short_checks+=1
                        if M[i][j]>cap or paths[i] is None:continue
                        k=dist[i]+1
                        if k<dist[j] or (k==dist[j] and paths[i]+[allowed[j]]<paths[j]):
                            dist[j]=k;paths[j]=paths[i]+[allowed[j]]
                if paths[end] is None:shortest.append(dict(edges=None,path=None,bottleneck=None))
                else:
                    path=paths[end];peak=max(E[a][b] for a,b in zip(path,path[1:]))
                    assert peak<=cap and len(path)==dist[end]+1
                    shortest.append(dict(edges=dist[end],path=path,bottleneck=str(values[peak])))
            K=max(ks+[x["edges"] for x in shortest if x["edges"] is not None])
            inf=len(values)+1;dp=[inf]*n;dp[0]=0
            # No edge at zero steps: cost rank zero is the minimum and cannot raise a nonempty path maximum.
            history=[];ends=[]
            for k in range(1,K+1):
                curr=[inf]*n;parent=[None]*n
                for j in range(k,n):
                    best=inf;chosen=None
                    for i in range(k-1,j):
                        if dp[i]==inf:continue
                        v=max(dp[i],M[i][j]);transitions+=1
                        if v<best:best=v;chosen=i
                    curr[j]=best;parent[j]=chosen
                history.append(parent);ends.append(curr[end]);dp=curr
            fixed=[]
            for k,previous in zip(ks,old):
                rank=ends[k-1]
                if rank==inf:fixed.append(dict(edges=k,bottleneck=None,path=None));keep_all=False;continue
                assert values[rank]>=previous
                path=[end];j=end
                for step in range(k-1,-1,-1):
                    j=history[step][j];assert j is not None;path.append(j)
                path=[allowed[i] for i in reversed(path)]
                assert path[0]==0 and path[-1]==len(nodes)-1 and max(E[a][b] for a,b in zip(path,path[1:]))==rank
                fixed.append(dict(edges=k,bottleneck=str(values[rank]),path=path));certificates+=1
                keep_all=keep_all and values[rank]==previous
            for cap,old_k,x in zip(er,ks,shortest):
                first=next((k for k,v in enumerate(ends,1) if v<=cap),None)
                assert first==x["edges"] and (first is None or first>=old_k);certificates+=1
                keep_all=keep_all and first==old_k
            out[name]=dict(shortest=shortest,fixed_k=fixed)
        result=dict(graphs=out,preserves_all_objectives=keep_all)
        cache[key]=result
        return result
    subsets=[]
    for mask in range(1<<len(added)):
        kept=[a for i,a in enumerate(added) if mask&(1<<i)]
        v=evaluate(sorted(baseline+kept))
        subsets.append(dict(mask=mask,retained_indices=kept,retained_nodes=[str(nodes[i]) for i in kept],retained_count=len(kept),**v))
    assert subsets[-1]["preserves_all_objectives"]
    winners=[r for r in subsets if r["preserves_all_objectives"]]
    minimum=min(r["retained_count"] for r in winners)
    minimal=[r["mask"] for r in winners if r["retained_count"]==minimum]
    ablation=[]
    for i in range(1,len(nodes)-1):
        v=evaluate([j for j in range(len(nodes)) if j!=i])
        changes=[]
        for name,(_,_,_,old) in prepared.items():
            g=v["graphs"][name]
            changes.extend([name+"/shortest/"+str(eps[j]) for j,x in enumerate(g["shortest"]) if x["edges"]!=ks[j]])
            changes.extend([name+"/fixed_k/"+str(ks[j]) for j,x in enumerate(g["fixed_k"]) if x["bottleneck"] is None or F(x["bottleneck"])!=old[j]])
        assert v["preserves_all_objectives"]==(not changes)
        ablation.append(dict(removed_index=i,removed_node=str(nodes[i]),critical=bool(changes),changed_objectives=changes,**v))
    return dict(candidate_nodes=prior["candidate_nodes"],added_nodes=prior["added_nodes"],subset_count=len(subsets),subsets=subsets,preserving_subsets=len(winners),minimum_retained_added_nodes=minimum,minimal_subset_masks=minimal,single_ablation_count=len(ablation),single_ablations=ablation,critical_ablation_nodes=sum(x["critical"] for x in ablation),evaluated_distinct_node_sets=len(cache),shortest_edge_checks=short_checks,bottleneck_dp_transitions=transitions,objective_certificates=certificates,scope="ordinary synthetic fixed 74-node candidate graph; exhaustive 7-added-node subset and single interior ablation, exact shortest threshold and fixed-k bottleneck objectives, no arbitrary continuous optimum or real cost/probability/sensing/device")

def exact_simultaneous_optimal_path_union():
    import hashlib
    from pathlib import Path
    from fractions import Fraction as F
    from itertools import product
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    prior=read("scm-gate002-r325-next-lineage-scope-bands.json","a493631e9da23daea098829be2dd5007337b1454","exact_targeted_candidate_grid_refinement")
    prune=read("scm-gate002-r326-next-scope-anchor-bands.json","9e4846f833c057da27537351f97f0e2490eb28eb","exact_bounded_candidate_pruning")
    nodes=prior["candidate_nodes"];N=len(nodes);assert N==74
    families={};summary=[];dp_checks=0;path_checks=0
    for label,g in prior["graphs"].items():
        E={(x["i"],x["j"]):F(x["cost"]) for x in g["edge_costs"]}
        for z in g["threshold_shortest_paths"]:
            k=z["minimum_edges"];cap=F(z["optimal_fixed_k_bottleneck"]);eps=F(z["epsilon"])
            assert cap<=eps
            adj=[[j for j in range(i+1,N) if E[i,j]<=cap] for i in range(N)]
            suffix=[[0]*N for _ in range(k+1)];suffix[0][-1]=1
            for left in range(1,k+1):
                for i in range(N-2,-1,-1):
                    suffix[left][i]=sum(suffix[left-1][j] for j in adj[i]);dp_checks+=len(adj[i])
            paths=[]
            def dfs(i,left,path):
                if not left:
                    assert i==N-1;paths.append(tuple(path));return
                for j in adj[i]:
                    if suffix[left-1][j]:dfs(j,left-1,path+[j])
            dfs(0,k,[0])
            assert len(paths)==suffix[k][0] and paths==sorted(set(paths)) and paths
            for p in paths:
                assert len(p)==k+1 and p[0]==0 and p[-1]==N-1 and max(E[a,b] for a,b in zip(p,p[1:]))==cap
                path_checks+=1
            if k in families:assert paths==families[k]
            else:families[k]=paths
            summary.append(dict(graph=label,epsilon=z["epsilon"],edges=k,optimum=str(cap),qualifying_edges=sum(map(len,adj)),optimal_paths=len(paths)))
    ks=sorted(families);assert ks==[5,7,10,16] and [len(families[k]) for k in ks]==[3,7,1534,16]
    mask=lambda p:sum(1<<i for i in p)
    bits=lambda x:[i for i in range(N) if x&(1<<i)]
    options=[[(mask(p),p) for p in families[k]] for k in ks]
    best=N+1;count=0;min_masks={};hist={};combos=0
    for a,b,c,d in product(*options):
        u=a[0]|b[0]|c[0]|d[0];n=u.bit_count();combos+=1
        hist[n]=hist.get(n,0)+1
        if n<best:best=n;count=0;min_masks={}
        if n==best:
            count+=1
            paths=[a[1],b[1],c[1],d[1]]
            if u not in min_masks:min_masks[u]=dict(tuple_count=0,lex_witness=paths)
            min_masks[u]["tuple_count"]+=1
    assert combos==515424 and count==sum(v["tuple_count"] for v in min_masks.values())
    mandatory=(1<<N)-1;possible=0;certs=[]
    for u,v in sorted(min_masks.items(),key=lambda x:bits(x[0])):
        mandatory&=u;possible|=u
        assert u.bit_count()==best
        assert u==mask(sorted({i for p in v["lex_witness"] for i in p}))
        certs.append(dict(nodes=bits(u),weights=[nodes[i] for i in bits(u)],optimal_tuple_count=v["tuple_count"],lex_witness=v["lex_witness"]))
    critical=[x["removed_index"] for x in prune["single_ablations"] if x["critical"]]
    assert all(mandatory&(1<<i) for i in critical)
    return dict(candidate_nodes=nodes,requests=summary,distinct_family_count=len(ks),family_paths={str(k):[list(p) for p in families[k]] for k in ks},path_count_checks=path_checks,suffix_dp_edge_checks=dp_checks,tuple_count=combos,union_size_histogram=hist,minimum_union_nodes=best,minimum_union_interior=best-2,optimal_path_tuple_count=count,distinct_minimal_node_sets=len(min_masks),minimum_union_certificates=certs,mandatory_minimum_nodes=bits(mandatory),possible_minimum_nodes=bits(possible),prior_single_critical_nodes=critical,scope="ordinary synthetic fixed74-node graph, exhaustive all optimal fixed-k paths, equal request families and all tuple unions; exact discrete minimum retained node union only, no arbitrary continuous optimum or real cost/probability/sensing/device")

def exact_single_loss_union_resilience():
    import hashlib
    from pathlib import Path
    from itertools import product
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r327-next-anchor-lineage-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="cc4cf4cf86fef721db4387b820fecf754f653a98"
    p=json.loads(raw)["exact_simultaneous_optimal_path_union"]
    nodes=p["candidate_nodes"];N=len(nodes);assert N==74
    ks=sorted(map(int,p["family_paths"]))
    mask=lambda z:sum(1<<i for i in z)
    bits=lambda x:[i for i in range(N) if x&(1<<i)]
    opts=[[(mask(v),tuple(v)) for v in p["family_paths"][str(k)]] for k in ks]
    base=p["minimum_union_nodes"];unions={};checks=0
    for a,b,c,d in product(*opts):
        u=a[0]|b[0]|c[0]|d[0];checks+=1
        if u not in unions:unions[u]=[0,[a[1],b[1],c[1],d[1]]]
        unions[u][0]+=1
    assert checks==p["tuple_count"]==515424
    old=[mask(z["nodes"]) for z in p["minimum_union_certificates"]]
    grouped={}
    for u,v in unions.items():grouped.setdefault(u.bit_count(),[]).append((u,v))
    rows=[]
    for i in range(1,N-1):
        lost=1<<i;prior_count=sum(not u&lost for u in old)
        family_counts=[sum(not u&lost for u,_ in x) for x in opts]
        feasible=all(family_counts)
        count=0;best=None;witness=None;ties=0
        if feasible:
            for size,group in sorted(grouped.items()):
                eligible=[(u,v) for u,v in group if not u&lost]
                if eligible:
                    best=size;ties=len(eligible);count=sum(v[0] for _,v in eligible)
                    u,v=min(eligible,key=lambda z:z[1][1]);witness=v[1]
                    assert not u&lost and len(bits(u))==best
                    break
            assert best is not None
        else:assert not prior_count
        assert (best==base)==(prior_count>0)
        if best==base:assert ties==prior_count
        rows.append(dict(removed_index=i,removed_weight=nodes[i],surviving_family_paths=family_counts,feasible=feasible,prior_minimal_sets_surviving=prior_count,minimum_replacement_nodes=best,extra_nodes=None if best is None else best-base,optimal_tuple_count=count,distinct_optimal_unions=ties,lex_witness=witness))
    critical=[z["removed_index"] for z in rows if not z["feasible"]]
    assert critical==p["prior_single_critical_nodes"]
    return dict(candidate_nodes=nodes,ks=ks,prior_minimum_nodes=base,tuple_checks=checks,distinct_union_masks=len(unions),rows=rows,unchanged_minimum=sum(z["extra_nodes"]==0 for z in rows),increased_minimum=sum(z["extra_nodes"] is not None and z["extra_nodes"]>0 for z in rows),infeasible=len(critical),scope="ordinary synthetic fixed74-node finite optimal path family single node loss; endpoints excluded; exact replacement min under unchanged objectives, not physical resilience or sensing")

def exact_pair_loss_union_resilience():
    import hashlib
    from pathlib import Path
    from itertools import product,combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r327-next-anchor-lineage-bands.json","cc4cf4cf86fef721db4387b820fecf754f653a98","exact_simultaneous_optimal_path_union")
    prior=read("scm-gate002-r328-next-lineage-scope-bands.json","9aeb52797c8531707e845903cc6b9cbbe9b2f0f3","exact_single_loss_union_resilience")
    nodes=p["candidate_nodes"];N=len(nodes);assert N==74
    ks=sorted(map(int,p["family_paths"]))
    mask=lambda z:sum(1<<i for i in z)
    opts=[[(mask(v),tuple(v)) for v in p["family_paths"][str(k)]] for k in ks]
    base=p["minimum_union_nodes"];unions={};checks=0
    for a,b,c,d in product(*opts):
        u=a[0]|b[0]|c[0]|d[0];checks+=1
        if u not in unions:unions[u]=[0,[a[1],b[1],c[1],d[1]]]
        unions[u][0]+=1
    assert checks==p["tuple_count"]==515424 and len(unions)==prior["distinct_union_masks"]
    old=[mask(z["nodes"]) for z in p["minimum_union_certificates"]]
    eligible_nodes=[r["removed_index"] for r in prior["rows"] if r["feasible"]];assert len(eligible_nodes)==56
    # Index each group's union rows that omit a given node as an integer bitset.
    # Bytearray construction avoids repeated wide-integer reallocation.
    grouped={}
    for u,v in unions.items():grouped.setdefault(u.bit_count(),[]).append((u,v))
    indexed={}
    for size,group in sorted(grouped.items()):
        maps={}
        for i in eligible_nodes:
            arr=bytearray((len(group)+7)//8);bit=1<<i
            for j,(u,v) in enumerate(group):
                if not u&bit:arr[j//8]|=1<<(j%8)
            maps[i]=int.from_bytes(arr,"little")
        indexed[size]=(group,maps)
    rows=[];cluster={};obstruction={}
    for i,j in combinations(eligible_nodes,2):
        lost=(1<<i)|(1<<j);prior_count=sum(not u&lost for u in old)
        family_counts=[sum(not u&lost for u,_ in x) for x in opts]
        feasible=all(family_counts)
        count=0;best=None;witness=None;ties=0
        if feasible:
            for size,(group,maps) in indexed.items():
                bits=maps[i]&maps[j]
                if not bits:continue
                best=size;ties=bits.bit_count();witness=None
                while bits:
                    lsb=bits&-bits;idx=lsb.bit_length()-1;bits^=lsb
                    u,v=group[idx];assert not u&lost
                    count+=v[0]
                    if witness is None or v[1]<witness:witness=v[1]
                break
            assert best is not None
        else:assert not prior_count
        assert (best==base)==(prior_count>0)
        if best==base:assert ties==prior_count
        key="infeasible" if best is None else str(best);cluster[key]=cluster.get(key,0)+1
        if not feasible:
            blocked=",".join(str(k) for k,n in zip(ks,family_counts) if not n);obstruction[blocked]=obstruction.get(blocked,0)+1
        rows.append(dict(removed_indices=[i,j],surviving_family_paths=family_counts,feasible=feasible,prior_minimal_sets_surviving=prior_count,minimum_replacement_nodes=best,extra_nodes=None if best is None else best-base,optimal_tuple_count=count,distinct_optimal_unions=ties,lex_witness=witness))
    assert len(rows)==1540
    return dict(candidate_nodes=nodes,eligible_single_loss_indices=eligible_nodes,ks=ks,prior_minimum_nodes=base,tuple_checks=checks,distinct_union_masks=len(unions),rows=rows,minimum_cardinality_clusters=cluster,blocked_family_clusters=obstruction,scope="ordinary synthetic fixed74-node optimal paths; all1540 pairs among56 singly feasible interior losses, exact simultaneous retained union conditional unchanged objectives; no physical resilience or sensing")

def exact_minimal_triple_obstructions():
    import hashlib
    from pathlib import Path
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r327-next-anchor-lineage-bands.json","cc4cf4cf86fef721db4387b820fecf754f653a98","exact_simultaneous_optimal_path_union")
    pairs=read("scm-gate002-r329-next-scope-anchor-bands.json","42f52527a52fd9f1b6b5156a300e92cb77279d37","exact_pair_loss_union_resilience")
    nodes=p["candidate_nodes"];eligible=pairs["eligible_single_loss_indices"];ks=sorted(map(int,p["family_paths"]))
    assert len(nodes)==74 and len(eligible)==56 and len(ks)==4
    family=[p["family_paths"][str(k)] for k in ks]
    maps={i:[sum(1<<j for j,path in enumerate(f) if i not in path) for f in family] for i in eligible}
    get=lambda lost:[(maps[lost[0]][j]&maps[lost[1]][j] if len(lost)==2 else maps[lost[0]][j]&maps[lost[1]][j]&maps[lost[2]][j]) for j in range(len(ks))]
    counts=lambda x:[v.bit_count() for v in x]
    first=lambda x:[(v&-v).bit_length()-1 if v else None for v in x]
    blocked_pairs={tuple(z["removed_indices"]) for z in pairs["rows"] if not z["feasible"]}
    assert len(blocked_pairs)==5
    for z in pairs["rows"]:assert counts(get(z["removed_indices"]))==z["surviving_family_paths"]
    rows=[];certs=[];excluded=0;feasible=0;clusters={}
    for lost in combinations(eligible,3):
        pairset=list(combinations(lost,2))
        if any(z in blocked_pairs for z in pairset):excluded+=1;continue
        surv=get(lost);n=counts(surv);lex=first(surv)
        rows.append([*lost,*n,*lex])
        if all(n):feasible+=1;continue
        blocked=[k for k,v in zip(ks,n) if not v];key=",".join(map(str,blocked));clusters[key]=clusters.get(key,0)+1
        witnesses=[]
        for pair in pairset:
            x=get(pair);assert all(x)
            indices=first(x)
            witnesses.append(dict(pair=pair,lex_family_path_indices=indices,lex_family_paths=[family[j][i] for j,i in enumerate(indices)]))
        certs.append(dict(triple=lost,blocked_families=blocked,pair_feasibility_certificates=witnesses))
    assert len(rows)+excluded==27720 and feasible+len(certs)==len(rows)
    return dict(candidate_nodes=nodes,eligible_single_loss_indices=eligible,ks=ks,family_source_blob="cc4cf4cf86fef721db4387b820fecf754f653a98",pair_source_blob="42f52527a52fd9f1b6b5156a300e92cb77279d37",all_triples=27720,excluded_blocked_pair_supersets=excluded,tested_triples=len(rows),feasible_triples=feasible,minimal_blocked_triples=len(certs),blocked_family_clusters=clusters,pair_count_checks=len(pairs["rows"]),row_schema=["loss_a","loss_b","loss_c","surviving_k5","surviving_k7","surviving_k10","surviving_k16","lex_path_index_k5","lex_path_index_k7","lex_path_index_k10","lex_path_index_k16"],rows=rows,minimal_obstruction_certificates=certs,scope="ordinary synthetic fixed74-node optimal path families; all triples among56 singly feasible excluding known infeasible pair supersets; exact minimal triple obstruction and lex surviving path indices zero-based, not physical resilience or sensing")

def exact_minimal_fourth_obstructions():
    import hashlib
    from pathlib import Path
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r327-next-anchor-lineage-bands.json","cc4cf4cf86fef721db4387b820fecf754f653a98","exact_simultaneous_optimal_path_union")
    pairs=read("scm-gate002-r329-next-scope-anchor-bands.json","42f52527a52fd9f1b6b5156a300e92cb77279d37","exact_pair_loss_union_resilience")
    triples=read("scm-gate002-r330-next-anchor-lineage-bands.json","a69d5653ecfe99953dcb4dddae3eaaf004557097","exact_minimal_triple_obstructions")
    nodes=p["candidate_nodes"];eligible=pairs["eligible_single_loss_indices"];ks=sorted(map(int,p["family_paths"]))
    assert len(nodes)==74 and len(eligible)==56 and len(ks)==4
    family=[p["family_paths"][str(k)] for k in ks]
    maps={i:[sum(1<<j for j,path in enumerate(f) if i not in path) for f in family] for i in eligible}
    mask=lambda z:sum(1<<i for i in z)
    bp=[mask(z["removed_indices"]) for z in pairs["rows"] if not z["feasible"]]
    bt=[mask(z["triple"]) for z in triples["minimal_obstruction_certificates"]]
    assert len(bp)==5 and len(bt)==2
    def get(lost):
        x=[(1<<len(f))-1 for f in family]
        for i in lost:x=[a&b for a,b in zip(x,maps[i])]
        return x
    counts=lambda x:[v.bit_count() for v in x]
    first=lambda x:[(v&-v).bit_length()-1 if v else None for v in x]
    certs=[];pair_ex=triple_ex=tested=feasible=0;clusters={};sums=[0]*4;lex_sums=[0]*4;lex_count=[0]*4
    for lost in combinations(eligible,4):
        bits=mask(lost)
        if any(bits&z==z for z in bp):pair_ex+=1;continue
        if any(bits&z==z for z in bt):triple_ex+=1;continue
        tested+=1;surv=get(lost);n=counts(surv);lex=first(surv)
        for j,v in enumerate(n):
            sums[j]+=v
            if lex[j] is not None:lex_sums[j]+=lex[j];lex_count[j]+=1
        if all(n):feasible+=1;continue
        blocked=[k for k,v in zip(ks,n) if not v];key=",".join(map(str,blocked));clusters[key]=clusters.get(key,0)+1
        witnesses=[]
        for subset in combinations(lost,3):
            x=get(subset);assert all(x);indices=first(x)
            witnesses.append(dict(triple=subset,lex_family_path_indices=indices,lex_family_paths=[family[j][i] for j,i in enumerate(indices)]))
        certs.append(dict(quadruple=lost,blocked_families=blocked,surviving_family_paths=n,triple_feasibility_certificates=witnesses))
    assert tested+pair_ex+triple_ex==367290 and feasible+len(certs)==tested
    return dict(candidate_nodes=nodes,eligible_single_loss_indices=eligible,ks=ks,all_quadruples=367290,excluded_blocked_pair_supersets=pair_ex,excluded_blocked_triple_supersets=triple_ex,tested_quadruples=tested,feasible_quadruples=feasible,minimal_blocked_quadruples=len(certs),blocked_family_clusters=clusters,surviving_family_count_sums=sums,lex_family_index_sums=lex_sums,lex_family_nonnull_counts=lex_count,minimal_obstruction_certificates=certs,scope="ordinary synthetic fixed74-node optimal path families; all four-node subsets among56 singly feasible, exclude known blocked pair and then blocked triple supersets; exact minimal fourth obstruction and aggregate counts, not physical resilience or sensing")

def exact_complete_family_transversals():
    import hashlib
    from pathlib import Path
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r327-next-anchor-lineage-bands.json","cc4cf4cf86fef721db4387b820fecf754f653a98","exact_simultaneous_optimal_path_union")
    pairs=read("scm-gate002-r329-next-scope-anchor-bands.json","42f52527a52fd9f1b6b5156a300e92cb77279d37","exact_pair_loss_union_resilience")
    triples=read("scm-gate002-r330-next-anchor-lineage-bands.json","a69d5653ecfe99953dcb4dddae3eaaf004557097","exact_minimal_triple_obstructions")
    fours=read("scm-gate002-r331-next-lineage-scope-bands.json","c9b2950f4d9e6b619b8571b15b053456d37214c8","exact_minimal_fourth_obstructions")
    nodes=p["candidate_nodes"];eligible=pairs["eligible_single_loss_indices"];ks=sorted(map(int,p["family_paths"]))
    assert len(nodes)==74 and len(eligible)==56
    mask=lambda z:sum(1<<i for i in z)
    bits=lambda x:[i for i in eligible if x&(1<<i)]
    em=mask(eligible)
    def minimal(xs):
        out=[]
        for x in sorted(set(xs),key=lambda x:(x.bit_count(),x)):
            if not any(x&y==y for y in out):out.append(x)
        return out
    fam={k:[mask(z)&em for z in p["family_paths"][str(k)]] for k in ks}
    all_h=[];families=[]
    for k,paths in fam.items():
        signatures=minimal(paths)
        assert all(any(x&y==y for y in signatures) for x in paths)
        candidates=[0];steps=[];generated=0
        for signature in signatures:
            new=[]
            for x in candidates:
                if x&signature:new.append(x)
                else:new.extend(x|(1<<i) for i in bits(signature))
            generated+=len(new)
            candidates=minimal(new);steps.append(dict(signature=bits(signature),generated=len(new),minimal_count=len(candidates)))
        for x in candidates:
            assert all(x&y for y in paths)
            assert all(any(not ((x^(1<<i))&y) for y in paths) for i in bits(x))
        all_h.extend(candidates)
        families.append(dict(k=k,path_count=len(paths),distinct_signatures=len(set(paths)),reduced_signatures=[bits(x) for x in signatures],antichain_steps=steps,candidate_generation_count=generated,complete_minimal_transversals=[bits(x) for x in candidates]))
    final=minimal(all_h)
    certs=[];degree={}
    for x in final:
        blocked=[k for k in ks if all(x&y for y in fam[k])]
        assert blocked
        witnesses=[]
        for i in bits(x):
            residual=x^(1<<i)
            first=[next((j for j,y in enumerate(fam[k]) if not residual&y),None) for k in ks]
            assert all(j is not None for j in first)
            witnesses.append(dict(restore_node=i,surviving_family_path_indices=first,surviving_family_paths=[p["family_paths"][str(k)][j] for k,j in zip(ks,first)]))
        certs.append(dict(loss_set=bits(x),blocked_families=blocked,restore_one_certificates=witnesses))
        degree[x.bit_count()]=degree.get(x.bit_count(),0)+1
    expected={mask(z["removed_indices"]) for z in pairs["rows"] if not z["feasible"]}
    expected|={mask(z["triple"]) for z in triples["minimal_obstruction_certificates"]}
    expected|={mask(z["quadruple"]) for z in fours["minimal_obstruction_certificates"]}
    assert {x for x in final if x.bit_count()<=4}==expected
    dominated=[dict(loss_set=bits(x),contains_global_minimum=[bits(y) for y in final if x&y==y]) for x in sorted(set(all_h)-set(final))]
    return dict(candidate_nodes=nodes,eligible_single_loss_indices=eligible,ks=ks,families=families,global_minimal_obstruction_count=len(final),global_degree_histogram=degree,global_minimal_obstruction_certificates=certs,globally_dominated_family_minima=dominated,prior_degree_le4_checks=len(expected),scope="ordinary synthetic fixed74-node path-family obstruction complete finite antichain over56 eligible interior nodes; each path signature must be hit, duplicate/superset constraints removed, incremental exact minimal hitting set recurrence, then global subset minimality. No physical resilience or sensing")

def exact_feasible_loss_cardinality():
    import hashlib
    from pathlib import Path
    from math import comb
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r332-next-scope-anchor-bands.json","7c0d91e22992ac151c85757d25aeb7b7bc49ee3d","exact_complete_family_transversals")
    triples=read("scm-gate002-r330-next-anchor-lineage-bands.json","a69d5653ecfe99953dcb4dddae3eaaf004557097","exact_minimal_triple_obstructions")
    fours=read("scm-gate002-r331-next-lineage-scope-bands.json","c9b2950f4d9e6b619b8571b15b053456d37214c8","exact_minimal_fourth_obstructions")
    eligible=p["eligible_single_loss_indices"];edges=[z["loss_set"] for z in p["global_minimal_obstruction_certificates"]]
    N=len(eligible);assert N==56 and len(edges)==10
    active=sorted({i for edge in edges for i in edge});inert=sorted(set(eligible)-set(active));A=len(active);I=len(inert)
    mask=lambda z:sum(1<<active.index(i) for i in z)
    e=[mask(z) for z in edges]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    terms={}
    for subset in range(1<<len(e)):
        u=0
        for j,v in enumerate(e):
            if subset&(1<<j):u|=v
        size=u.bit_count();sign=(-1)**subset.bit_count()
        terms[size]=terms.get(size,0)+sign
    ie=[sum(c*C(N-s,k-s) for s,c in terms.items()) for k in range(N+1)]
    a=[0]*(A+1)
    for x in range(1<<A):
        if not any(x&v==v for v in e):a[x.bit_count()]+=1
    conv=[sum(a[i]*C(I,k-i) for i in range(A+1)) for k in range(N+1)]
    assert ie==conv and all(0<=v<=C(N,k) for k,v in enumerate(ie))
    assert ie[:5]==[1,56,1535,triples["feasible_triples"],fours["feasible_quadruples"]]
    assert sum(ie)==sum(a)*(1<<I)
    top=max(k for k,v in enumerate(ie) if v)
    rows=[dict(loss_count=k,total=str(C(N,k)),feasible=str(v),infeasible=str(C(N,k)-v)) for k,v in enumerate(ie)]
    return dict(eligible_indices=eligible,obstruction_edges=edges,active_indices=active,inert_indices=inert,hyperedge_subset_count=1<<len(e),inclusion_exclusion_union_size_terms={str(s):str(c) for s,c in sorted(terms.items())},active_subset_enumerations=1<<A,active_feasible_coefficients=[str(v) for v in a],inert_binomial_coefficients=[str(C(I,i)) for i in range(I+1)],rows=rows,coefficient_matches=len(rows),total_feasible=str(sum(ie)),total_infeasible=str((1<<N)-sum(ie)),max_feasible_loss_count=top,max_feasible_loss_sets=str(ie[top]),scope="ordinary synthetic fixed56 eligible interior nodes; exact loss-subset cardinality polynomial from ten complete obstruction hyperedges; counts not measured probabilities, physical resilience or sensing")

def exact_maximal_feasible_loss_sets():
    import hashlib
    from pathlib import Path
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r333-next-anchor-lineage-bands.json","6bbe6e6ab73d7678c8948582d3820388302b50f3","exact_feasible_loss_cardinality")
    active=p["active_indices"];inert=p["inert_indices"];eligible=p["eligible_indices"];A=len(active)
    assert A==20 and len(inert)==36 and len(eligible)==56
    mask=lambda z:sum(1<<active.index(i) for i in z)
    bits=lambda x:[i for j,i in enumerate(active) if x&(1<<j)]
    allmask=(1<<A)-1;e=[mask(z) for z in p["obstruction_edges"]]
    def minimal(xs):
        out=[]
        for x in sorted(set(xs),key=lambda x:(x.bit_count(),x)):
            if not any(x&y==y for y in out):out.append(x)
        return out
    h=[0];steps=[]
    for edge in e:
        candidates=[]
        for x in h:
            if x&edge:candidates.append(x)
            else:candidates.extend(x|(1<<j) for j in range(A) if edge&(1<<j))
        h=minimal(candidates)
        steps.append(dict(edge=bits(edge),generated=len(candidates),minimal_count=len(h)))
    def feasible(x):return not any(x&v==v for v in e)
    maximal=[];active_feasible=0;extension_checks=0
    for x in range(1<<A):
        if not feasible(x):continue
        active_feasible+=1;has_extension=False
        for j in range(A):
            if x&(1<<j):continue
            extension_checks+=1
            if feasible(x|(1<<j)):has_extension=True;break
        if not has_extension:maximal.append(x)
    assert set(maximal)=={allmask^x for x in h}
    assert active_feasible==sum(map(int,p["active_feasible_coefficients"]))
    rows=[];hist={}
    for x in sorted(h,key=lambda x:(x.bit_count(),bits(x))):
        loss=allmask^x;retained=bits(x);loss_nodes=sorted(bits(loss)+inert)
        assert feasible(loss) and all(x&v for v in e)
        witnesses=[]
        for j,i in enumerate(active):
            if not x&(1<<j):continue
            ext=loss|(1<<j)
            hit=[bits(v) for v in e if ext&v==v]
            assert hit and all(i in v for v in hit)
            witnesses.append(dict(add_loss_index=i,blocking_obstruction_edges=hit))
        hist[len(loss_nodes)]=hist.get(len(loss_nodes),0)+1
        rows.append(dict(retained_indices=retained,loss_count=len(loss_nodes),active_loss_indices=bits(loss),one_node_extension_obstructions=witnesses))
    assert max(hist)==p["max_feasible_loss_count"] and hist[max(hist)]==int(p["max_feasible_loss_sets"])
    return dict(eligible_indices=eligible,active_indices=active,inert_indices=inert,obstruction_edges=p["obstruction_edges"],dual_antichain_steps=steps,active_subset_enumerations=1<<A,active_feasible_subsets=active_feasible,active_extension_checks=extension_checks,maximal_set_matches=len(rows),maximal_loss_count_histogram=hist,minimum_retained_count=min(len(x["retained_indices"]) for x in rows),maximum_retained_count=max(len(x["retained_indices"]) for x in rows),maximal_feasible_loss_certificates=rows,scope="ordinary synthetic maximal-by-inclusion feasible losses on fixed56 eligible nodes. All36 inert necessarily lost in any maximal set, so retained_indices is full complement; one-node extensions hit complete obstruction edge. Not physical resilience or sensing")

def exact_maximal_extension_multiplicity():
    import hashlib
    from pathlib import Path
    from math import comb
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    c=read("scm-gate002-r333-next-anchor-lineage-bands.json","6bbe6e6ab73d7678c8948582d3820388302b50f3","exact_feasible_loss_cardinality")
    active=p["active_indices"];inert=p["inert_indices"];eligible=p["eligible_indices"];A=len(active);I=len(inert)
    assert A==20 and I==36
    mask=lambda z:sum(1<<active.index(i) for i in z if i in active)
    e=[mask(z) for z in p["obstruction_edges"]]
    supports=[mask(z["active_loss_indices"]) for z in p["maximal_feasible_loss_certificates"]]
    assert len(set(supports))==160
    z=[0]*(1<<A)
    for x in supports:z[x]=1
    additions=0
    for j in range(A):
        half=1<<j
        for start in range(0,1<<A,half*2):
            for x in range(start,start+half):z[x]+=z[x+half];additions+=1
    hist={};active_total=0;active_sum=0
    for x,m in enumerate(z):
        assert bool(m)==(not any(x&v==v for v in e))
        if m:
            k=x.bit_count();hist[k,m]=hist.get((k,m),0)+1;active_total+=1;active_sum+=m
    assert active_total==p["active_feasible_subsets"]
    full={}
    for (k,m),n in hist.items():
        for j in range(I+1):full[k+j,m]=full.get((k+j,m),0)+n*comb(I,j)
    coefficients=[sum(n for (j,m),n in full.items() if j==k) for k in range(A+I+1)]
    assert coefficients==[int(r["feasible"]) for r in c["rows"]]
    assert sum(n*m for (k,m),n in full.items())==active_sum*(1<<I)
    assert active_sum==sum(1<<x.bit_count() for x in supports)
    singles=[];pairs=[]
    for k,rows in ((1,singles),(2,pairs)):
        for lost in combinations(eligible,k):
            x=mask(lost);direct=sum(x&v==x for v in supports)
            assert direct==z[x]
            retained=sum(all(i not in r["active_loss_indices"] and i not in inert for i in lost) for r in p["maximal_feasible_loss_certificates"])
            expected_retained=160-direct if k==1 else 160-z[mask([lost[0]])]-z[mask([lost[1]])]+direct
            assert retained==expected_retained
            rows.append([*lost,direct,retained])
    assert z[0]==160
    return dict(active_indices=active,inert_indices=inert,eligible_indices=eligible,maximal_supports=160,zeta_additions=additions,active_masks_checked=1<<A,active_feasible_masks=active_total,active_extension_incidence=str(active_sum),active_cardinality_multiplicity_rows=[[k,m,str(n)] for (k,m),n in sorted(hist.items())],full_cardinality_multiplicity_rows=[[k,m,str(n)] for (k,m),n in sorted(full.items())],full_extension_incidence=str(active_sum*(1<<I)),full_feasible_coefficients=[str(n) for n in coefficients],coefficient_matches=len(coefficients),zero_extension_masks=(1<<A)-active_total,unique_extension_full_subsets=str(sum(n for (k,m),n in full.items() if m==1)),maximal_support_single_membership_rows=singles,maximal_support_pair_membership_rows=pairs,membership_schema="loss indices, supports containing all specified losses, supports retaining all specified nodes",scope="ordinary synthetic exact fixed56 eligible loss subset maximal extension counts; not measured probabilities, physical resilience, sensing or costs")

def exact_cardinality_extension_moments():
    import hashlib
    from pathlib import Path
    from math import comb
    from fractions import Fraction as F
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    masks=[set(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(masks)==160
    sizes={};pairs={}
    for x in masks:sizes[len(x)]=sizes.get(len(x),0)+1
    for x,y in combinations(masks,2):
        k=len(x&y);pairs[k]=pairs.get(k,0)+1
    assert sum(pairs.values())==12720
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    def direct(hist,k,extra):return sum(n*C(s+extra,k) for s,n in hist.items())
    def rows(table,N,extra):
        out=[]
        for k in range(N+1):
            f=[(m,int(n)) for j,m,n in table if j==k]
            n=sum(n for m,n in f);m1=sum(m*n for m,n in f);m2=sum(C(m,2)*n for m,n in f)
            assert m1==direct(sizes,k,extra) and m2==direct(pairs,k,extra)
            mean=F(m1,n) if n else None
            variance=F(2*m2+m1,n)-mean**2 if n else None
            assert variance is None or variance>=0
            out.append(dict(loss_count=k,feasible=str(n),first_incidence=str(m1),second_binomial_incidence=str(m2),conditional_mean=None if mean is None else str(mean),conditional_variance=None if variance is None else str(variance)))
        return out
    a=rows(z["active_cardinality_multiplicity_rows"],A,0);full=rows(z["full_cardinality_multiplicity_rows"],A+I,I)
    for x in full:
        k=x["loss_count"]
        for key in ("feasible","first_incidence","second_binomial_incidence"):
            assert int(x[key])==sum(int(r[key])*C(I,k-r["loss_count"]) for r in a)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],maximal_support_count=len(masks),support_pair_count=sum(pairs.values()),active_support_size_histogram=sizes,active_pair_intersection_size_histogram=pairs,active_rows=a,full_rows=full,first_second_moment_matches=2*(len(a)+len(full)),convolution_checks=3*len(full),active_first_total=str(sum(int(r["first_incidence"]) for r in a)),active_second_total=str(sum(int(r["second_binomial_incidence"]) for r in a)),full_first_total=str(sum(int(r["first_incidence"]) for r in full)),full_second_total=str(sum(int(r["second_binomial_incidence"]) for r in full)),scope="ordinary synthetic counting moments of maximal-support multiplicity conditional on positive feasible count by stipulated cardinality. Second incidence uses binomial m choose2; no measured probability, actual resilience, sensing or costs")

def exact_third_cardinality_extension_moments():
    import hashlib
    from pathlib import Path
    from math import comb
    from fractions import Fraction as F
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    prev=read("scm-gate002-r336-next-anchor-lineage-bands.json","c91ea523595ee05cd27acc1a501948ef5eb1e3e2","exact_cardinality_extension_moments")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    masks=[sum(1<<i for i in x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(masks)==160
    triple={}
    for x,y,u in combinations(masks,3):
        k=(x&y&u).bit_count();triple[k]=triple.get(k,0)+1
    assert sum(triple.values())==669920
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    def rows(table,prior,N,extra):
        out=[]
        for k in range(N+1):
            f=[(m,int(n)) for j,m,n in table if j==k]
            n=sum(n for m,n in f);m1=sum(m*n for m,n in f);m2=sum(C(m,2)*n for m,n in f);m3=sum(C(m,3)*n for m,n in f)
            assert (n,m1,m2)==tuple(int(prior[k][key]) for key in ("feasible","first_incidence","second_binomial_incidence"))
            assert m3==sum(n*C(s+extra,k) for s,n in triple.items())
            mean=F(m1,n) if n else None
            third=F(6*m3+6*m2+m1,n)-3*mean*F(2*m2+m1,n)+2*mean**3 if n else None
            if n:assert third==sum(F(c,n)*(m-mean)**3 for m,c in f)
            out.append(dict(loss_count=k,feasible=str(n),third_binomial_incidence=str(m3),conditional_third_central_moment=None if third is None else str(third)))
        return out
    a=rows(z["active_cardinality_multiplicity_rows"],prev["active_rows"],A,0)
    full=rows(z["full_cardinality_multiplicity_rows"],prev["full_rows"],A+I,I)
    for r in full:
        k=r["loss_count"]
        assert int(r["third_binomial_incidence"])==sum(int(x["third_binomial_incidence"])*C(I,k-x["loss_count"]) for x in a)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],maximal_support_count=len(masks),support_triple_count=sum(triple.values()),active_triple_intersection_size_histogram=triple,active_rows=a,full_rows=full,third_moment_matches=len(a)+len(full),prior_lower_moment_matches=3*(len(a)+len(full)),convolution_checks=len(full),active_third_total=str(sum(int(r["third_binomial_incidence"]) for r in a)),full_third_total=str(sum(int(r["third_binomial_incidence"]) for r in full)),scope="ordinary synthetic combinatorial third-binomial and conditional third central extension moment, stipulated cardinalities only; zero denominator held; no measured probability, actual resilience, sensing or cost")

def exact_fourth_cardinality_extension_moments():
    import hashlib
    from pathlib import Path
    from math import comb
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    lo=read("scm-gate002-r336-next-anchor-lineage-bands.json","c91ea523595ee05cd27acc1a501948ef5eb1e3e2","exact_cardinality_extension_moments")
    prior=read("scm-gate002-r337-next-lineage-scope-bands.json","b8bd873a788469d3f8ee22617fc98a4af740a83c","exact_third_cardinality_extension_moments")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(supports)==160
    D=[{(1<<A)-1:1},{},{},{},{}];updates=0
    for i,support in enumerate(supports,1):
        for j in range(min(i,4),0,-1):
            for x,n in D[j-1].items():
                k=x&support;D[j][k]=D[j].get(k,0)+n;updates+=1
    hist=[]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    for j,d in enumerate(D):
        h={}
        for x,n in d.items():k=x.bit_count();h[k]=h.get(k,0)+n
        assert sum(h.values())==C(160,j);hist.append(h)
    for j,h in ((1,lo["active_support_size_histogram"]),(2,lo["active_pair_intersection_size_histogram"]),(3,prior["active_triple_intersection_size_histogram"])):
        assert hist[j]=={int(k):v for k,v in h.items()}
    def rows(table,lower,third,N,extra):
        out=[]
        for k in range(N+1):
            f=[(m,int(n)) for j,m,n in table if j==k]
            n=sum(n for m,n in f);mom=[sum(C(m,j)*n for m,n in f) for j in range(1,5)]
            assert (n,*mom[:3])==(int(lower[k]["feasible"]),int(lower[k]["first_incidence"]),int(lower[k]["second_binomial_incidence"]),int(third[k]["third_binomial_incidence"]))
            m1,m2,m3,m4=mom
            assert m4==sum(n*C(s+extra,k) for s,n in hist[4].items())
            mean=F(m1,n) if n else None
            central=F(24*m4+36*m3+14*m2+m1,n)-4*mean*F(6*m3+6*m2+m1,n)+6*mean**2*F(2*m2+m1,n)-3*mean**4 if n else None
            if n:assert central==sum(F(c,n)*(m-mean)**4 for m,c in f) and central>=0
            out.append(dict(loss_count=k,feasible=str(n),fourth_binomial_incidence=str(m4),conditional_fourth_central_moment=None if central is None else str(central)))
        return out
    a=rows(z["active_cardinality_multiplicity_rows"],lo["active_rows"],prior["active_rows"],A,0)
    full=rows(z["full_cardinality_multiplicity_rows"],lo["full_rows"],prior["full_rows"],A+I,I)
    for r in full:
        k=r["loss_count"];assert int(r["fourth_binomial_incidence"])==sum(int(x["fourth_binomial_incidence"])*C(I,k-x["loss_count"]) for x in a)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],maximal_support_count=len(supports),support_quadruple_count=sum(hist[4].values()),compressed_dp_updates=updates,distinct_intersection_masks_by_order=[len(d) for d in D],active_fourth_intersection_size_histogram=hist[4],active_rows=a,full_rows=full,fourth_moment_matches=len(a)+len(full),prior_lower_moment_matches=4*(len(a)+len(full)),convolution_checks=len(full),active_fourth_total=str(sum(int(r["fourth_binomial_incidence"]) for r in a)),full_fourth_total=str(sum(int(r["fourth_binomial_incidence"]) for r in full)),scope="ordinary synthetic exact compressed intersection recurrence, fourth-binomial and central moments conditional on positive feasible count; not physical resilience, actual probability, sensing or cost")

def exact_fifth_cardinality_extension_moments():
    import hashlib
    from pathlib import Path
    from math import comb
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    lo=read("scm-gate002-r336-next-anchor-lineage-bands.json","c91ea523595ee05cd27acc1a501948ef5eb1e3e2","exact_cardinality_extension_moments")
    third=read("scm-gate002-r337-next-lineage-scope-bands.json","b8bd873a788469d3f8ee22617fc98a4af740a83c","exact_third_cardinality_extension_moments")
    fourth=read("scm-gate002-r338-next-scope-anchor-bands.json","dd84f56b60c1c12617a4a51c57893c6e1554542e","exact_fourth_cardinality_extension_moments")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(supports)==160
    D=[{(1<<A)-1:1}]+[{} for _ in range(5)];updates=0
    for i,support in enumerate(supports,1):
        for j in range(min(i,5),0,-1):
            for x,n in D[j-1].items():
                k=x&support;D[j][k]=D[j].get(k,0)+n;updates+=1
    hist=[]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    for j,d in enumerate(D):
        h={}
        for x,n in d.items():k=x.bit_count();h[k]=h.get(k,0)+n
        assert sum(h.values())==C(160,j);hist.append(h)
    for j,h in ((1,lo["active_support_size_histogram"]),(2,lo["active_pair_intersection_size_histogram"]),(3,third["active_triple_intersection_size_histogram"]),(4,fourth["active_fourth_intersection_size_histogram"])):
        assert hist[j]=={int(k):v for k,v in h.items()}
    def rows(table,lower,prior3,prior4,N,extra):
        out=[]
        for k in range(N+1):
            f=[(m,int(n)) for j,m,n in table if j==k]
            n=sum(n for m,n in f);mom=[sum(C(m,j)*n for m,n in f) for j in range(1,6)]
            assert (n,*mom[:4])==(int(lower[k]["feasible"]),int(lower[k]["first_incidence"]),int(lower[k]["second_binomial_incidence"]),int(prior3[k]["third_binomial_incidence"]),int(prior4[k]["fourth_binomial_incidence"]))
            m1,m2,m3,m4,m5=mom
            assert m5==sum(n*C(s+extra,k) for s,n in hist[5].items())
            mean=F(m1,n) if n else None
            central=F(120*m5+240*m4+150*m3+30*m2+m1,n)-5*mean*F(24*m4+36*m3+14*m2+m1,n)+10*mean**2*F(6*m3+6*m2+m1,n)-10*mean**3*F(2*m2+m1,n)+4*mean**5 if n else None
            if n:assert central==sum(F(c,n)*(m-mean)**5 for m,c in f)
            out.append(dict(loss_count=k,feasible=str(n),fifth_binomial_incidence=str(m5),conditional_fifth_central_moment=None if central is None else str(central)))
        return out
    a=rows(z["active_cardinality_multiplicity_rows"],lo["active_rows"],third["active_rows"],fourth["active_rows"],A,0)
    full=rows(z["full_cardinality_multiplicity_rows"],lo["full_rows"],third["full_rows"],fourth["full_rows"],A+I,I)
    for r in full:
        k=r["loss_count"];assert int(r["fifth_binomial_incidence"])==sum(int(x["fifth_binomial_incidence"])*C(I,k-x["loss_count"]) for x in a)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],maximal_support_count=len(supports),support_quintuple_count=sum(hist[5].values()),compressed_dp_updates=updates,distinct_intersection_masks_by_order=[len(d) for d in D],active_fifth_intersection_size_histogram=hist[5],active_rows=a,full_rows=full,fifth_moment_matches=len(a)+len(full),prior_lower_moment_matches=5*(len(a)+len(full)),convolution_checks=len(full),active_fifth_total=str(sum(int(r["fifth_binomial_incidence"]) for r in a)),full_fifth_total=str(sum(int(r["fifth_binomial_incidence"]) for r in full)),scope="ordinary synthetic exact compressed intersection recurrence, fifth-binomial and central moments conditional on positive feasible count; not physical resilience, actual probability, sensing or cost")

def exact_sixth_cardinality_extension_moments():
    import hashlib
    from pathlib import Path
    from math import comb,factorial
    from fractions import Fraction as F
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    lo=read("scm-gate002-r336-next-anchor-lineage-bands.json","c91ea523595ee05cd27acc1a501948ef5eb1e3e2","exact_cardinality_extension_moments")
    third=read("scm-gate002-r337-next-lineage-scope-bands.json","b8bd873a788469d3f8ee22617fc98a4af740a83c","exact_third_cardinality_extension_moments")
    fourth=read("scm-gate002-r338-next-scope-anchor-bands.json","dd84f56b60c1c12617a4a51c57893c6e1554542e","exact_fourth_cardinality_extension_moments")
    fifth=read("scm-gate002-r339-next-anchor-lineage-bands.json","ec9e6e8865f13f1127a026ce8f917d500287b960","exact_fifth_cardinality_extension_moments")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(supports)==160
    D=[{(1<<A)-1:1}]+[{} for _ in range(6)];updates=0
    for i,support in enumerate(supports,1):
        for j in range(min(i,6),0,-1):
            for x,n in D[j-1].items():
                k=x&support;D[j][k]=D[j].get(k,0)+n;updates+=1
    hist=[]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    for j,d in enumerate(D):
        h={}
        for x,n in d.items():k=x.bit_count();h[k]=h.get(k,0)+n
        assert sum(h.values())==C(160,j);hist.append(h)
    for j,h in ((1,lo["active_support_size_histogram"]),(2,lo["active_pair_intersection_size_histogram"]),(3,third["active_triple_intersection_size_histogram"]),(4,fourth["active_fourth_intersection_size_histogram"]),(5,fifth["active_fifth_intersection_size_histogram"])):
        assert hist[j]=={int(k):v for k,v in h.items()}
    S=[[0]*7 for _ in range(7)];S[0][0]=1
    for i in range(1,7):
        for j in range(1,i+1):S[i][j]=S[i-1][j-1]+j*S[i-1][j]
    def rows(table,lower,prior3,prior4,prior5,N,extra):
        out=[]
        for k in range(N+1):
            f=[(m,int(n)) for j,m,n in table if j==k]
            mom=[sum(C(m,j)*n for m,n in f) for j in range(7)]
            n=mom[0];assert tuple(mom[:6])==(int(lower[k]["feasible"]),int(lower[k]["first_incidence"]),int(lower[k]["second_binomial_incidence"]),int(prior3[k]["third_binomial_incidence"]),int(prior4[k]["fourth_binomial_incidence"]),int(prior5[k]["fifth_binomial_incidence"]))
            assert mom[6]==sum(n*C(s+extra,k) for s,n in hist[6].items())
            raw=[sum(S[i][j]*factorial(j)*mom[j] for j in range(i+1)) for i in range(7)]
            mean=F(mom[1],n) if n else None
            central=sum(C(6,i)*(-mean)**(6-i)*F(raw[i],n) for i in range(7)) if n else None
            if n:assert central==sum(F(c,n)*(m-mean)**6 for m,c in f) and central>=0
            out.append(dict(loss_count=k,feasible=str(n),sixth_binomial_incidence=str(mom[6]),conditional_sixth_central_moment=None if central is None else str(central)))
        return out
    a=rows(z["active_cardinality_multiplicity_rows"],lo["active_rows"],third["active_rows"],fourth["active_rows"],fifth["active_rows"],A,0)
    full=rows(z["full_cardinality_multiplicity_rows"],lo["full_rows"],third["full_rows"],fourth["full_rows"],fifth["full_rows"],A+I,I)
    for r in full:
        k=r["loss_count"];assert int(r["sixth_binomial_incidence"])==sum(int(x["sixth_binomial_incidence"])*C(I,k-x["loss_count"]) for x in a)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],maximal_support_count=len(supports),support_sextuple_count=sum(hist[6].values()),compressed_dp_updates=updates,distinct_intersection_masks_by_order=[len(d) for d in D],active_sixth_intersection_size_histogram=hist[6],stirling_rows=S,active_rows=a,full_rows=full,sixth_moment_matches=len(a)+len(full),prior_lower_moment_matches=6*(len(a)+len(full)),convolution_checks=len(full),active_sixth_total=str(sum(int(r["sixth_binomial_incidence"]) for r in a)),full_sixth_total=str(sum(int(r["sixth_binomial_incidence"]) for r in full)),scope="ordinary synthetic exact compressed intersection recurrence, sixth-binomial and central moments conditional on positive feasible count; not physical resilience, actual probability, sensing or cost")

def exact_extension_transform_inversion():
    import hashlib
    from pathlib import Path
    from math import comb
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    prior=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]];assert len(set(supports))==160
    original=bytearray(1<<A)
    for x in supports:original[x]=1
    z=list(original);adds=0
    for j in range(A):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):z[x]+=z[x+step];adds+=1
    assert sum(z)==int(prior["active_extension_incidence"]) and z[0]==160
    recovered=z.copy();subtracts=0
    for j in range(A-1,-1,-1):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):recovered[x]-=recovered[x+step];subtracts+=1
    assert recovered==list(original)
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    def invert(table,N):
        rows=[];checks=0
        for k in range(N+1):
            d={m:int(n) for j,m,n in table if j==k}
            top=max(d,default=0);t=[sum(C(m,j)*n for m,n in d.items()) for j in range(top+1)]
            restored=[0]*(top+1)
            for j in range(top,-1,-1):
                restored[j]=t[j]-sum(C(m,j)*restored[m] for m in range(j+1,top+1))
                checks+=1
            assert all(v==d.get(j,0) for j,v in enumerate(restored))
            rows.append(dict(loss_count=k,maximum_multiplicity=top,binomial_incidence_coefficients=[str(n) for n in t],recovered_nonzero_counts=[[j,str(v)] for j,v in enumerate(restored) if v]))
        return rows,checks
    active,ac=invert(prior["active_cardinality_multiplicity_rows"],A)
    full,fc=invert(prior["full_cardinality_multiplicity_rows"],A+I)
    # Finite exact counterexample to reconstructing an arbitrary positive-integer distribution from orders 0..6.
    left={j+1:comb(7,j) for j in range(0,8,2)}
    right={j+1:comb(7,j) for j in range(1,8,2)}
    v=lambda d:[sum(C(m,j)*n for m,n in d.items()) for j in range(8)]
    l,r=v(left),v(right);assert left!=right and l[:7]==r[:7] and l[7]!=r[7]
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],active_masks_checked=len(original),zeta_additions=adds,mobius_subtractions=subtracts,recovered_nonzero_supports=sum(recovered),recovered_zero_masks=len(original)-sum(recovered),recovered_support_masks=sorted(supports),original_indicator_sha256=hashlib.sha256(original).hexdigest(),recovered_indicator_sha256=hashlib.sha256(bytes(recovered)).hexdigest(),active_factorial_inverse_rows=active,full_factorial_inverse_rows=full,factorial_inverse_coefficient_checks=ac+fc,truncation_counterexample=dict(left_counts=left,right_counts=right,left_incidence=l,right_incidence=r,equal_orders=list(range(7)),first_difference_order=7,scope="generic positive-integer multiplicity histograms; not asserted realizable by this graph"),scope="ordinary synthetic fixed20 active/36 inert and160 maximal supports, complete superset inverse and factorial transform exact reconstruction; no real sensing, physical resilience, probability or cost")

def exact_single_support_ablation():
    import hashlib
    from pathlib import Path
    from math import comb
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    prior=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    inv=read("scm-gate002-r341-next-scope-anchor-bands.json","d72a2623509d0cccd43e6853e28b796a6be3e369","exact_extension_transform_inversion")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]];assert len(set(supports))==160 and sorted(supports)==inv["recovered_support_masks"]
    z=[0]*(1<<A);owner=z.copy()
    for j,x in enumerate(supports,1):z[x]=1;owner[x]=j
    adds=0
    for j in range(A):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):z[x]+=z[x+step];owner[x]^=owner[x+step];adds+=1
    h=[[0]*(A+1) for _ in supports]
    for x,n in enumerate(z):
        if n==1:
            j=owner[x]-1;assert 0<=j<len(supports) and x&supports[j]==x
            h[j][x.bit_count()]+=1
    # Independent direct enumeration of submasks of each support.
    direct=[0]*(1<<A);direct_owner=direct.copy();checks=0
    for j,sp in enumerate(supports,1):
        x=sp
        while True:
            direct[x]+=1;direct_owner[x]=j;checks+=1
            if not x:break
            x=(x-1)&sp
    assert direct==z and all(n!=1 or owner[x]==direct_owner[x] for x,n in enumerate(z))
    hh=[[0]*(A+1) for _ in supports]
    for x,n in enumerate(direct):
        if n==1:hh[direct_owner[x]-1][x.bit_count()]+=1
    assert hh==h
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    rows=[];clusters={}
    for j,sp in enumerate(supports):
        a=h[j];full=[sum(n*C(I,k-i) for i,n in enumerate(a)) for k in range(A+I+1)]
        total=sum(a);assert total>=1 and sum(full)==total*(1<<I)
        key=str(total);clusters[key]=clusters.get(key,0)+1
        rows.append(dict(support_id=j+1,retained_indices=p["maximal_feasible_loss_certificates"][j]["retained_indices"],active_support_size=sp.bit_count(),unique_active_coefficients=a,unique_full_coefficients=[str(n) for n in full],unique_active_loss=total,unique_full_loss=str(sum(full))))
    for k in range(A+1):assert sum(r["unique_active_coefficients"][k] for r in rows)==sum(int(n) for j,m,n in prior["active_cardinality_multiplicity_rows"] if j==k and m==1)
    for k in range(A+I+1):assert sum(int(r["unique_full_coefficients"][k]) for r in rows)==sum(int(n) for j,m,n in prior["full_cardinality_multiplicity_rows"] if j==k and m==1)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],support_count=len(supports),active_masks_checked=len(z),zeta_additions=adds,zeta_owner_xors=adds,direct_submask_checks=checks,unique_active_total=sum(r["unique_active_loss"] for r in rows),unique_full_total=str(sum(int(r["unique_full_loss"]) for r in rows)),unique_active_loss_clusters=clusters,min_unique_active_loss=min(r["unique_active_loss"] for r in rows),max_unique_active_loss=max(r["unique_active_loss"] for r in rows),cardinality_checks=A+1+A+I+1,rows=rows,scope="ordinary synthetic exact single maximal support removal with all others held fixed; loss counts of unique submasks only, no actual probability, sensing, cost or physical resilience")

def exact_pair_support_ablation():
    import hashlib
    from pathlib import Path
    from math import comb
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    prior=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    single=read("scm-gate002-r342-next-anchor-lineage-bands.json","2351272276163d5c66357aa6c9ebec18f53a391c","exact_single_support_ablation")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]];assert len(set(supports))==160
    z=[0]*(1<<A)
    for j,x in enumerate(supports):z[x]=1<<j
    ors=0
    for j in range(A):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):z[x]|=z[x+step];ors+=1
    direct=[0]*(1<<A);checks=0
    for j,sp in enumerate(supports):
        x=sp
        while True:
            direct[x]|=1<<j;checks+=1
            if not x:break
            x=(x-1)&sp
    assert direct==z
    singles=[[0]*(A+1) for _ in supports];pairs={}
    for x,n in enumerate(z):
        m=n.bit_count()
        if m==1:singles[n.bit_length()-1][x.bit_count()]+=1
        if m==2:
            a=n&-n;b=n^a;key=(a.bit_length(),b.bit_length())
            h=pairs.setdefault(key,[0]*(A+1));h[x.bit_count()]+=1
    assert singles==[r["unique_active_coefficients"] for r in single["rows"]]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    for k in range(A+1):assert sum(h[k] for h in pairs.values())==sum(int(n) for j,m,n in prior["active_cardinality_multiplicity_rows"] if j==k and m==2)
    interactions=[];hist2=[sum(h[k] for h in pairs.values()) for k in range(A+1)]
    for (a,b),h in sorted(pairs.items()):
        f=[sum(n*C(I,k-i) for i,n in enumerate(h)) for k in range(A+I+1)]
        interactions.append(dict(support_ids=[a,b],active_exact_two_coefficients=h,full_exact_two_coefficients=[str(n) for n in f],active_exact_two_total=sum(h)))
    rows=[];clusters={};aggregate=[0]*(A+1)
    for a,b in combinations(range(1,161),2):
        h=pairs.get((a,b),[0]*(A+1));extra=sum(h)
        co=[x+y+v for x,y,v in zip(singles[a-1],singles[b-1],h)]
        total=sum(co);clusters[total]=clusters.get(total,0)+1
        for k,n in enumerate(co):aggregate[k]+=n
        rows.append([a,b,total,extra])
    assert len(rows)==12720
    for k in range(A+1):assert aggregate[k]==159*sum(h[k] for h in singles)+hist2[k]
    for k in range(A+I+1):
        full=sum(n*C(I,k-i) for i,n in enumerate(hist2))
        assert full==sum(int(n) for j,m,n in prior["full_cardinality_multiplicity_rows"] if j==k and m==2)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],support_count=160,active_masks_checked=len(z),zeta_owner_union_updates=ors,direct_submask_checks=checks,pair_count=len(rows),exact_two_owner_masks=sum(hist2),nonzero_interaction_pairs=len(pairs),min_active_pair_loss=min(r[2] for r in rows),max_active_pair_loss=max(r[2] for r in rows),sum_active_pair_loss=sum(r[2] for r in rows),pair_loss_clusters=clusters,aggregate_active_pair_loss_coefficients=aggregate,aggregate_full_pair_loss_coefficients=[str(sum(n*C(I,k-i) for i,n in enumerate(aggregate))) for k in range(A+I+1)],pair_rows_schema=["support_a","support_b","active_total_lost","active_exact_two_interaction"],pair_rows=rows,nonzero_interactions=interactions,coefficient_reconstruction="pair active/full coefficient = R342 singleton a + R342 singleton b + matching interaction coefficient, absent interaction zero; all full totals equal active total times 2^36",scope="ordinary synthetic exact paired maximal support removal, fixed other158 supports; additive singleton plus exactly-two owner interaction, no actual sensing, physical resilience, probability or cost")

def exact_triple_support_ablation():
    import hashlib
    from pathlib import Path
    from math import comb
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    prior=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    single=read("scm-gate002-r342-next-anchor-lineage-bands.json","2351272276163d5c66357aa6c9ebec18f53a391c","exact_single_support_ablation")
    pair=read("scm-gate002-r343-next-lineage-scope-bands.json","c6f53fa1d31a2614e61bfa9ae2f9654c2019176d","exact_pair_support_ablation")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]];assert len(set(supports))==160
    z=[0]*(1<<A)
    for j,x in enumerate(supports):z[x]=1<<j
    ors=0
    for j in range(A):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):z[x]|=z[x+step];ors+=1
    direct=[0]*(1<<A);checks=0
    for j,sp in enumerate(supports):
        x=sp
        while True:
            direct[x]|=1<<j;checks+=1
            if not x:break
            x=(x-1)&sp
    assert direct==z
    groups=[{}, {}, {}, {}]
    for x,n in enumerate(z):
        m=n.bit_count()
        if not 1<=m<=3:continue
        ids=[]
        while n:
            a=n&-n;ids.append(a.bit_length());n^=a
        h=groups[m].setdefault(tuple(ids),[0]*(A+1));h[x.bit_count()]+=1
    assert groups[1]=={(r["support_id"],):r["unique_active_coefficients"] for r in single["rows"]}
    assert groups[2]=={tuple(r["support_ids"]):r["active_exact_two_coefficients"] for r in pair["nonzero_interactions"]}
    hist=[None]+[[sum(h[k] for h in g.values()) for k in range(A+1)] for g in groups[1:]]
    for m in range(1,4):
        for k in range(A+1):assert hist[m][k]==sum(int(n) for j,l,n in prior["active_cardinality_multiplicity_rows"] if j==k and l==m)
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    triples=[dict(support_ids=key,active_exact_three_coefficients=h,active_exact_three_total=sum(h)) for key,h in sorted(groups[3].items())]
    sums=[None]+[{key:sum(h) for key,h in g.items()} for g in groups[1:]]
    clusters={};minv=None;maxv=None;minids=[];maxids=[];total=0;count=0
    for a,b,c in combinations(range(1,161),3):
        ids=(a,b,c)
        value=sums[1][(a,)]+sums[1][(b,)]+sums[1][(c,)]+sum(sums[2].get(key,0) for key in ((a,b),(a,c),(b,c)))+sums[3].get(ids,0)
        clusters[value]=clusters.get(value,0)+1;total+=value;count+=1
        if minv is None or value<minv:minv=value;minids=[]
        if value==minv:minids.append(ids)
        if maxv is None or value>maxv:maxv=value;maxids=[]
        if value==maxv:maxids.append(ids)
    assert count==669920
    aggregate=[C(159,2)*hist[1][k]+158*hist[2][k]+hist[3][k] for k in range(A+1)]
    assert sum(aggregate)==total
    full3=[sum(n*C(I,k-i) for i,n in enumerate(hist[3])) for k in range(A+I+1)]
    assert full3==[sum(int(n) for j,l,n in prior["full_cardinality_multiplicity_rows"] if j==k and l==3) for k in range(A+I+1)]
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],support_count=160,active_masks_checked=len(z),zeta_owner_union_updates=ors,direct_submask_checks=checks,triple_count=count,exact_three_owner_masks=sum(hist[3]),nonzero_triple_interaction_sets=len(groups[3]),min_active_triple_loss=minv,max_active_triple_loss=maxv,minimal_loss_triple_count=len(minids),maximal_loss_triple_count=len(maxids),minimum_lex_triple=minids[0],maximum_lex_triple=maxids[0],sum_active_triple_loss=total,triple_loss_clusters=clusters,aggregate_active_triple_loss_coefficients=aggregate,aggregate_full_triple_loss_coefficients=[str(sum(n*C(I,k-i) for i,n in enumerate(aggregate))) for k in range(A+I+1)],exact_three_active_coefficients=hist[3],exact_three_full_coefficients=[str(n) for n in full3],nonzero_triple_interactions=triples,coefficient_reconstruction="R342 singleton coefficients plus R343 sparse pair coefficients plus matching exact-three interaction; inert convolution gives full coefficients; no individual triple stdout beyond sparse interactions, aggregate histogram and lex extrema",scope="ordinary synthetic exact removal of three designated supports from fixed160, other157 held; no actual probability, sensing, physical resilience or cost")

def exact_fourth_support_ablation():
    import hashlib
    from pathlib import Path
    from math import comb
    from itertools import combinations
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    prior=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    single=read("scm-gate002-r342-next-anchor-lineage-bands.json","2351272276163d5c66357aa6c9ebec18f53a391c","exact_single_support_ablation")
    pair=read("scm-gate002-r343-next-lineage-scope-bands.json","c6f53fa1d31a2614e61bfa9ae2f9654c2019176d","exact_pair_support_ablation")
    triple=read("scm-gate002-r344-next-scope-anchor-bands.json","cdcfb1158423c35c197a4e0f11651aa340eef275","exact_triple_support_ablation")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);assert A==20 and I==36
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    supports=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    assert len(set(supports))==160
    z=[0]*(1<<A)
    for j,x in enumerate(supports):z[x]=1<<j
    ors=0
    for j in range(A):
        step=1<<j
        for a in range(0,1<<A,2*step):
            for x in range(a,a+step):z[x]|=z[x+step];ors+=1
    direct=[0]*(1<<A);checks=0
    for j,sp in enumerate(supports):
        x=sp
        while True:
            direct[x]|=1<<j;checks+=1
            if not x:break
            x=(x-1)&sp
    assert direct==z
    groups=[{} for _ in range(5)]
    for x,n in enumerate(z):
        m=n.bit_count()
        if not 1<=m<=4:continue
        ids=[]
        while n:
            a=n&-n;ids.append(a.bit_length());n^=a
        h=groups[m].setdefault(tuple(ids),[0]*(A+1));h[x.bit_count()]+=1
    assert groups[1]=={(r["support_id"],):r["unique_active_coefficients"] for r in single["rows"]}
    assert groups[2]=={tuple(r["support_ids"]):r["active_exact_two_coefficients"] for r in pair["nonzero_interactions"]}
    assert groups[3]=={tuple(r["support_ids"]):r["active_exact_three_coefficients"] for r in triple["nonzero_triple_interactions"]}
    hist=[None]+[[sum(h[k] for h in g.values()) for k in range(A+1)] for g in groups[1:]]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    full=[]
    for m in range(1,5):
        for k in range(A+1):assert hist[m][k]==sum(int(n) for j,l,n in prior["active_cardinality_multiplicity_rows"] if j==k and l==m)
        f=[sum(n*C(I,k-i) for i,n in enumerate(hist[m])) for k in range(A+I+1)]
        assert f==[sum(int(n) for j,l,n in prior["full_cardinality_multiplicity_rows"] if j==k and l==m) for k in range(A+I+1)];full.append(f)
    factors=[C(159,3),C(158,2),157,1]
    aggregate=[sum(v*hist[m][k] for m,v in enumerate(factors,1)) for k in range(A+1)]
    aggfull=[sum(n*C(I,k-i) for i,n in enumerate(aggregate)) for k in range(A+I+1)]
    assert aggfull==[sum(v*full[m][k] for m,v in enumerate(factors)) for k in range(A+I+1)]
    assert sum(aggregate)==C(159,3)*30192+C(158,2)*68160+157*1456+sum(hist[4])
    quartets=[dict(support_ids=key,active_exact_four_coefficients=h,active_exact_four_total=sum(h)) for key,h in sorted(groups[4].items())]
    probes={(1,2,3,4),(1,2,159,160),(37,40,46,47),(157,158,159,160)}
    if quartets:probes.add(tuple(quartets[0]["support_ids"]));probes.add(tuple(quartets[-1]["support_ids"]))
    witnesses=[]
    for ids in sorted(probes):
        key=sum(1<<(i-1) for i in ids)
        witness=[0]*(A+1)
        for x,n in enumerate(direct):
            if n and n&key==n:witness[x.bit_count()]+=1
        recovered=[0]*(A+1)
        for m in range(1,5):
            for t in combinations(ids,m):
                for k,n in enumerate(groups[m].get(t,[0]*(A+1))):recovered[k]+=n
        assert recovered==witness
        witnesses.append(dict(support_ids=ids,active_loss_coefficients=recovered,active_loss_total=sum(recovered)))
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],support_count=160,active_masks_checked=len(z),zeta_owner_union_updates=ors,direct_submask_checks=checks,quartet_domain_count=C(160,4),all_quartets_materialized=False,exact_four_owner_masks=sum(hist[4]),nonzero_four_interaction_sets=len(groups[4]),exact_four_active_coefficients=hist[4],exact_four_full_coefficients=[str(n) for n in full[3]],nonzero_four_interactions=quartets,aggregate_combination_factors=factors,aggregate_active_quartet_loss_coefficients=aggregate,aggregate_full_quartet_loss_coefficients=[str(n) for n in aggfull],sum_active_quartet_loss=str(sum(aggregate)),sum_full_quartet_loss=str(sum(aggfull)),cardinality_checks=4*(A+1+A+I+1),direct_quartet_probe_checks=len(witnesses),quartet_probe_results=witnesses,coefficient_reconstruction="R342 singleton + R343 pair + R344 triple + matching sparse exact-four interaction; full via inert36 convolution",scope="ordinary synthetic exact aggregate all four-support removals on fixed160 supports by sparse owner-size class. No physical resilience, actual probability, sensing or cost")

def exact_all_order_support_ablation():
    import hashlib
    from pathlib import Path
    from math import comb
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r334-next-lineage-scope-bands.json","c0af723a9a1a5b4029d50415e1f10626699f6c0e","exact_maximal_feasible_loss_sets")
    z=read("scm-gate002-r335-next-scope-anchor-bands.json","fdc68c450c6bafcb6e616dd225452c006167b060","exact_maximal_extension_multiplicity")
    pair=read("scm-gate002-r343-next-lineage-scope-bands.json","c6f53fa1d31a2614e61bfa9ae2f9654c2019176d","exact_pair_support_ablation")
    triple=read("scm-gate002-r344-next-scope-anchor-bands.json","cdcfb1158423c35c197a4e0f11651aa340eef275","exact_triple_support_ablation")
    fourth=read("scm-gate002-r345-next-anchor-lineage-bands.json","bf1602ef3155481ee756f9de9e02e0d978c9df20","exact_fourth_support_ablation")
    A=len(p["active_indices"]);I=len(p["inert_indices"]);N=len(p["maximal_feasible_loss_certificates"]);assert (A,I,N)==(20,36,160)
    mask=lambda z:sum(1<<p["active_indices"].index(i) for i in z)
    support=[mask(x["active_loss_indices"]) for x in p["maximal_feasible_loss_certificates"]]
    owner=[0]*(1<<A);visits=0
    for s in support:
        x=s
        while True:
            owner[x]+=1;visits+=1
            if not x:break
            x=(x-1)&s
    m=[[0]*(N+1) for _ in range(A+1)]
    for x,n in enumerate(owner):
        if n:m[x.bit_count()][n]+=1
    assert [[i,j,str(v)] for i,row in enumerate(m) for j,v in enumerate(row) if v]==z["active_cardinality_multiplicity_rows"]
    full=[[0]*(N+1) for _ in range(A+I+1)]
    for i,j,n in z["full_cardinality_multiplicity_rows"]:full[i][j]=int(n)
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    T=[[C(N-j,k-j) for j in range(N+1)] for k in range(N+1)]
    V=[[(-1)**(k-j)*T[k][j] if j<=k else 0 for j in range(N+1)] for k in range(N+1)]
    def transform(row):
        result=[sum(v*row[j] for j,v in enumerate(t) if v and row[j]) for t in T]
        recovered=[sum(v*result[j] for j,v in enumerate(t) if v and result[j]) for t in V]
        assert recovered==row
        return result
    a=[transform(row) for row in m];f=[transform(row) for row in full]
    for k in range(N+1):
        assert all(f[i][k]==sum(row[k]*C(I,i-j) for j,row in enumerate(a)) for i in range(A+I+1))
    assert [row[2] for row in a]==pair["aggregate_active_pair_loss_coefficients"]
    assert [row[3] for row in a]==triple["aggregate_active_triple_loss_coefficients"]
    assert [row[4] for row in a]==fourth["aggregate_active_quartet_loss_coefficients"]
    totals=[sum(row[k] for row in a) for k in range(N+1)]
    fulltot=[sum(row[k] for row in f) for k in range(N+1)]
    assert totals[0]==0 and totals[-1]==sum(map(sum,m)) and all(y==x*(1<<I) for x,y in zip(totals,fulltot))
    assert totals[1]==int(z["unique_extension_full_subsets"])//(1<<I)
    for k in range(N+1):
        assert 0<=totals[k]<=totals[-1]*C(N,k)
    return dict(active_indices=p["active_indices"],inert_indices=p["inert_indices"],support_count=N,active_owner_masks_checked=len(owner),direct_submask_visits=visits,ablation_order_domain=list(range(N+1)),owner_multiplicity_totals=[sum(row[j] for row in m) for j in range(N+1)],active_aggregate_coefficients_by_cardinality=[[str(v) for v in row] for row in a],active_aggregate_loss_totals=[str(v) for v in totals],full_aggregate_loss_totals=[str(v) for v in fulltot],full_aggregate_coefficients_sha256=hashlib.sha256(json.dumps([[str(v) for v in row] for row in f],separators=(",",":")).encode()).hexdigest(),full_coefficient_reconstruction="for full cardinality i and order k sum active coefficients at j,k times C(36,i-j)",forward_inverse_formula="A_k=sum_j C(160-j,k-j)m_j; m_k=sum_j (-1)^(k-j)C(160-j,k-j)A_j for j<=k",inverse_coefficient_matches=(A+1+A+I+1)*(N+1),full_convolution_matches=(A+I+1)*(N+1),prior_aggregate_checks=3*(A+1),all_support_removal_subsets_materialized=False,scope="ordinary synthetic exact all-order aggregate of support-removal lost coverage counts on fixed160 maximal supports, not measured probability, sensing, physical resilience or cost")

def exact_ablation_inverse_sensitivity():
    import hashlib
    from pathlib import Path
    from math import comb
    def read(name,sha,key):
        raw=(Path(__file__).resolve().parent.parent/"results"/name).read_bytes()
        assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()==sha
        return json.loads(raw)[key]
    p=read("scm-gate002-r346-next-lineage-scope-bands.json","bfdc6b19e69b4bbf7b13c7fc51c5604da2e28847","exact_all_order_support_ablation")
    N=p["support_count"];assert N==160
    a=list(map(int,p["active_aggregate_loss_totals"]));m=p["owner_multiplicity_totals"]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    T=[[C(N-j,k-j) for j in range(N+1)] for k in range(N+1)]
    V=[[(-1)**(k-j)*T[k][j] if j<=k else 0 for j in range(N+1)] for k in range(N+1)]
    apply=lambda M,x:[sum(c*v for c,v in zip(row,x)) for row in M]
    assert apply(T,m)==a and apply(V,a)==m
    rows=[]
    for k in range(1,N+1):
        norm=sum(abs(v) for v in V[k][1:]);assert norm==C(N,k-1)
        plus=[0]+[1 if v>0 else -1 if v<0 else 0 for v in V[k][1:]]
        minus=[-v for v in plus]
        up=sum(v*x for v,x in zip(V[k],plus));down=sum(v*x for v,x in zip(V[k],minus))
        assert up==norm and down==-norm
        rows.append(dict(owner_order=k,signed_unit_box_inverse_l1_norm=str(norm),positive_extremum=str(up),negative_extremum=str(down),witness_nonzero_coordinates=k))
    maxnorm=max(int(r["signed_unit_box_inverse_l1_norm"]) for r in rows);arg=[r["owner_order"] for r in rows if int(r["signed_unit_box_inverse_l1_norm"])==maxnorm]
    assert arg==[81]
    cases=[]
    for k in (1,40,81,120,160):
        plus=[0]+[1 if v>0 else -1 if v<0 else 0 for v in V[k][1:]]
        for sign in (1,-1):
            delta=[sign*v for v in plus];dm=apply(V,delta)
            assert apply(T,dm)==delta
            recovered=[u+v for u,v in zip(m,dm)]
            negatives=[i for i,v in enumerate(recovered) if v<0]
            cases.append(dict(target_owner_order=k,sign=sign,input_delta=delta,target_recovered_count_change=str(dm[k]),negative_recovered_count_indices=negatives,nonnegative_feasible_histogram=not negatives,exact_forward_roundtrip=True))
    return dict(support_count=N,formal_input_constraint="delta A0=0, all other coordinates independently in [-1,1], signed perturbation not restricted to feasible count vectors",inverse_rows=rows,row_norm_matches=len(rows),signed_extremum_witness_checks=2*len(rows),maximum_row_l1_norm=str(maxnorm),maximum_row_indices=arg,baseline_owner_and_aggregate_match=True,adverse_perturbation_cases=cases,selected_forward_roundtrip_checks=len(cases),scope="ordinary synthetic exact signed mathematical inverse amplification for fixed160-dimensional removal aggregate, unconstrained directions need not be nonnegative feasible owner counts. No physical resilience, actual probability, sensing or cost")

def exact_admissible_owner_transfer():
    import hashlib
    from pathlib import Path
    from math import comb
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r346-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="bfdc6b19e69b4bbf7b13c7fc51c5604da2e28847"
    p=json.loads(raw)["exact_all_order_support_ablation"]
    N=p["support_count"];m=p["owner_multiplicity_totals"];a=list(map(int,p["active_aggregate_loss_totals"]))
    assert N==160 and m[0]==0 and sum(m)==214650
    occupied=[j for j in range(1,N+1) if m[j]>0]
    pairs=[(j,l) for j in occupied for l in range(1,N+1) if j!=l]
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    T=[[C(N-j,k-j) for j in range(N+1)] for k in range(N+1)]
    V=[[(-1)**(k-j)*T[k][j] if j<=k else 0 for j in range(N+1)] for k in range(N+1)]
    apply=lambda M,x:[sum(c*v for c,v in zip(row,x)) for row in M]
    assert apply(T,m)==a and apply(V,a)==m
    rows=[];checks=0
    for k,t in enumerate(T):
        vals=[t[l]-t[j] for j,l in pairs];checks+=len(vals)
        lo=min(vals);hi=max(vals)
        assert all(t[j]>=t[j+1] for j in range(1,N))
        assert lo==t[N]-t[min(occupied)] and hi==t[1]-t[max(occupied)]
        # Endpoints can tie when coefficients vanish; exact lex pair retained.
        i=vals.index(lo);j=vals.index(hi)
        rows.append(dict(ablation_order=k,minimum_aggregate_change=str(lo),maximum_aggregate_change=str(hi),minimum_ties=vals.count(lo),maximum_ties=vals.count(hi),minimum_lex_transfer=pairs[i],maximum_lex_transfer=pairs[j]))
    assert all(l-j!=0 for j,l in pairs)
    probes=[]
    for k in (0,1,2,40,80,81,120,159,160):
        for which in ("minimum","maximum"):
            j,l=rows[k][which+"_lex_transfer"];dm=[0]*(N+1);dm[j]-=1;dm[l]+=1
            mm=[x+y for x,y in zip(m,dm)];assert min(mm)>=0 and sum(mm)==sum(m)
            delta=apply(T,dm);assert apply(V,delta)==dm
            assert delta[k]==int(rows[k][which+"_aggregate_change"])
            probes.append(dict(ablation_order=k,extremum=which,transfer=[j,l],first_incidence_change=l-j,exact_forward_inverse=True))
    return dict(support_count=N,baseline_total_owner_counts=sum(m),baseline_first_incidence=sum(j*n for j,n in enumerate(m)),positive_source_orders=occupied,admissible_one_unit_transfer_count=len(pairs),all_order_transfer_checks=checks,monotone_endpoint_checks=len(rows),rows=rows,explicit_forward_inverse_probes=probes,nontrivial_transfers_preserving_first_incidence=0,scope="ordinary synthetic exact nonnegative integer owner histogram one-unit transfer with fixed total only; arbitrary destination and positive-count source. Not necessarily realizable by fixed graph; no actual probability, sensing, physical resilience or cost")

def exact_balanced_two_unit_owner_transfer():
    import hashlib
    from pathlib import Path
    from math import comb
    from itertools import combinations_with_replacement
    raw=(Path(__file__).resolve().parent.parent/"results"/"scm-gate002-r346-next-lineage-scope-bands.json").read_bytes()
    assert hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()=="bfdc6b19e69b4bbf7b13c7fc51c5604da2e28847"
    p=json.loads(raw)["exact_all_order_support_ablation"]
    N=p["support_count"];m=p["owner_multiplicity_totals"];base=list(map(int,p["active_aggregate_loss_totals"]))
    assert N==160 and m[0]==0 and sum(m)==214650
    occupied=[j for j in range(1,N+1) if m[j]>0]
    donors=[(a,b) for a,b in combinations_with_replacement(occupied,2) if a!=b or m[a]>=2]
    groups=[];pairs=[]
    for a,b in donors:
        M=a+b;dest=[(c,M-c) for c in range(max(1,M-N),M//2+1) if (c,M-c)!=(a,b)]
        if not dest:continue
        groups.append(((a,b),dest))
        pairs.extend((a,b,c,d) for c,d in dest)
    assert len(pairs)==16333
    C=lambda n,k:comb(n,k) if 0<=k<=n else 0
    T=[[C(N-j,k-j) for j in range(N+1)] for k in range(N+1)]
    V=[[(-1)**(k-j)*T[k][j] if j<=k else 0 for j in range(N+1)] for k in range(N+1)]
    apply=lambda M,x:[sum(c*v for c,v in zip(row,x)) for row in M]
    assert apply(T,m)==base and apply(V,base)==m
    rows=[];checks=0;certificate=0
    for k,t in enumerate(T):
        vals=[t[c]+t[d]-t[a]-t[b] for a,b,c,d in pairs];checks+=len(vals)
        lo=min(vals);hi=max(vals)
        assert all(t[j]-2*t[j+1]+t[j+2]>=0 for j in range(1,N-1))
        low=[];high=[]
        for (a,b),dest in groups:
            offset=t[a]+t[b]
            low.append(t[dest[-1][0]]+t[dest[-1][1]]-offset)
            high.append(t[dest[0][0]]+t[dest[0][1]]-offset)
            certificate+=1
        assert lo==min(low) and hi==max(high)
        rows.append(dict(ablation_order=k,minimum_aggregate_change=str(lo),maximum_aggregate_change=str(hi),minimum_ties=vals.count(lo),maximum_ties=vals.count(hi),minimum_lex_transfer=pairs[vals.index(lo)],maximum_lex_transfer=pairs[vals.index(hi)]))
    probes=[]
    for k in (0,1,2,40,80,81,120,159,160):
        for which in ("minimum","maximum"):
            a,b,c,d=rows[k][which+"_lex_transfer"];dm=[0]*(N+1)
            for j in (a,b):dm[j]-=1
            for j in (c,d):dm[j]+=1
            mm=[x+y for x,y in zip(m,dm)];assert min(mm)>=0 and sum(dm)==0 and sum(j*n for j,n in enumerate(dm))==0
            delta=apply(T,dm);assert apply(V,delta)==dm
            assert delta[k]==int(rows[k][which+"_aggregate_change"])
            probes.append(dict(ablation_order=k,extremum=which,transfer=[a,b,c,d],exact_total_first_preservation=True,exact_forward_inverse=True))
    return dict(support_count=N,baseline_total_owner_counts=sum(m),baseline_first_incidence=sum(j*n for j,n in enumerate(m)),eligible_donor_multisets=len(donors),donor_multisets_with_changed_destination=len(groups),admissible_balanced_two_unit_transfer_count=len(pairs),all_order_transfer_checks=checks,convex_endpoint_certificate_checks=certificate,rows=rows,explicit_forward_inverse_probes=probes,scope="ordinary synthetic exact nonnegative integer owner histogram two-unit transfer preserving fixed total and first incidence, donor multiplicity enforced; arbitrary destination not necessarily realizable by fixed graph. No actual probability, sensing, physical resilience or cost")

def packet(include_methods=True):
    out=[];source=[]
    for g,it in itertools.groupby(sorted(prior()["rows"],key=group_key),key=group_key):
        source_rows=list(it);ctx={"group":list(g),"domain":"ordinary-synthetic","source":"R151","revision":151}
        base=[{"payload":x,"margin":margins(x),"context_pin":pin(ctx)} for x in source_rows]
        expected={key(x["payload"]):(x["margin"],pin(x["payload"])) for x in base}
        d={"source":"R151","context":ctx,"context_lineage":pin({"prior":ctx,"revision":172}),"context_chain":pin({"prior_lineage":pin({"prior":ctx,"revision":172}),"source":"R151","revision":173}),"payloads":sorted([v[1] for v in expected.values()])};d["context_frame"]=pin({"chain":d["context_chain"],"scope":"ordinary-synthetic","revision":174});d["frame_manifest"]=pin({"frame":d["context_frame"],"payloads":d["payloads"],"revision":175});d["payload_count"]=len(expected);d["payload_count_pin"]=pin({"manifest":d["frame_manifest"],"count":len(expected)});d["count_scope_pin"]=pin({"context":ctx,"count_pin":d["payload_count_pin"],"source":"R151","revision":178});d["count_lineage_pin"]=pin({"prior_scope":d["count_scope_pin"],"group":ctx["group"],"count_type":"int","revision":179});d["count_expected_pin"]=pin({"lineage":d["count_lineage_pin"],"count":len(expected),"source":"R151","revision":180});d["expected_lineage_pin"]=pin({"prior_expected":d["count_expected_pin"],"type":"int","group":ctx["group"],"revision":181});d["expected_scope_pin"]=pin({"lineage":d["expected_lineage_pin"],"count":len(expected),"type":"int","source":"R151","domain":ctx["domain"],"revision":182});d["expected_ancestry_pin"]=pin({"prior_scope":d["expected_scope_pin"],"previous_revision":182,"revision":183,"group":ctx["group"]});d["ancestry_scope_pin"]=pin({"ancestry":d["expected_ancestry_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":184});d["ancestry_chain_pin"]=pin({"prior_scope":d["ancestry_scope_pin"],"prior_revision":184,"next_revision":185,"source":"R151","group":ctx["group"]});d["chain_scope_pin"]=pin({"chain":d["ancestry_chain_pin"],"count":len(expected),"type":"int","domain":ctx["domain"],"revision":186});d["chain_lineage_pin"]=pin({"prior_scope":d["chain_scope_pin"],"prior_revision":186,"current_revision":187,"group":ctx["group"]});d["lineage_scope_pin"]=pin({"lineage":d["chain_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":188});d["lineage_ancestry_pin"]=pin({"prior_scope":d["lineage_scope_pin"],"prior_revision":188,"current_revision":189,"group":ctx["group"]});d["ancestry_declaration_pin"]=pin({"prior_ancestry":d["lineage_ancestry_pin"],"domain":ctx["domain"],"count":len(expected),"revision":190});d["declaration_scope_pin"]=pin({"prior_declaration":d["ancestry_declaration_pin"],"source":"R151","domain":ctx["domain"],"group":ctx["group"],"revision":191});d["declaration_lineage_pin"]=pin({"prior_scope":d["declaration_scope_pin"],"prior_revision":191,"current_revision":192,"group":ctx["group"]});d["declaration_anchor_pin"]=pin({"lineage":d["declaration_lineage_pin"],"count":len(expected),"source":"R151","domain":ctx["domain"],"revision":193});d["anchor_scope_pin"]=pin({"anchor":d["declaration_anchor_pin"],"group":ctx["group"],"count":len(expected),"type":"int","revision":194});d["anchor_lineage_pin"]=pin({"prior_scope":d["anchor_scope_pin"],"prior_revision":194,"current_revision":195,"group":ctx["group"]});d["anchor_lineage_scope_pin"]=pin({"lineage":d["anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":196});d["anchor_ancestry_pin"]=pin({"prior_scope":d["anchor_lineage_scope_pin"],"prior_revision":196,"current_revision":197,"group":ctx["group"]});d["anchor_ancestry_scope_pin"]=pin({"prior_ancestry":d["anchor_ancestry_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":198});d["anchor_ancestry_lineage_pin"]=pin({"prior_scope":d["anchor_ancestry_scope_pin"],"prior_revision":198,"current_revision":199,"group":ctx["group"]});d["ancestry_lineage_scope_pin"]=pin({"lineage":d["anchor_ancestry_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":200});d["next_ancestry_chain_pin"]=pin({"prior_scope":d["ancestry_lineage_scope_pin"],"prior_revision":200,"current_revision":201,"group":ctx["group"]});d["next_ancestry_scope_pin"]=pin({"chain":d["next_ancestry_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":202});d["next_ancestry_scope_lineage_pin"]=pin({"prior_scope":d["next_ancestry_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":202,"revision":203});d["next_lineage_declaration_pin"]=pin({"prior_lineage":d["next_ancestry_scope_lineage_pin"],"source":"R151","group":ctx["group"],"domain":ctx["domain"],"revision":204});d["next_declaration_scope_pin"]=pin({"prior_declaration":d["next_lineage_declaration_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":205});d["next_declaration_lineage_pin"]=pin({"prior_scope":d["next_declaration_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":205,"revision":206});d["next_lineage_scope_pin"]=pin({"prior_lineage":d["next_declaration_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":207});d["next_scope_ancestry_pin"]=pin({"prior_scope":d["next_lineage_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":207,"revision":208});d["next_ancestry_declaration_pin"]=pin({"prior_ancestry":d["next_scope_ancestry_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":209});d["r210_declaration_scope_pin"]=pin({"prior_declaration":d["next_ancestry_declaration_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":210});d["r211_scope_lineage_pin"]=pin({"prior_scope":d["r210_declaration_scope_pin"],"source":"R151","group":ctx["group"],"previous_revision":210,"revision":211});d["r212_lineage_anchor_pin"]=pin({"prior_lineage":d["r211_scope_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":212});d["r213_anchor_scope_pin"]=pin({"prior_anchor":d["r212_lineage_anchor_pin"],"source":"R151","group":ctx["group"],"prior_revision":212,"revision":213});d["r214_anchor_lineage_pin"]=pin({"prior_scope":d["r213_anchor_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":214});d["r215_lineage_scope_pin"]=pin({"prior_lineage":d["r214_anchor_lineage_pin"],"source":"R151","group":ctx["group"],"prior_revision":214,"revision":215});d["r216_scope_chain_pin"]=pin({"prior_scope":d["r215_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":216});d["r217_chain_lineage_pin"]=pin({"prior_chain":d["r216_scope_chain_pin"],"source":"R151","group":ctx["group"],"prior_revision":216,"revision":217});d["r218_lineage_scope_pin"]=pin({"prior_lineage":d["r217_chain_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":218});d["r219_scope_anchor_pin"]=pin({"prior_scope":d["r218_lineage_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":218,"revision":219});d["r220_anchor_lineage_pin"]=pin({"prior_anchor":d["r219_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":220});d["r221_lineage_scope_pin"]=pin({"prior_lineage":d["r220_anchor_lineage_pin"],"source":"R151","group":ctx["group"],"prior_revision":220,"revision":221});d["r222_scope_declaration_pin"]=pin({"prior_scope":d["r221_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":222});d["r223_declaration_lineage_pin"]=pin({"prior_declaration":d["r222_scope_declaration_pin"],"source":"R151","group":ctx["group"],"prior_revision":222,"revision":223});d["r224_lineage_scope_pin"]=pin({"prior_lineage":d["r223_declaration_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":224});d["r225_scope_ancestry_pin"]=pin({"prior_scope":d["r224_lineage_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":224,"revision":225});d["r226_ancestry_declaration_pin"]=pin({"prior_ancestry":d["r225_scope_ancestry_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":226});d["r227_declaration_scope_pin"]=pin({"prior_declaration":d["r226_ancestry_declaration_pin"],"source":"R151","group":ctx["group"],"prior_revision":226,"revision":227});d["r228_scope_lineage_pin"]=pin({"prior_scope":d["r227_declaration_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":228});d["r229_lineage_anchor_pin"]=pin({"prior_lineage":d["r228_scope_lineage_pin"],"source":"R151","group":ctx["group"],"prior_revision":228,"revision":229});d["r230_anchor_scope_pin"]=pin({"prior_anchor":d["r229_lineage_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":230});d["r231_scope_chain_pin"]=pin({"prior_scope":d["r230_anchor_scope_pin"],"source":"R151","group":ctx["group"],"prior_revision":230,"revision":231});d["r232_chain_lineage_pin"]=pin({"prior_chain":d["r231_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":232});d["r233_lineage_scope_pin"]=pin({"prior_lineage":d["r232_chain_lineage_pin"],"source":"R151","group":ctx["group"],"prior_revision":232,"revision":233});d["r234_scope_anchor_pin"]=pin({"prior_scope":d["r233_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":234});d["r235_anchor_lineage_pin"]=pin({"prior_anchor":d["r234_scope_anchor_pin"],"source":"R151","group":ctx["group"],"prior_revision":234,"revision":235});d["r236_lineage_anchor_pin"]=pin({"prior_lineage":d["r235_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":236});d["r237_anchor_scope_pin"]=pin({"prior_anchor":d["r236_lineage_anchor_pin"],"source":"R151","group":ctx["group"],"prior_revision":236,"revision":237});d["r238_scope_lineage_pin"]=pin({"prior_scope":d["r237_anchor_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":238});d["r239_lineage_scope_pin"]=pin({"prior_lineage":d["r238_scope_lineage_pin"],"source":"R151","group":ctx["group"],"prior_revision":238,"revision":239});d["r240_scope_anchor_pin"]=pin({"prior_scope":d["r239_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":240});d["r241_anchor_lineage_pin"]=pin({"prior_anchor":d["r240_scope_anchor_pin"],"group":ctx["group"],"source":"R151","prior_revision":240,"revision":241});d["r242_lineage_scope_pin"]=pin({"prior_lineage":d["r241_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":242});d["r243_scope_chain_pin"]=pin({"prior_scope":d["r242_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":242,"revision":243});d["r244_chain_lineage_pin"]=pin({"prior_chain":d["r243_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":244});d["r245_lineage_scope_pin"]=pin({"prior_lineage":d["r244_chain_lineage_pin"],"group":ctx["group"],"source":"R151","prior_revision":244,"revision":245});d["r246_scope_ancestry_pin"]=pin({"prior_scope":d["r245_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":246});d["r247_ancestry_chain_pin"]=pin({"prior_ancestry":d["r246_scope_ancestry_pin"],"group":ctx["group"],"source":"R151","prior_revision":246,"revision":247});d["r248_chain_scope_pin"]=pin({"prior_chain":d["r247_ancestry_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":248});d["r249_scope_lineage_pin"]=pin({"prior_scope":d["r248_chain_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":248,"revision":249});d["r250_lineage_scope_pin"]=pin({"prior_lineage":d["r249_scope_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":250});d["r251_scope_anchor_pin"]=pin({"prior_scope":d["r250_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":250,"revision":251});d["r252_anchor_scope_pin"]=pin({"prior_anchor":d["r251_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":252});d["r253_scope_chain_pin"]=pin({"prior_scope":d["r252_anchor_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":252,"revision":253});d["r254_chain_lineage_pin"]=pin({"prior_chain":d["r253_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":254});d["r255_lineage_scope_pin"]=pin({"prior_lineage":d["r254_chain_lineage_pin"],"group":ctx["group"],"source":"R151","prior_revision":254,"revision":255});d["r256_scope_anchor_pin"]=pin({"prior_scope":d["r255_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":256});d["r257_anchor_lineage_pin"]=pin({"prior_anchor":d["r256_scope_anchor_pin"],"group":ctx["group"],"source":"R151","prior_revision":256,"revision":257});d["r258_lineage_scope_pin"]=pin({"prior_lineage":d["r257_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":258});d["r259_scope_chain_pin"]=pin({"prior_scope":d["r258_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":258,"revision":259});d["r260_chain_scope_pin"]=pin({"prior_chain":d["r259_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":260});d["r261_scope_lineage_pin"]=pin({"prior_scope":d["r260_chain_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":260,"revision":261});d["r262_lineage_scope_pin"]=pin({"prior_lineage":d["r261_scope_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":262});d["r263_scope_anchor_pin"]=pin({"prior_scope":d["r262_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":262,"revision":263});d["r264_anchor_lineage_pin"]=pin({"prior_anchor":d["r263_scope_anchor_pin"],"group":ctx["group"],"source":"R151","prior_revision":263,"revision":264});d["r265_lineage_scope_pin"]=pin({"prior_lineage":d["r264_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":265});d["r266_scope_chain_pin"]=pin({"prior_scope":d["r265_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":265,"revision":266});d["r267_chain_lineage_pin"]=pin({"prior_chain":d["r266_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":267});d["r268_lineage_scope_pin"]=pin({"prior_lineage":d["r267_chain_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":268});d["r269_scope_anchor_pin"]=pin({"prior_scope":d["r268_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":268,"revision":269});d["r270_anchor_lineage_pin"]=pin({"prior_anchor":d["r269_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":270});d["r271_lineage_scope_pin"]=pin({"prior_lineage":d["r270_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":271});d["r272_scope_anchor_pin"]=pin({"prior_scope":d["r271_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":271,"revision":272});d["r273_anchor_lineage_pin"]=pin({"prior_anchor":d["r272_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":273});d["r274_lineage_scope_pin"]=pin({"prior_lineage":d["r273_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":274});d["r275_scope_anchor_pin"]=pin({"prior_scope":d["r274_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":274,"revision":275});d["r276_anchor_lineage_pin"]=pin({"prior_anchor":d["r275_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":276});d["r277_lineage_scope_pin"]=pin({"prior_lineage":d["r276_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":277});d["r278_scope_anchor_pin"]=pin({"prior_scope":d["r277_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":277,"revision":278});d["r279_anchor_lineage_pin"]=pin({"prior_anchor":d["r278_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":279});d["r280_lineage_scope_pin"]=pin({"prior_lineage":d["r279_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":280});d["r281_scope_chain_pin"]=pin({"prior_scope":d["r280_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":280,"revision":281});d["r282_chain_lineage_pin"]=pin({"prior_chain":d["r281_scope_chain_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":282});d["r283_lineage_scope_pin"]=pin({"prior_lineage":d["r282_chain_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":283});d["r284_scope_anchor_pin"]=pin({"prior_scope":d["r283_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":283,"revision":284});d["r285_anchor_lineage_pin"]=pin({"prior_anchor":d["r284_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":285});d["r286_lineage_scope_pin"]=pin({"prior_lineage":d["r285_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":286});d["r287_scope_anchor_pin"]=pin({"prior_scope":d["r286_lineage_scope_pin"],"group":ctx["group"],"source":"R151","prior_revision":286,"revision":287});d["r288_anchor_lineage_pin"]=pin({"prior_anchor":d["r287_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":288});d["r289_lineage_scope_pin"]=pin({"prior_lineage":d["r288_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":289});d["r290_scope_anchor_pin"]=pin({"prior_scope":d["r289_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":290});d["r291_anchor_lineage_pin"]=pin({"prior_anchor":d["r290_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":291});d["r292_lineage_scope_pin"]=pin({"prior_lineage":d["r291_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":292});d["r293_scope_anchor_pin"]=pin({"prior_scope":d["r292_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":293});d["r294_anchor_lineage_pin"]=pin({"prior_anchor":d["r293_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":294});d["r295_lineage_scope_pin"]=pin({"prior_lineage":d["r294_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":295});d["r296_scope_anchor_pin"]=pin({"prior_scope":d["r295_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":296});d["r297_anchor_lineage_pin"]=pin({"prior_anchor":d["r296_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":297});d["r298_lineage_scope_pin"]=pin({"prior_lineage":d["r297_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":298});d["r299_scope_anchor_pin"]=pin({"prior_scope":d["r298_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":299});d["r300_anchor_lineage_pin"]=pin({"prior_anchor":d["r299_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":300});d["r301_lineage_scope_pin"]=pin({"prior_lineage":d["r300_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":301});d["r302_scope_anchor_pin"]=pin({"prior_scope":d["r301_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":302});d["r303_anchor_lineage_pin"]=pin({"prior_anchor":d["r302_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":303});d["r304_lineage_scope_pin"]=pin({"prior_lineage":d["r303_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":304});d["r305_scope_anchor_pin"]=pin({"prior_scope":d["r304_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":305});d["r306_anchor_lineage_pin"]=pin({"prior_anchor":d["r305_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":306});d["r307_lineage_scope_pin"]=pin({"prior_lineage":d["r306_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":307});d["r308_scope_anchor_pin"]=pin({"prior_scope":d["r307_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":308});d["r309_anchor_lineage_pin"]=pin({"prior_anchor":d["r308_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":309});d["r310_lineage_scope_pin"]=pin({"prior_lineage":d["r309_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":310});d["r311_scope_anchor_pin"]=pin({"prior_scope":d["r310_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":311});d["r312_anchor_lineage_pin"]=pin({"prior_anchor":d["r311_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":312});d["r313_lineage_scope_pin"]=pin({"prior_lineage":d["r312_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":313});d["r314_scope_anchor_pin"]=pin({"prior_scope":d["r313_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":314});d["r315_anchor_lineage_pin"]=pin({"prior_anchor":d["r314_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":315});d["r316_lineage_scope_pin"]=pin({"prior_lineage":d["r315_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":316});d["r317_scope_anchor_pin"]=pin({"prior_scope":d["r316_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":317});d["r318_anchor_lineage_pin"]=pin({"prior_anchor":d["r317_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":318});d["r319_lineage_scope_pin"]=pin({"prior_lineage":d["r318_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":319});d["r320_scope_anchor_pin"]=pin({"prior_scope":d["r319_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":320});d["r321_anchor_lineage_pin"]=pin({"prior_anchor":d["r320_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":321});d["r322_lineage_scope_pin"]=pin({"prior_lineage":d["r321_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":322});d["r323_scope_anchor_pin"]=pin({"prior_scope":d["r322_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":323});d["r324_anchor_lineage_pin"]=pin({"prior_anchor":d["r323_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":324});d["r325_lineage_scope_pin"]=pin({"prior_lineage":d["r324_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":325});d["r326_scope_anchor_pin"]=pin({"prior_scope":d["r325_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":326});d["r327_anchor_lineage_pin"]=pin({"prior_anchor":d["r326_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":327});d["r328_lineage_scope_pin"]=pin({"prior_lineage":d["r327_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":328});d["r329_scope_anchor_pin"]=pin({"prior_scope":d["r328_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":329});d["r330_anchor_lineage_pin"]=pin({"prior_anchor":d["r329_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":330});d["r331_lineage_scope_pin"]=pin({"prior_lineage":d["r330_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":331});d["r332_scope_anchor_pin"]=pin({"prior_scope":d["r331_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":332});d["r333_anchor_lineage_pin"]=pin({"prior_anchor":d["r332_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":333});d["r334_lineage_scope_pin"]=pin({"prior_lineage":d["r333_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":334});d["r335_scope_anchor_pin"]=pin({"prior_scope":d["r334_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":335});d["r336_anchor_lineage_pin"]=pin({"prior_anchor":d["r335_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":336});d["r337_lineage_scope_pin"]=pin({"prior_lineage":d["r336_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":337});d["r338_scope_anchor_pin"]=pin({"prior_scope":d["r337_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":338});d["r339_anchor_lineage_pin"]=pin({"prior_anchor":d["r338_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":339});d["r340_lineage_scope_pin"]=pin({"prior_lineage":d["r339_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":340});d["r341_scope_anchor_pin"]=pin({"prior_scope":d["r340_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":341});d["r342_anchor_lineage_pin"]=pin({"prior_anchor":d["r341_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":342});d["r343_lineage_scope_pin"]=pin({"prior_lineage":d["r342_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":343});d["r344_scope_anchor_pin"]=pin({"prior_scope":d["r343_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":344});d["r345_anchor_lineage_pin"]=pin({"prior_anchor":d["r344_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":345});d["r346_lineage_scope_pin"]=pin({"prior_lineage":d["r345_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":346});d["r347_scope_anchor_pin"]=pin({"prior_scope":d["r346_lineage_scope_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":347});d["r348_anchor_lineage_pin"]=pin({"prior_anchor":d["r347_scope_anchor_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":348});d["r349_lineage_scope_pin"]=pin({"prior_lineage":d["r348_anchor_lineage_pin"],"source":"R151","domain":ctx["domain"],"count":len(expected),"revision":349});p=pin(d)
        wrong=copy.deepcopy(base);wrong[0]["context_pin"]="wrong"
        missing=copy.deepcopy(base);del missing[0]["context_pin"]
        altered=copy.deepcopy(base);altered[0]["margin"]["support"]="invalid"
        changed=copy.deepcopy(base);changed[0]["payload"]["selected_score_exact"]=["invalid","invalid"]
        cases=[("valid",d,base,"accepted"),("reordered",d,base[::-1],"accepted"),("wrong_source",dict(d,source="unknown"),base,"source-hold"),("wrong_context",dict(d,context=dict(ctx,domain="other")),base,"context-declaration-hold"),("wrong_lineage",dict(d,context_lineage="wrong"),base,"context-lineage-hold"),("missing_lineage",{k:v for k,v in d.items() if k!="context_lineage"},base,"context-lineage-hold"),("wrong_chain",dict(d,context_chain="wrong"),base,"context-chain-hold"),("missing_chain",{k:v for k,v in d.items() if k!="context_chain"},base,"context-chain-hold"),("wrong_frame",dict(d,context_frame="wrong"),base,"context-frame-hold"),("missing_frame",{k:v for k,v in d.items() if k!="context_frame"},base,"context-frame-hold"),("wrong_frame_manifest",dict(d,frame_manifest="wrong"),base,"frame-manifest-hold"),("missing_frame_manifest",{k:v for k,v in d.items() if k!="frame_manifest"},base,"frame-manifest-hold"),("wrong_count",dict(d,payload_count=2),base,"payload-count-hold"),("bool_count",dict(d,payload_count=True),base,"payload-count-type-hold"),("float_count",dict(d,payload_count=3.0),base,"payload-count-type-hold"),("string_count",dict(d,payload_count="3"),base,"payload-count-type-hold"),("missing_count",{k:v for k,v in d.items() if k!="payload_count"},base,"payload-count-missing"),("wrong_count_pin",dict(d,payload_count_pin="wrong"),base,"payload-count-pin-hold"),("missing_count_pin",{k:v for k,v in d.items() if k!="payload_count_pin"},base,"payload-count-pin-hold"),("wrong_count_scope",dict(d,count_scope_pin="wrong"),base,"count-scope-hold"),("missing_count_scope",{k:v for k,v in d.items() if k!="count_scope_pin"},base,"count-scope-hold"),("zero_count",dict(d,payload_count=0),base,"payload-count-hold"),("wrong_count_lineage",dict(d,count_lineage_pin="wrong"),base,"count-lineage-hold"),("missing_count_lineage",{k:v for k,v in d.items() if k!="count_lineage_pin"},base,"count-lineage-hold"),("wrong_count_expected",dict(d,count_expected_pin="wrong"),base,"count-expected-hold"),("missing_count_expected",{k:v for k,v in d.items() if k!="count_expected_pin"},base,"count-expected-hold"),("wrong_expected_lineage",dict(d,expected_lineage_pin="wrong"),base,"expected-lineage-hold"),("missing_expected_lineage",{k:v for k,v in d.items() if k!="expected_lineage_pin"},base,"expected-lineage-hold"),("wrong_expected_scope",dict(d,expected_scope_pin="wrong"),base,"expected-scope-hold"),("missing_expected_scope",{k:v for k,v in d.items() if k!="expected_scope_pin"},base,"expected-scope-hold"),("wrong_expected_ancestry",dict(d,expected_ancestry_pin="wrong"),base,"expected-ancestry-hold"),("missing_expected_ancestry",{k:v for k,v in d.items() if k!="expected_ancestry_pin"},base,"expected-ancestry-hold"),("wrong_ancestry_scope",dict(d,ancestry_scope_pin="wrong"),base,"ancestry-scope-hold"),("missing_ancestry_scope",{k:v for k,v in d.items() if k!="ancestry_scope_pin"},base,"ancestry-scope-hold"),("wrong_ancestry_chain",dict(d,ancestry_chain_pin="wrong"),base,"ancestry-chain-hold"),("missing_ancestry_chain",{k:v for k,v in d.items() if k!="ancestry_chain_pin"},base,"ancestry-chain-hold"),("wrong_chain_scope",dict(d,chain_scope_pin="wrong"),base,"chain-scope-hold"),("missing_chain_scope",{k:v for k,v in d.items() if k!="chain_scope_pin"},base,"chain-scope-hold"),("wrong_chain_lineage",dict(d,chain_lineage_pin="wrong"),base,"chain-lineage-hold"),("missing_chain_lineage",{k:v for k,v in d.items() if k!="chain_lineage_pin"},base,"chain-lineage-hold"),("wrong_lineage_scope",dict(d,lineage_scope_pin="wrong"),base,"lineage-scope-hold"),("missing_lineage_scope",{k:v for k,v in d.items() if k!="lineage_scope_pin"},base,"lineage-scope-hold"),("wrong_lineage_ancestry",dict(d,lineage_ancestry_pin="wrong"),base,"lineage-ancestry-hold"),("missing_lineage_ancestry",{k:v for k,v in d.items() if k!="lineage_ancestry_pin"},base,"lineage-ancestry-hold"),("wrong_ancestry_declaration",dict(d,ancestry_declaration_pin="wrong"),base,"ancestry-declaration-hold"),("missing_ancestry_declaration",{k:v for k,v in d.items() if k!="ancestry_declaration_pin"},base,"ancestry-declaration-hold"),("wrong_declaration_scope",dict(d,declaration_scope_pin="wrong"),base,"declaration-scope-hold"),("missing_declaration_scope",{k:v for k,v in d.items() if k!="declaration_scope_pin"},base,"declaration-scope-hold"),("wrong_declaration_lineage",dict(d,declaration_lineage_pin="wrong"),base,"declaration-lineage-hold"),("missing_declaration_lineage",{k:v for k,v in d.items() if k!="declaration_lineage_pin"},base,"declaration-lineage-hold"),("wrong_declaration_anchor",dict(d,declaration_anchor_pin="wrong"),base,"declaration-anchor-hold"),("missing_declaration_anchor",{k:v for k,v in d.items() if k!="declaration_anchor_pin"},base,"declaration-anchor-hold"),("wrong_anchor_scope",dict(d,anchor_scope_pin="wrong"),base,"anchor-scope-hold"),("missing_anchor_scope",{k:v for k,v in d.items() if k!="anchor_scope_pin"},base,"anchor-scope-hold"),("wrong_anchor_lineage",dict(d,anchor_lineage_pin="wrong"),base,"anchor-lineage-hold"),("missing_anchor_lineage",{k:v for k,v in d.items() if k!="anchor_lineage_pin"},base,"anchor-lineage-hold"),("wrong_anchor_lineage_scope",dict(d,anchor_lineage_scope_pin="wrong"),base,"anchor-lineage-scope-hold"),("missing_anchor_lineage_scope",{k:v for k,v in d.items() if k!="anchor_lineage_scope_pin"},base,"anchor-lineage-scope-hold"),("wrong_anchor_ancestry",dict(d,anchor_ancestry_pin="wrong"),base,"anchor-ancestry-hold"),("missing_anchor_ancestry",{k:v for k,v in d.items() if k!="anchor_ancestry_pin"},base,"anchor-ancestry-hold"),("wrong_anchor_ancestry_scope",dict(d,anchor_ancestry_scope_pin="wrong"),base,"anchor-ancestry-scope-hold"),("missing_anchor_ancestry_scope",{k:v for k,v in d.items() if k!="anchor_ancestry_scope_pin"},base,"anchor-ancestry-scope-hold"),("wrong_anchor_ancestry_lineage",dict(d,anchor_ancestry_lineage_pin="wrong"),base,"anchor-ancestry-lineage-hold"),("missing_anchor_ancestry_lineage",{k:v for k,v in d.items() if k!="anchor_ancestry_lineage_pin"},base,"anchor-ancestry-lineage-hold"),("wrong_ancestry_lineage_scope",dict(d,ancestry_lineage_scope_pin="wrong"),base,"ancestry-lineage-scope-hold"),("missing_ancestry_lineage_scope",{k:v for k,v in d.items() if k!="ancestry_lineage_scope_pin"},base,"ancestry-lineage-scope-hold"),("wrong_ancestry_chain_next",dict(d,next_ancestry_chain_pin="wrong"),base,"ancestry-chain-next-hold"),("missing_ancestry_chain_next",{k:v for k,v in d.items() if k!="next_ancestry_chain_pin"},base,"ancestry-chain-next-hold"),("wrong_next_ancestry_scope",dict(d,next_ancestry_scope_pin="wrong"),base,"next-ancestry-scope-hold"),("missing_next_ancestry_scope",{k:v for k,v in d.items() if k!="next_ancestry_scope_pin"},base,"next-ancestry-scope-hold"),("wrong_next_ancestry_scope_lineage",dict(d,next_ancestry_scope_lineage_pin="wrong"),base,"next-ancestry-scope-lineage-hold"),("missing_next_ancestry_scope_lineage",{k:v for k,v in d.items() if k!="next_ancestry_scope_lineage_pin"},base,"next-ancestry-scope-lineage-hold"),("wrong_next_lineage_declaration",dict(d,next_lineage_declaration_pin="wrong"),base,"next-lineage-declaration-hold"),("missing_next_lineage_declaration",{k:v for k,v in d.items() if k!="next_lineage_declaration_pin"},base,"next-lineage-declaration-hold"),("wrong_next_declaration_scope",dict(d,next_declaration_scope_pin="wrong"),base,"next-declaration-scope-hold"),("missing_next_declaration_scope",{k:v for k,v in d.items() if k!="next_declaration_scope_pin"},base,"next-declaration-scope-hold"),("wrong_next_declaration_lineage",dict(d,next_declaration_lineage_pin="wrong"),base,"next-declaration-lineage-hold"),("missing_next_declaration_lineage",{k:v for k,v in d.items() if k!="next_declaration_lineage_pin"},base,"next-declaration-lineage-hold"),("wrong_next_lineage_scope",dict(d,next_lineage_scope_pin="wrong"),base,"next-lineage-scope-hold"),("missing_next_lineage_scope",{k:v for k,v in d.items() if k!="next_lineage_scope_pin"},base,"next-lineage-scope-hold"),("wrong_next_scope_ancestry",dict(d,next_scope_ancestry_pin="wrong"),base,"next-scope-ancestry-hold"),("missing_next_scope_ancestry",{k:v for k,v in d.items() if k!="next_scope_ancestry_pin"},base,"next-scope-ancestry-hold"),("wrong_next_ancestry_declaration",dict(d,next_ancestry_declaration_pin="wrong"),base,"next-ancestry-declaration-hold"),("missing_next_ancestry_declaration",{k:v for k,v in d.items() if k!="next_ancestry_declaration_pin"},base,"next-ancestry-declaration-hold"),("wrong_r210_declaration_scope",dict(d,r210_declaration_scope_pin="wrong"),base,"r210-declaration-scope-hold"),("missing_r210_declaration_scope",{k:v for k,v in d.items() if k!="r210_declaration_scope_pin"},base,"r210-declaration-scope-hold"),("wrong_r211_scope_lineage",dict(d,r211_scope_lineage_pin="wrong"),base,"r211-scope-lineage-hold"),("missing_r211_scope_lineage",{k:v for k,v in d.items() if k!="r211_scope_lineage_pin"},base,"r211-scope-lineage-hold"),("wrong_r212_lineage_anchor",dict(d,r212_lineage_anchor_pin="wrong"),base,"r212-lineage-anchor-hold"),("missing_r212_lineage_anchor",{k:v for k,v in d.items() if k!="r212_lineage_anchor_pin"},base,"r212-lineage-anchor-hold"),("wrong_r213_anchor_scope",dict(d,r213_anchor_scope_pin="wrong"),base,"r213-anchor-scope-hold"),("missing_r213_anchor_scope",{k:v for k,v in d.items() if k!="r213_anchor_scope_pin"},base,"r213-anchor-scope-hold"),("wrong_r214_anchor_lineage",dict(d,r214_anchor_lineage_pin="wrong"),base,"r214-anchor-lineage-hold"),("missing_r214_anchor_lineage",{k:v for k,v in d.items() if k!="r214_anchor_lineage_pin"},base,"r214-anchor-lineage-hold"),("wrong_r215_lineage_scope",dict(d,r215_lineage_scope_pin="wrong"),base,"r215-lineage-scope-hold"),("missing_r215_lineage_scope",{k:v for k,v in d.items() if k!="r215_lineage_scope_pin"},base,"r215-lineage-scope-hold"),("wrong_r216_scope_chain",dict(d,r216_scope_chain_pin="wrong"),base,"r216-scope-chain-hold"),("missing_r216_scope_chain",{k:v for k,v in d.items() if k!="r216_scope_chain_pin"},base,"r216-scope-chain-hold"),("wrong_r217_chain_lineage",dict(d,r217_chain_lineage_pin="wrong"),base,"r217-chain-lineage-hold"),("missing_r217_chain_lineage",{k:v for k,v in d.items() if k!="r217_chain_lineage_pin"},base,"r217-chain-lineage-hold"),("wrong_r218_lineage_scope",dict(d,r218_lineage_scope_pin="wrong"),base,"r218-lineage-scope-hold"),("missing_r218_lineage_scope",{k:v for k,v in d.items() if k!="r218_lineage_scope_pin"},base,"r218-lineage-scope-hold"),("wrong_r219_scope_anchor",dict(d,r219_scope_anchor_pin="wrong"),base,"r219-scope-anchor-hold"),("missing_r219_scope_anchor",{k:v for k,v in d.items() if k!="r219_scope_anchor_pin"},base,"r219-scope-anchor-hold"),("wrong_r220_anchor_lineage",dict(d,r220_anchor_lineage_pin="wrong"),base,"r220-anchor-lineage-hold"),("missing_r220_anchor_lineage",{k:v for k,v in d.items() if k!="r220_anchor_lineage_pin"},base,"r220-anchor-lineage-hold"),("wrong_r221_lineage_scope",dict(d,r221_lineage_scope_pin="wrong"),base,"r221-lineage-scope-hold"),("missing_r221_lineage_scope",{k:v for k,v in d.items() if k!="r221_lineage_scope_pin"},base,"r221-lineage-scope-hold"),("wrong_r222_scope_declaration",dict(d,r222_scope_declaration_pin="wrong"),base,"r222-scope-declaration-hold"),("missing_r222_scope_declaration",{k:v for k,v in d.items() if k!="r222_scope_declaration_pin"},base,"r222-scope-declaration-hold"),("wrong_r223_declaration_lineage",dict(d,r223_declaration_lineage_pin="wrong"),base,"r223-declaration-lineage-hold"),("missing_r223_declaration_lineage",{k:v for k,v in d.items() if k!="r223_declaration_lineage_pin"},base,"r223-declaration-lineage-hold"),("wrong_r224_lineage_scope",dict(d,r224_lineage_scope_pin="wrong"),base,"r224-lineage-scope-hold"),("missing_r224_lineage_scope",{k:v for k,v in d.items() if k!="r224_lineage_scope_pin"},base,"r224-lineage-scope-hold"),("wrong_r225_scope_ancestry",dict(d,r225_scope_ancestry_pin="wrong"),base,"r225-scope-ancestry-hold"),("missing_r225_scope_ancestry",{k:v for k,v in d.items() if k!="r225_scope_ancestry_pin"},base,"r225-scope-ancestry-hold"),("wrong_r226_ancestry_declaration",dict(d,r226_ancestry_declaration_pin="wrong"),base,"r226-ancestry-declaration-hold"),("missing_r226_ancestry_declaration",{k:v for k,v in d.items() if k!="r226_ancestry_declaration_pin"},base,"r226-ancestry-declaration-hold"),("wrong_r227_declaration_scope",dict(d,r227_declaration_scope_pin="wrong"),base,"r227-declaration-scope-hold"),("missing_r227_declaration_scope",{k:v for k,v in d.items() if k!="r227_declaration_scope_pin"},base,"r227-declaration-scope-hold"),("wrong_r228_scope_lineage",dict(d,r228_scope_lineage_pin="wrong"),base,"r228-scope-lineage-hold"),("missing_r228_scope_lineage",{k:v for k,v in d.items() if k!="r228_scope_lineage_pin"},base,"r228-scope-lineage-hold"),("wrong_r229_lineage_anchor",dict(d,r229_lineage_anchor_pin="wrong"),base,"r229-lineage-anchor-hold"),("missing_r229_lineage_anchor",{k:v for k,v in d.items() if k!="r229_lineage_anchor_pin"},base,"r229-lineage-anchor-hold"),("wrong_r230_anchor_scope",dict(d,r230_anchor_scope_pin="wrong"),base,"r230-anchor-scope-hold"),("missing_r230_anchor_scope",{k:v for k,v in d.items() if k!="r230_anchor_scope_pin"},base,"r230-anchor-scope-hold"),("wrong_r231_scope_chain",dict(d,r231_scope_chain_pin="wrong"),base,"r231-scope-chain-hold"),("missing_r231_scope_chain",{k:v for k,v in d.items() if k!="r231_scope_chain_pin"},base,"r231-scope-chain-hold"),("wrong_r232_chain_lineage",dict(d,r232_chain_lineage_pin="wrong"),base,"r232-chain-lineage-hold"),("missing_r232_chain_lineage",{k:v for k,v in d.items() if k!="r232_chain_lineage_pin"},base,"r232-chain-lineage-hold"),("wrong_r233_lineage_scope",dict(d,r233_lineage_scope_pin="wrong"),base,"r233-lineage-scope-hold"),("missing_r233_lineage_scope",{k:v for k,v in d.items() if k!="r233_lineage_scope_pin"},base,"r233-lineage-scope-hold"),("wrong_r234_scope_anchor",dict(d,r234_scope_anchor_pin="wrong"),base,"r234-scope-anchor-hold"),("missing_r234_scope_anchor",{k:v for k,v in d.items() if k!="r234_scope_anchor_pin"},base,"r234-scope-anchor-hold"),("wrong_r235_anchor_lineage",dict(d,r235_anchor_lineage_pin="wrong"),base,"r235-anchor-lineage-hold"),("missing_r235_anchor_lineage",{k:v for k,v in d.items() if k!="r235_anchor_lineage_pin"},base,"r235-anchor-lineage-hold"),("wrong_r236_lineage_anchor",dict(d,r236_lineage_anchor_pin="wrong"),base,"r236-lineage-anchor-hold"),("missing_r236_lineage_anchor",{k:v for k,v in d.items() if k!="r236_lineage_anchor_pin"},base,"r236-lineage-anchor-hold"),("wrong_r237_anchor_scope",dict(d,r237_anchor_scope_pin="wrong"),base,"r237-anchor-scope-hold"),("missing_r237_anchor_scope",{k:v for k,v in d.items() if k!="r237_anchor_scope_pin"},base,"r237-anchor-scope-hold"),("wrong_r238_scope_lineage",dict(d,r238_scope_lineage_pin="wrong"),base,"r238-scope-lineage-hold"),("missing_r238_scope_lineage",{k:v for k,v in d.items() if k!="r238_scope_lineage_pin"},base,"r238-scope-lineage-hold"),("wrong_r239_lineage_scope",dict(d,r239_lineage_scope_pin="wrong"),base,"r239-lineage-scope-hold"),("missing_r239_lineage_scope",{k:v for k,v in d.items() if k!="r239_lineage_scope_pin"},base,"r239-lineage-scope-hold"),("wrong_r240_scope_anchor",dict(d,r240_scope_anchor_pin="wrong"),base,"r240-scope-anchor-hold"),("missing_r240_scope_anchor",{k:v for k,v in d.items() if k!="r240_scope_anchor_pin"},base,"r240-scope-anchor-hold"),("wrong_r241_anchor_lineage",dict(d,r241_anchor_lineage_pin="wrong"),base,"r241-anchor-lineage-hold"),("missing_r241_anchor_lineage",{k:v for k,v in d.items() if k!="r241_anchor_lineage_pin"},base,"r241-anchor-lineage-hold"),("wrong_r242_lineage_scope",dict(d,r242_lineage_scope_pin="wrong"),base,"r242-lineage-scope-hold"),("missing_r242_lineage_scope",{k:v for k,v in d.items() if k!="r242_lineage_scope_pin"},base,"r242-lineage-scope-hold"),("wrong_r243_scope_chain",dict(d,r243_scope_chain_pin="wrong"),base,"r243-scope-chain-hold"),("missing_r243_scope_chain",{k:v for k,v in d.items() if k!="r243_scope_chain_pin"},base,"r243-scope-chain-hold"),("wrong_r244_chain_lineage",dict(d,r244_chain_lineage_pin="wrong"),base,"r244-chain-lineage-hold"),("missing_r244_chain_lineage",{k:v for k,v in d.items() if k!="r244_chain_lineage_pin"},base,"r244-chain-lineage-hold"),("wrong_r245_lineage_scope",dict(d,r245_lineage_scope_pin="wrong"),base,"r245-lineage-scope-hold"),("missing_r245_lineage_scope",{k:v for k,v in d.items() if k!="r245_lineage_scope_pin"},base,"r245-lineage-scope-hold"),("wrong_r246_scope_ancestry",dict(d,r246_scope_ancestry_pin="wrong"),base,"r246-scope-ancestry-hold"),("missing_r246_scope_ancestry",{k:v for k,v in d.items() if k!="r246_scope_ancestry_pin"},base,"r246-scope-ancestry-hold"),("wrong_r247_ancestry_chain",dict(d,r247_ancestry_chain_pin="wrong"),base,"r247-ancestry-chain-hold"),("missing_r247_ancestry_chain",{k:v for k,v in d.items() if k!="r247_ancestry_chain_pin"},base,"r247-ancestry-chain-hold"),("wrong_r248_chain_scope",dict(d,r248_chain_scope_pin="wrong"),base,"r248-chain-scope-hold"),("missing_r248_chain_scope",{k:v for k,v in d.items() if k!="r248_chain_scope_pin"},base,"r248-chain-scope-hold"),("wrong_r249_scope_lineage",dict(d,r249_scope_lineage_pin="wrong"),base,"r249-scope-lineage-hold"),("missing_r249_scope_lineage",{k:v for k,v in d.items() if k!="r249_scope_lineage_pin"},base,"r249-scope-lineage-hold"),("wrong_r250_lineage_scope",dict(d,r250_lineage_scope_pin="wrong"),base,"r250-lineage-scope-hold"),("missing_r250_lineage_scope",{k:v for k,v in d.items() if k!="r250_lineage_scope_pin"},base,"r250-lineage-scope-hold"),("wrong_r251_scope_anchor",dict(d,r251_scope_anchor_pin="wrong"),base,"r251-scope-anchor-hold"),("missing_r251_scope_anchor",{k:v for k,v in d.items() if k!="r251_scope_anchor_pin"},base,"r251-scope-anchor-hold"),("wrong_r252_anchor_scope",dict(d,r252_anchor_scope_pin="wrong"),base,"r252-anchor-scope-hold"),("missing_r252_anchor_scope",{k:v for k,v in d.items() if k!="r252_anchor_scope_pin"},base,"r252-anchor-scope-hold"),("wrong_r253_scope_chain",dict(d,r253_scope_chain_pin="wrong"),base,"r253-scope-chain-hold"),("missing_r253_scope_chain",{k:v for k,v in d.items() if k!="r253_scope_chain_pin"},base,"r253-scope-chain-hold"),("wrong_r254_chain_lineage",dict(d,r254_chain_lineage_pin="wrong"),base,"r254-chain-lineage-hold"),("missing_r254_chain_lineage",{k:v for k,v in d.items() if k!="r254_chain_lineage_pin"},base,"r254-chain-lineage-hold"),("wrong_r255_lineage_scope",dict(d,r255_lineage_scope_pin="wrong"),base,"r255-lineage-scope-hold"),("missing_r255_lineage_scope",{k:v for k,v in d.items() if k!="r255_lineage_scope_pin"},base,"r255-lineage-scope-hold"),("wrong_r256_scope_anchor",dict(d,r256_scope_anchor_pin="wrong"),base,"r256-scope-anchor-hold"),("missing_r256_scope_anchor",{k:v for k,v in d.items() if k!="r256_scope_anchor_pin"},base,"r256-scope-anchor-hold"),("wrong_r257_anchor_lineage",dict(d,r257_anchor_lineage_pin="wrong"),base,"r257-anchor-lineage-hold"),("missing_r257_anchor_lineage",{k:v for k,v in d.items() if k!="r257_anchor_lineage_pin"},base,"r257-anchor-lineage-hold"),("wrong_r258_lineage_scope",dict(d,r258_lineage_scope_pin="wrong"),base,"r258-lineage-scope-hold"),("missing_r258_lineage_scope",{k:v for k,v in d.items() if k!="r258_lineage_scope_pin"},base,"r258-lineage-scope-hold"),("wrong_r259_scope_chain",dict(d,r259_scope_chain_pin="wrong"),base,"r259-scope-chain-hold"),("missing_r259_scope_chain",{k:v for k,v in d.items() if k!="r259_scope_chain_pin"},base,"r259-scope-chain-hold"),("wrong_r260_chain_scope",dict(d,r260_chain_scope_pin="wrong"),base,"r260-chain-scope-hold"),("missing_r260_chain_scope",{k:v for k,v in d.items() if k!="r260_chain_scope_pin"},base,"r260-chain-scope-hold"),("wrong_r261_scope_lineage",dict(d,r261_scope_lineage_pin="wrong"),base,"r261-scope-lineage-hold"),("missing_r261_scope_lineage",{k:v for k,v in d.items() if k!="r261_scope_lineage_pin"},base,"r261-scope-lineage-hold"),("wrong_r262_lineage_scope",dict(d,r262_lineage_scope_pin="wrong"),base,"r262-lineage-scope-hold"),("missing_r262_lineage_scope",{k:v for k,v in d.items() if k!="r262_lineage_scope_pin"},base,"r262-lineage-scope-hold"),("wrong_r263_scope_anchor",dict(d,r263_scope_anchor_pin="wrong"),base,"r263-scope-anchor-hold"),("missing_r263_scope_anchor",{k:v for k,v in d.items() if k!="r263_scope_anchor_pin"},base,"r263-scope-anchor-hold"),("wrong_r264_anchor_lineage",dict(d,r264_anchor_lineage_pin="wrong"),base,"r264-anchor-lineage-hold"),("missing_r264_anchor_lineage",{k:v for k,v in d.items() if k!="r264_anchor_lineage_pin"},base,"r264-anchor-lineage-hold"),("wrong_r265_lineage_scope",dict(d,r265_lineage_scope_pin="wrong"),base,"r265-lineage-scope-hold"),("missing_r265_lineage_scope",{k:v for k,v in d.items() if k!="r265_lineage_scope_pin"},base,"r265-lineage-scope-hold"),("wrong_r266_scope_chain",dict(d,r266_scope_chain_pin="wrong"),base,"r266-scope-chain-hold"),("missing_r266_scope_chain",{k:v for k,v in d.items() if k!="r266_scope_chain_pin"},base,"r266-scope-chain-hold"),("wrong_r267_chain_lineage",dict(d,r267_chain_lineage_pin="wrong"),base,"r267-chain-lineage-hold"),("missing_r267_chain_lineage",{k:v for k,v in d.items() if k!="r267_chain_lineage_pin"},base,"r267-chain-lineage-hold"),("wrong_r268_lineage_scope",dict(d,r268_lineage_scope_pin="wrong"),base,"r268-lineage-scope-hold"),("missing_r268_lineage_scope",{k:v for k,v in d.items() if k!="r268_lineage_scope_pin"},base,"r268-lineage-scope-hold"),("wrong_r269_scope_anchor",dict(d,r269_scope_anchor_pin="wrong"),base,"r269-scope-anchor-hold"),("missing_r269_scope_anchor",{k:v for k,v in d.items() if k!="r269_scope_anchor_pin"},base,"r269-scope-anchor-hold"),("wrong_r270_anchor_lineage",dict(d,r270_anchor_lineage_pin="wrong"),base,"r270-anchor-lineage-hold"),("missing_r270_anchor_lineage",{k:v for k,v in d.items() if k!="r270_anchor_lineage_pin"},base,"r270-anchor-lineage-hold"),("wrong_r271_lineage_scope",dict(d,r271_lineage_scope_pin="wrong"),base,"r271-lineage-scope-hold"),("missing_r271_lineage_scope",{k:v for k,v in d.items() if k!="r271_lineage_scope_pin"},base,"r271-lineage-scope-hold"),("wrong_r272_scope_anchor",dict(d,r272_scope_anchor_pin="wrong"),base,"r272-scope-anchor-hold"),("missing_r272_scope_anchor",{k:v for k,v in d.items() if k!="r272_scope_anchor_pin"},base,"r272-scope-anchor-hold"),("wrong_r273_anchor_lineage",dict(d,r273_anchor_lineage_pin="wrong"),base,"r273-anchor-lineage-hold"),("missing_r273_anchor_lineage",{k:v for k,v in d.items() if k!="r273_anchor_lineage_pin"},base,"r273-anchor-lineage-hold"),("wrong_r274_lineage_scope",dict(d,r274_lineage_scope_pin="wrong"),base,"r274-lineage-scope-hold"),("missing_r274_lineage_scope",{k:v for k,v in d.items() if k!="r274_lineage_scope_pin"},base,"r274-lineage-scope-hold"),("wrong_r275_scope_anchor",dict(d,r275_scope_anchor_pin="wrong"),base,"r275-scope-anchor-hold"),("missing_r275_scope_anchor",{k:v for k,v in d.items() if k!="r275_scope_anchor_pin"},base,"r275-scope-anchor-hold"),("wrong_r276_anchor_lineage",dict(d,r276_anchor_lineage_pin="wrong"),base,"r276-anchor-lineage-hold"),("missing_r276_anchor_lineage",{k:v for k,v in d.items() if k!="r276_anchor_lineage_pin"},base,"r276-anchor-lineage-hold"),("wrong_r277_lineage_scope",dict(d,r277_lineage_scope_pin="wrong"),base,"r277-lineage-scope-hold"),("missing_r277_lineage_scope",{k:v for k,v in d.items() if k!="r277_lineage_scope_pin"},base,"r277-lineage-scope-hold"),("wrong_r278_scope_anchor",dict(d,r278_scope_anchor_pin="wrong"),base,"r278-scope-anchor-hold"),("missing_r278_scope_anchor",{k:v for k,v in d.items() if k!="r278_scope_anchor_pin"},base,"r278-scope-anchor-hold"),("wrong_r279_anchor_lineage",dict(d,r279_anchor_lineage_pin="wrong"),base,"r279-anchor-lineage-hold"),("missing_r279_anchor_lineage",{k:v for k,v in d.items() if k!="r279_anchor_lineage_pin"},base,"r279-anchor-lineage-hold"),("wrong_r280_lineage_scope",dict(d,r280_lineage_scope_pin="wrong"),base,"r280-lineage-scope-hold"),("missing_r280_lineage_scope",{k:v for k,v in d.items() if k!="r280_lineage_scope_pin"},base,"r280-lineage-scope-hold"),("wrong_r281_scope_chain",dict(d,r281_scope_chain_pin="wrong"),base,"r281-scope-chain-hold"),("missing_r281_scope_chain",{k:v for k,v in d.items() if k!="r281_scope_chain_pin"},base,"r281-scope-chain-hold"),("wrong_r282_chain_lineage",dict(d,r282_chain_lineage_pin="wrong"),base,"r282-chain-lineage-hold"),("missing_r282_chain_lineage",{k:v for k,v in d.items() if k!="r282_chain_lineage_pin"},base,"r282-chain-lineage-hold"),("wrong_r283_lineage_scope",dict(d,r283_lineage_scope_pin="wrong"),base,"r283-lineage-scope-hold"),("missing_r283_lineage_scope",{k:v for k,v in d.items() if k!="r283_lineage_scope_pin"},base,"r283-lineage-scope-hold"),("wrong_r284_scope_anchor",dict(d,r284_scope_anchor_pin="wrong"),base,"r284-scope-anchor-hold"),("missing_r284_scope_anchor",{k:v for k,v in d.items() if k!="r284_scope_anchor_pin"},base,"r284-scope-anchor-hold"),("wrong_r285_anchor_lineage",dict(d,r285_anchor_lineage_pin="wrong"),base,"r285-anchor-lineage-hold"),("missing_r285_anchor_lineage",{k:v for k,v in d.items() if k!="r285_anchor_lineage_pin"},base,"r285-anchor-lineage-hold"),("wrong_r286_lineage_scope",dict(d,r286_lineage_scope_pin="wrong"),base,"r286-lineage-scope-hold"),("missing_r286_lineage_scope",{k:v for k,v in d.items() if k!="r286_lineage_scope_pin"},base,"r286-lineage-scope-hold"),("wrong_r287_scope_anchor",dict(d,r287_scope_anchor_pin="wrong"),base,"r287-scope-anchor-hold"),("missing_r287_scope_anchor",{k:v for k,v in d.items() if k!="r287_scope_anchor_pin"},base,"r287-scope-anchor-hold"),("wrong_r288_anchor_lineage",dict(d,r288_anchor_lineage_pin="wrong"),base,"r288-anchor-lineage-hold"),("missing_r288_anchor_lineage",{k:v for k,v in d.items() if k!="r288_anchor_lineage_pin"},base,"r288-anchor-lineage-hold"),("wrong_r289_lineage_scope",dict(d,r289_lineage_scope_pin="wrong"),base,"r289-lineage-scope-hold"),("missing_r289_lineage_scope",{k:v for k,v in d.items() if k!="r289_lineage_scope_pin"},base,"r289-lineage-scope-hold"),("wrong_r290_scope_anchor",dict(d,r290_scope_anchor_pin="wrong"),base,"r290-scope-anchor-hold"),("missing_r290_scope_anchor",{k:v for k,v in d.items() if k!="r290_scope_anchor_pin"},base,"r290-scope-anchor-hold"),("wrong_r291_anchor_lineage",dict(d,r291_anchor_lineage_pin="wrong"),base,"r291-anchor-lineage-hold"),("missing_r291_anchor_lineage",{k:v for k,v in d.items() if k!="r291_anchor_lineage_pin"},base,"r291-anchor-lineage-hold"),("wrong_r292_lineage_scope",dict(d,r292_lineage_scope_pin="wrong"),base,"r292-lineage-scope-hold"),("missing_r292_lineage_scope",{k:v for k,v in d.items() if k!="r292_lineage_scope_pin"},base,"r292-lineage-scope-hold"),("wrong_r293_scope_anchor",dict(d,r293_scope_anchor_pin="wrong"),base,"r293-scope-anchor-hold"),("missing_r293_scope_anchor",{k:v for k,v in d.items() if k!="r293_scope_anchor_pin"},base,"r293-scope-anchor-hold"),("wrong_r294_anchor_lineage",dict(d,r294_anchor_lineage_pin="wrong"),base,"r294-anchor-lineage-hold"),("missing_r294_anchor_lineage",{k:v for k,v in d.items() if k!="r294_anchor_lineage_pin"},base,"r294-anchor-lineage-hold"),("wrong_r295_lineage_scope",dict(d,r295_lineage_scope_pin="wrong"),base,"r295-lineage-scope-hold"),("missing_r295_lineage_scope",{k:v for k,v in d.items() if k!="r295_lineage_scope_pin"},base,"r295-lineage-scope-hold"),("wrong_r296_scope_anchor",dict(d,r296_scope_anchor_pin="wrong"),base,"r296-scope-anchor-hold"),("missing_r296_scope_anchor",{k:v for k,v in d.items() if k!="r296_scope_anchor_pin"},base,"r296-scope-anchor-hold"),("wrong_r297_anchor_lineage",dict(d,r297_anchor_lineage_pin="wrong"),base,"r297-anchor-lineage-hold"),("missing_r297_anchor_lineage",{k:v for k,v in d.items() if k!="r297_anchor_lineage_pin"},base,"r297-anchor-lineage-hold"),("wrong_r298_lineage_scope",dict(d,r298_lineage_scope_pin="wrong"),base,"r298-lineage-scope-hold"),("missing_r298_lineage_scope",{k:v for k,v in d.items() if k!="r298_lineage_scope_pin"},base,"r298-lineage-scope-hold"),("wrong_r299_scope_anchor",dict(d,r299_scope_anchor_pin="wrong"),base,"r299-scope-anchor-hold"),("missing_r299_scope_anchor",{k:v for k,v in d.items() if k!="r299_scope_anchor_pin"},base,"r299-scope-anchor-hold"),("wrong_r300_anchor_lineage",dict(d,r300_anchor_lineage_pin="wrong"),base,"r300-anchor-lineage-hold"),("missing_r300_anchor_lineage",{k:v for k,v in d.items() if k!="r300_anchor_lineage_pin"},base,"r300-anchor-lineage-hold"),("wrong_r301_lineage_scope",dict(d,r301_lineage_scope_pin="wrong"),base,"r301-lineage-scope-hold"),("missing_r301_lineage_scope",{k:v for k,v in d.items() if k!="r301_lineage_scope_pin"},base,"r301-lineage-scope-hold"),("wrong_r302_scope_anchor",dict(d,r302_scope_anchor_pin="wrong"),base,"r302-scope-anchor-hold"),("missing_r302_scope_anchor",{k:v for k,v in d.items() if k!="r302_scope_anchor_pin"},base,"r302-scope-anchor-hold"),("wrong_r303_anchor_lineage",dict(d,r303_anchor_lineage_pin="wrong"),base,"r303-anchor-lineage-hold"),("missing_r303_anchor_lineage",{k:v for k,v in d.items() if k!="r303_anchor_lineage_pin"},base,"r303-anchor-lineage-hold"),("wrong_r304_lineage_scope",dict(d,r304_lineage_scope_pin="wrong"),base,"r304-lineage-scope-hold"),("missing_r304_lineage_scope",{k:v for k,v in d.items() if k!="r304_lineage_scope_pin"},base,"r304-lineage-scope-hold"),("wrong_r305_scope_anchor",dict(d,r305_scope_anchor_pin="wrong"),base,"r305-scope-anchor-hold"),("missing_r305_scope_anchor",{k:v for k,v in d.items() if k!="r305_scope_anchor_pin"},base,"r305-scope-anchor-hold"),("wrong_r306_anchor_lineage",dict(d,r306_anchor_lineage_pin="wrong"),base,"r306-anchor-lineage-hold"),("missing_r306_anchor_lineage",{k:v for k,v in d.items() if k!="r306_anchor_lineage_pin"},base,"r306-anchor-lineage-hold"),("wrong_r307_lineage_scope",dict(d,r307_lineage_scope_pin="wrong"),base,"r307-lineage-scope-hold"),("missing_r307_lineage_scope",{k:v for k,v in d.items() if k!="r307_lineage_scope_pin"},base,"r307-lineage-scope-hold"),("wrong_r308_scope_anchor",dict(d,r308_scope_anchor_pin="wrong"),base,"r308-scope-anchor-hold"),("missing_r308_scope_anchor",{k:v for k,v in d.items() if k!="r308_scope_anchor_pin"},base,"r308-scope-anchor-hold"),("wrong_r309_anchor_lineage",dict(d,r309_anchor_lineage_pin="wrong"),base,"r309-anchor-lineage-hold"),("missing_r309_anchor_lineage",{k:v for k,v in d.items() if k!="r309_anchor_lineage_pin"},base,"r309-anchor-lineage-hold"),("wrong_r310_lineage_scope",dict(d,r310_lineage_scope_pin="wrong"),base,"r310-lineage-scope-hold"),("missing_r310_lineage_scope",{k:v for k,v in d.items() if k!="r310_lineage_scope_pin"},base,"r310-lineage-scope-hold"),("wrong_r311_scope_anchor",dict(d,r311_scope_anchor_pin="wrong"),base,"r311-scope-anchor-hold"),("missing_r311_scope_anchor",{k:v for k,v in d.items() if k!="r311_scope_anchor_pin"},base,"r311-scope-anchor-hold"),("wrong_r312_anchor_lineage",dict(d,r312_anchor_lineage_pin="wrong"),base,"r312-anchor-lineage-hold"),("missing_r312_anchor_lineage",{k:v for k,v in d.items() if k!="r312_anchor_lineage_pin"},base,"r312-anchor-lineage-hold"),("wrong_r313_lineage_scope",dict(d,r313_lineage_scope_pin="wrong"),base,"r313-lineage-scope-hold"),("missing_r313_lineage_scope",{k:v for k,v in d.items() if k!="r313_lineage_scope_pin"},base,"r313-lineage-scope-hold"),("wrong_r314_scope_anchor",dict(d,r314_scope_anchor_pin="wrong"),base,"r314-scope-anchor-hold"),("missing_r314_scope_anchor",{k:v for k,v in d.items() if k!="r314_scope_anchor_pin"},base,"r314-scope-anchor-hold"),("wrong_r315_anchor_lineage",dict(d,r315_anchor_lineage_pin="wrong"),base,"r315-anchor-lineage-hold"),("missing_r315_anchor_lineage",{k:v for k,v in d.items() if k!="r315_anchor_lineage_pin"},base,"r315-anchor-lineage-hold"),("wrong_r316_lineage_scope",dict(d,r316_lineage_scope_pin="wrong"),base,"r316-lineage-scope-hold"),("missing_r316_lineage_scope",{k:v for k,v in d.items() if k!="r316_lineage_scope_pin"},base,"r316-lineage-scope-hold"),("wrong_r317_scope_anchor",dict(d,r317_scope_anchor_pin="wrong"),base,"r317-scope-anchor-hold"),("missing_r317_scope_anchor",{k:v for k,v in d.items() if k!="r317_scope_anchor_pin"},base,"r317-scope-anchor-hold"),("wrong_r318_anchor_lineage",dict(d,r318_anchor_lineage_pin="wrong"),base,"r318-anchor-lineage-hold"),("missing_r318_anchor_lineage",{k:v for k,v in d.items() if k!="r318_anchor_lineage_pin"},base,"r318-anchor-lineage-hold"),("wrong_r319_lineage_scope",dict(d,r319_lineage_scope_pin="wrong"),base,"r319-lineage-scope-hold"),("missing_r319_lineage_scope",{k:v for k,v in d.items() if k!="r319_lineage_scope_pin"},base,"r319-lineage-scope-hold"),("wrong_r320_scope_anchor",dict(d,r320_scope_anchor_pin="wrong"),base,"r320-scope-anchor-hold"),("missing_r320_scope_anchor",{k:v for k,v in d.items() if k!="r320_scope_anchor_pin"},base,"r320-scope-anchor-hold"),("wrong_r321_anchor_lineage",dict(d,r321_anchor_lineage_pin="wrong"),base,"r321-anchor-lineage-hold"),("missing_r321_anchor_lineage",{k:v for k,v in d.items() if k!="r321_anchor_lineage_pin"},base,"r321-anchor-lineage-hold"),("wrong_r322_lineage_scope",dict(d,r322_lineage_scope_pin="wrong"),base,"r322-lineage-scope-hold"),("missing_r322_lineage_scope",{k:v for k,v in d.items() if k!="r322_lineage_scope_pin"},base,"r322-lineage-scope-hold"),("wrong_r323_scope_anchor",dict(d,r323_scope_anchor_pin="wrong"),base,"r323-scope-anchor-hold"),("missing_r323_scope_anchor",{k:v for k,v in d.items() if k!="r323_scope_anchor_pin"},base,"r323-scope-anchor-hold"),("wrong_r324_anchor_lineage",dict(d,r324_anchor_lineage_pin="wrong"),base,"r324-anchor-lineage-hold"),("missing_r324_anchor_lineage",{k:v for k,v in d.items() if k!="r324_anchor_lineage_pin"},base,"r324-anchor-lineage-hold"),("wrong_r325_lineage_scope",dict(d,r325_lineage_scope_pin="wrong"),base,"r325-lineage-scope-hold"),("missing_r325_lineage_scope",{k:v for k,v in d.items() if k!="r325_lineage_scope_pin"},base,"r325-lineage-scope-hold"),("wrong_r326_scope_anchor",dict(d,r326_scope_anchor_pin="wrong"),base,"r326-scope-anchor-hold"),("missing_r326_scope_anchor",{k:v for k,v in d.items() if k!="r326_scope_anchor_pin"},base,"r326-scope-anchor-hold"),("wrong_r327_anchor_lineage",dict(d,r327_anchor_lineage_pin="wrong"),base,"r327-anchor-lineage-hold"),("missing_r327_anchor_lineage",{k:v for k,v in d.items() if k!="r327_anchor_lineage_pin"},base,"r327-anchor-lineage-hold"),("wrong_r328_lineage_scope",dict(d,r328_lineage_scope_pin="wrong"),base,"r328-lineage-scope-hold"),("missing_r328_lineage_scope",{k:v for k,v in d.items() if k!="r328_lineage_scope_pin"},base,"r328-lineage-scope-hold"),("wrong_r329_scope_anchor",dict(d,r329_scope_anchor_pin="wrong"),base,"r329-scope-anchor-hold"),("missing_r329_scope_anchor",{k:v for k,v in d.items() if k!="r329_scope_anchor_pin"},base,"r329-scope-anchor-hold"),("wrong_r330_anchor_lineage",dict(d,r330_anchor_lineage_pin="wrong"),base,"r330-anchor-lineage-hold"),("missing_r330_anchor_lineage",{k:v for k,v in d.items() if k!="r330_anchor_lineage_pin"},base,"r330-anchor-lineage-hold"),("wrong_r331_lineage_scope",dict(d,r331_lineage_scope_pin="wrong"),base,"r331-lineage-scope-hold"),("missing_r331_lineage_scope",{k:v for k,v in d.items() if k!="r331_lineage_scope_pin"},base,"r331-lineage-scope-hold"),("wrong_r332_scope_anchor",dict(d,r332_scope_anchor_pin="wrong"),base,"r332-scope-anchor-hold"),("missing_r332_scope_anchor",{k:v for k,v in d.items() if k!="r332_scope_anchor_pin"},base,"r332-scope-anchor-hold"),("wrong_r333_anchor_lineage",dict(d,r333_anchor_lineage_pin="wrong"),base,"r333-anchor-lineage-hold"),("missing_r333_anchor_lineage",{k:v for k,v in d.items() if k!="r333_anchor_lineage_pin"},base,"r333-anchor-lineage-hold"),("wrong_r334_lineage_scope",dict(d,r334_lineage_scope_pin="wrong"),base,"r334-lineage-scope-hold"),("missing_r334_lineage_scope",{k:v for k,v in d.items() if k!="r334_lineage_scope_pin"},base,"r334-lineage-scope-hold"),("wrong_r335_scope_anchor",dict(d,r335_scope_anchor_pin="wrong"),base,"r335-scope-anchor-hold"),("missing_r335_scope_anchor",{k:v for k,v in d.items() if k!="r335_scope_anchor_pin"},base,"r335-scope-anchor-hold"),("wrong_r336_anchor_lineage",dict(d,r336_anchor_lineage_pin="wrong"),base,"r336-anchor-lineage-hold"),("missing_r336_anchor_lineage",{k:v for k,v in d.items() if k!="r336_anchor_lineage_pin"},base,"r336-anchor-lineage-hold"),("wrong_r337_lineage_scope",dict(d,r337_lineage_scope_pin="wrong"),base,"r337-lineage-scope-hold"),("missing_r337_lineage_scope",{k:v for k,v in d.items() if k!="r337_lineage_scope_pin"},base,"r337-lineage-scope-hold"),("wrong_r338_scope_anchor",dict(d,r338_scope_anchor_pin="wrong"),base,"r338-scope-anchor-hold"),("missing_r338_scope_anchor",{k:v for k,v in d.items() if k!="r338_scope_anchor_pin"},base,"r338-scope-anchor-hold"),("wrong_r339_anchor_lineage",dict(d,r339_anchor_lineage_pin="wrong"),base,"r339-anchor-lineage-hold"),("missing_r339_anchor_lineage",{k:v for k,v in d.items() if k!="r339_anchor_lineage_pin"},base,"r339-anchor-lineage-hold"),("wrong_r340_lineage_scope",dict(d,r340_lineage_scope_pin="wrong"),base,"r340-lineage-scope-hold"),("missing_r340_lineage_scope",{k:v for k,v in d.items() if k!="r340_lineage_scope_pin"},base,"r340-lineage-scope-hold"),("wrong_r341_scope_anchor",dict(d,r341_scope_anchor_pin="wrong"),base,"r341-scope-anchor-hold"),("missing_r341_scope_anchor",{k:v for k,v in d.items() if k!="r341_scope_anchor_pin"},base,"r341-scope-anchor-hold"),("wrong_r342_anchor_lineage",dict(d,r342_anchor_lineage_pin="wrong"),base,"r342-anchor-lineage-hold"),("missing_r342_anchor_lineage",{k:v for k,v in d.items() if k!="r342_anchor_lineage_pin"},base,"r342-anchor-lineage-hold"),("wrong_r343_lineage_scope",dict(d,r343_lineage_scope_pin="wrong"),base,"r343-lineage-scope-hold"),("missing_r343_lineage_scope",{k:v for k,v in d.items() if k!="r343_lineage_scope_pin"},base,"r343-lineage-scope-hold"),("wrong_r344_scope_anchor",dict(d,r344_scope_anchor_pin="wrong"),base,"r344-scope-anchor-hold"),("missing_r344_scope_anchor",{k:v for k,v in d.items() if k!="r344_scope_anchor_pin"},base,"r344-scope-anchor-hold"),("wrong_r345_anchor_lineage",dict(d,r345_anchor_lineage_pin="wrong"),base,"r345-anchor-lineage-hold"),("missing_r345_anchor_lineage",{k:v for k,v in d.items() if k!="r345_anchor_lineage_pin"},base,"r345-anchor-lineage-hold"),("wrong_r346_lineage_scope",dict(d,r346_lineage_scope_pin="wrong"),base,"r346-lineage-scope-hold"),("missing_r346_lineage_scope",{k:v for k,v in d.items() if k!="r346_lineage_scope_pin"},base,"r346-lineage-scope-hold"),("wrong_r347_scope_anchor",dict(d,r347_scope_anchor_pin="wrong"),base,"r347-scope-anchor-hold"),("missing_r347_scope_anchor",{k:v for k,v in d.items() if k!="r347_scope_anchor_pin"},base,"r347-scope-anchor-hold"),("wrong_r348_anchor_lineage",dict(d,r348_anchor_lineage_pin="wrong"),base,"r348-anchor-lineage-hold"),("missing_r348_anchor_lineage",{k:v for k,v in d.items() if k!="r348_anchor_lineage_pin"},base,"r348-anchor-lineage-hold"),("wrong_r349_lineage_scope",dict(d,r349_lineage_scope_pin="wrong"),base,"r349-lineage-scope-hold"),("missing_r349_lineage_scope",{k:v for k,v in d.items() if k!="r349_lineage_scope_pin"},base,"r349-lineage-scope-hold"),("self_redeclared",dict(d,payloads=[]),base,"declaration-hold"),("wrong_row_context",d,wrong,"row-context-hold"),("missing_row_context",d,missing,"row-context-hold"),("missing_key",d,base[:-1],"missing-key-hold"),("duplicate",d,base+[base[0]],"duplicate-hold"),("altered_margin",d,altered,"margin-hold"),("altered_payload",d,changed,"payload-hold")]
        for x in base:source.append(dict(key=list(key(x["payload"])),margin=x["margin"],context_pin=x["context_pin"]))
        focus={"valid","reordered","wrong_count","zero_count","bool_count","float_count","string_count","missing_count","wrong_count_pin","missing_count_pin","wrong_anchor_scope","missing_anchor_scope","wrong_anchor_lineage","missing_anchor_lineage","wrong_anchor_lineage_scope","missing_anchor_lineage_scope","wrong_anchor_ancestry","missing_anchor_ancestry","wrong_anchor_ancestry_scope","missing_anchor_ancestry_scope","wrong_anchor_ancestry_lineage","missing_anchor_ancestry_lineage","wrong_ancestry_lineage_scope","missing_ancestry_lineage_scope","wrong_ancestry_chain_next","missing_ancestry_chain_next","wrong_next_ancestry_scope","missing_next_ancestry_scope","wrong_next_ancestry_scope_lineage","missing_next_ancestry_scope_lineage","wrong_next_lineage_declaration","missing_next_lineage_declaration","wrong_next_declaration_scope","missing_next_declaration_scope","wrong_next_declaration_lineage","missing_next_declaration_lineage","wrong_next_lineage_scope","missing_next_lineage_scope","wrong_next_scope_ancestry","missing_next_scope_ancestry","wrong_next_ancestry_declaration","missing_next_ancestry_declaration","wrong_r210_declaration_scope","missing_r210_declaration_scope","wrong_r211_scope_lineage","missing_r211_scope_lineage","wrong_r212_lineage_anchor","missing_r212_lineage_anchor","wrong_r213_anchor_scope","missing_r213_anchor_scope","wrong_r214_anchor_lineage","missing_r214_anchor_lineage","wrong_r215_lineage_scope","missing_r215_lineage_scope","wrong_r216_scope_chain","missing_r216_scope_chain","wrong_r217_chain_lineage","missing_r217_chain_lineage","wrong_r218_lineage_scope","missing_r218_lineage_scope","wrong_r219_scope_anchor","missing_r219_scope_anchor","wrong_r220_anchor_lineage","missing_r220_anchor_lineage","wrong_r221_lineage_scope","missing_r221_lineage_scope","wrong_r222_scope_declaration","missing_r222_scope_declaration","wrong_r223_declaration_lineage","missing_r223_declaration_lineage","wrong_r224_lineage_scope","missing_r224_lineage_scope","wrong_r225_scope_ancestry","missing_r225_scope_ancestry","wrong_r226_ancestry_declaration","missing_r226_ancestry_declaration","wrong_r227_declaration_scope","missing_r227_declaration_scope","wrong_r228_scope_lineage","missing_r228_scope_lineage","wrong_r229_lineage_anchor","missing_r229_lineage_anchor","wrong_r230_anchor_scope","missing_r230_anchor_scope","wrong_r231_scope_chain","missing_r231_scope_chain","wrong_r232_chain_lineage","missing_r232_chain_lineage","wrong_r233_lineage_scope","missing_r233_lineage_scope","wrong_r234_scope_anchor","missing_r234_scope_anchor","wrong_r235_anchor_lineage","missing_r235_anchor_lineage","wrong_r236_lineage_anchor","missing_r236_lineage_anchor","wrong_r237_anchor_scope","missing_r237_anchor_scope","wrong_r238_scope_lineage","missing_r238_scope_lineage","wrong_r239_lineage_scope","missing_r239_lineage_scope","wrong_r240_scope_anchor","missing_r240_scope_anchor","wrong_r241_anchor_lineage","missing_r241_anchor_lineage","wrong_r242_lineage_scope","missing_r242_lineage_scope","wrong_r243_scope_chain","missing_r243_scope_chain","wrong_r244_chain_lineage","missing_r244_chain_lineage","wrong_r245_lineage_scope","missing_r245_lineage_scope","wrong_r246_scope_ancestry","missing_r246_scope_ancestry","wrong_r247_ancestry_chain","missing_r247_ancestry_chain","wrong_r248_chain_scope","missing_r248_chain_scope","wrong_r249_scope_lineage","missing_r249_scope_lineage","wrong_r250_lineage_scope","missing_r250_lineage_scope","wrong_r251_scope_anchor","missing_r251_scope_anchor","wrong_r252_anchor_scope","missing_r252_anchor_scope","wrong_r253_scope_chain","missing_r253_scope_chain","wrong_r254_chain_lineage","missing_r254_chain_lineage","wrong_r255_lineage_scope","missing_r255_lineage_scope","wrong_r256_scope_anchor","missing_r256_scope_anchor","wrong_r257_anchor_lineage","missing_r257_anchor_lineage","wrong_r258_lineage_scope","missing_r258_lineage_scope","wrong_r259_scope_chain","missing_r259_scope_chain","wrong_r260_chain_scope","missing_r260_chain_scope","wrong_r261_scope_lineage","missing_r261_scope_lineage","wrong_r262_lineage_scope","missing_r262_lineage_scope","wrong_r263_scope_anchor","missing_r263_scope_anchor","wrong_r264_anchor_lineage","missing_r264_anchor_lineage","wrong_r265_lineage_scope","missing_r265_lineage_scope","wrong_r266_scope_chain","missing_r266_scope_chain","wrong_r267_chain_lineage","missing_r267_chain_lineage","wrong_r268_lineage_scope","missing_r268_lineage_scope","wrong_r269_scope_anchor","missing_r269_scope_anchor","wrong_r270_anchor_lineage","missing_r270_anchor_lineage","wrong_r271_lineage_scope","missing_r271_lineage_scope","wrong_r272_scope_anchor","missing_r272_scope_anchor","wrong_r273_anchor_lineage","missing_r273_anchor_lineage","wrong_r274_lineage_scope","missing_r274_lineage_scope","wrong_r275_scope_anchor","missing_r275_scope_anchor","wrong_r276_anchor_lineage","missing_r276_anchor_lineage","wrong_r277_lineage_scope","missing_r277_lineage_scope","wrong_r278_scope_anchor","missing_r278_scope_anchor","wrong_r279_anchor_lineage","missing_r279_anchor_lineage","wrong_r280_lineage_scope","missing_r280_lineage_scope","wrong_r281_scope_chain","missing_r281_scope_chain","wrong_r282_chain_lineage","missing_r282_chain_lineage","wrong_r283_lineage_scope","missing_r283_lineage_scope","wrong_r284_scope_anchor","missing_r284_scope_anchor","wrong_r285_anchor_lineage","missing_r285_anchor_lineage","wrong_r286_lineage_scope","missing_r286_lineage_scope","wrong_r287_scope_anchor","missing_r287_scope_anchor","wrong_r288_anchor_lineage","missing_r288_anchor_lineage","wrong_r289_lineage_scope","missing_r289_lineage_scope","wrong_r290_scope_anchor","missing_r290_scope_anchor","wrong_r291_anchor_lineage","missing_r291_anchor_lineage","wrong_r292_lineage_scope","missing_r292_lineage_scope","wrong_r293_scope_anchor","missing_r293_scope_anchor","wrong_r294_anchor_lineage","missing_r294_anchor_lineage","wrong_r295_lineage_scope","missing_r295_lineage_scope","wrong_r296_scope_anchor","missing_r296_scope_anchor","wrong_r297_anchor_lineage","missing_r297_anchor_lineage","wrong_r298_lineage_scope","missing_r298_lineage_scope","wrong_r299_scope_anchor","missing_r299_scope_anchor","wrong_r300_anchor_lineage","missing_r300_anchor_lineage","wrong_r301_lineage_scope","missing_r301_lineage_scope","wrong_r302_scope_anchor","missing_r302_scope_anchor","wrong_r303_anchor_lineage","missing_r303_anchor_lineage","wrong_r304_lineage_scope","missing_r304_lineage_scope","wrong_r305_scope_anchor","missing_r305_scope_anchor","wrong_r306_anchor_lineage","missing_r306_anchor_lineage","wrong_r307_lineage_scope","missing_r307_lineage_scope","wrong_r308_scope_anchor","missing_r308_scope_anchor","wrong_r309_anchor_lineage","missing_r309_anchor_lineage","wrong_r310_lineage_scope","missing_r310_lineage_scope","wrong_r311_scope_anchor","missing_r311_scope_anchor","wrong_r312_anchor_lineage","missing_r312_anchor_lineage","wrong_r313_lineage_scope","missing_r313_lineage_scope","wrong_r314_scope_anchor","missing_r314_scope_anchor","wrong_r315_anchor_lineage","missing_r315_anchor_lineage","wrong_r316_lineage_scope","missing_r316_lineage_scope","wrong_r317_scope_anchor","missing_r317_scope_anchor","wrong_r318_anchor_lineage","missing_r318_anchor_lineage","wrong_r319_lineage_scope","missing_r319_lineage_scope","wrong_r320_scope_anchor","missing_r320_scope_anchor","wrong_r321_anchor_lineage","missing_r321_anchor_lineage","wrong_r322_lineage_scope","missing_r322_lineage_scope","wrong_r323_scope_anchor","missing_r323_scope_anchor","wrong_r324_anchor_lineage","missing_r324_anchor_lineage","wrong_r325_lineage_scope","missing_r325_lineage_scope","wrong_r326_scope_anchor","missing_r326_scope_anchor","wrong_r327_anchor_lineage","missing_r327_anchor_lineage","wrong_r328_lineage_scope","missing_r328_lineage_scope","wrong_r329_scope_anchor","missing_r329_scope_anchor","wrong_r330_anchor_lineage","missing_r330_anchor_lineage","wrong_r331_lineage_scope","missing_r331_lineage_scope","wrong_r332_scope_anchor","missing_r332_scope_anchor","wrong_r333_anchor_lineage","missing_r333_anchor_lineage","wrong_r334_lineage_scope","missing_r334_lineage_scope","wrong_r335_scope_anchor","missing_r335_scope_anchor","wrong_r336_anchor_lineage","missing_r336_anchor_lineage","wrong_r337_lineage_scope","missing_r337_lineage_scope","wrong_r338_scope_anchor","missing_r338_scope_anchor","wrong_r339_anchor_lineage","missing_r339_anchor_lineage","wrong_r340_lineage_scope","missing_r340_lineage_scope","wrong_r341_scope_anchor","missing_r341_scope_anchor","wrong_r342_anchor_lineage","missing_r342_anchor_lineage","wrong_r343_lineage_scope","missing_r343_lineage_scope","wrong_r344_scope_anchor","missing_r344_scope_anchor","wrong_r345_anchor_lineage","missing_r345_anchor_lineage","wrong_r346_lineage_scope","missing_r346_lineage_scope","wrong_r347_scope_anchor","missing_r347_scope_anchor","wrong_r348_anchor_lineage","missing_r348_anchor_lineage","wrong_r349_lineage_scope","missing_r349_lineage_scope","self_redeclared","altered_margin","altered_payload"}
        for n,decl,rs,w in cases:
            if n not in focus:continue
            r=gate(decl,rs,p,ctx,expected);assert r==w
            out.append(dict(group=list(g),case=n,result=r,declaration_pin=p,context_pin=pin(ctx),candidate_count=len(rs)))
    assert len(out)==10400
    if not include_methods:return dict(rows=out,source_margins=source)
    return dict(evidence_class="ACTUAL_HOST_SCM_GROUP_COUNT_R349_NEXT_LINEAGE_SCOPE",rows=out,source_margins=source,electronic_null=electronic_null(),time_block_null=time_block_null(),selection_null=selection_null(),shared_outcome_null=shared_outcome_null(),conditional_dependence_null=conditional_dependence_null(),missing_tie_null=missing_tie_null(),informative_missingness_null=informative_missingness_null(),selection_weight_null=selection_weight_null(),unknown_weight_bounds=unknown_weight_bounds(),mass_ratio_bounds=mass_ratio_bounds(),population_mix_bounds=population_mix_bounds(),uncertain_mass_mix_bounds=uncertain_mass_mix_bounds(),aggregate_mass_slice=aggregate_mass_slice(),aggregate_mass_strip=aggregate_mass_strip(),ratio_grid_strip_feasibility=ratio_grid_strip_feasibility(),continuous_shared_ratio_brackets=continuous_shared_ratio_brackets(),conditional_ratio_slice_exact=conditional_ratio_slice_exact(),joint_population_polygon=joint_population_polygon(),joint_population_four_dimensional=joint_population_four_dimensional(),exact_mass_strip_boundary=exact_mass_strip_boundary(),conditional_population_fixed_mass=conditional_population_fixed_mass(),conditional_mass_fixed_population=conditional_mass_fixed_population(),exact_joint_score_mass_frontier=exact_joint_score_mass_frontier(),exact_support_alternative_weights=exact_support_alternative_weights(),support_uncertain_weight_direction=support_uncertain_weight_direction(),support_coupled_weight_direction=support_coupled_weight_direction(),support_coupled_corridor=support_coupled_corridor(),corridor_recovery_threshold=corridor_recovery_threshold(),asymmetric_corridor_pareto=asymmetric_corridor_pareto(),shared_corridor_budget=shared_corridor_budget(),shared_minimum_cohort_coverage=shared_minimum_cohort_coverage(),shared_cohort_floor_thresholds=shared_cohort_floor_thresholds(),bounded_unknown_membership_floors=bounded_unknown_membership_floors(),unbalanced_unknown_denominator_floors=unbalanced_unknown_denominator_floors(),equal_move_budget_comparison=equal_move_budget_comparison(),bounded_denominator_interval_thresholds=bounded_denominator_interval_thresholds(),asymmetric_denominator_cap_thresholds=asymmetric_denominator_cap_thresholds(),directional_move_cap_thresholds=directional_move_cap_thresholds(),gross_net_cancellation_state_support=gross_net_cancellation_state_support(),analytic_fixed_net_count_intervals=analytic_fixed_net_count_intervals(),fixed_net_score_floor_intersections=fixed_net_score_floor_intersections(),analytic_minimum_cost_recovery=analytic_minimum_cost_recovery(),continuous_cost_ratio_optimal_intervals=continuous_cost_ratio_optimal_intervals(),minimax_ratio_regret=minimax_ratio_regret(),zero_regret_ratio_width=zero_regret_ratio_width(),multiplicative_zero_regret_width=multiplicative_zero_regret_width(),randomized_minimax_ratio_regret=randomized_minimax_ratio_regret(),finite_probability_grid_regret=finite_probability_grid_regret(),finite_grid_quantization_bound=finite_grid_quantization_bound(),asymmetric_endpoint_loss=asymmetric_endpoint_loss(),continuous_penalty_ratio=continuous_penalty_ratio(),fixed_mixture_penalty_uncertainty=fixed_mixture_penalty_uncertainty(),finite_penalty_excess_grid=finite_penalty_excess_grid(),exact_grid_probability_threshold=exact_grid_probability_threshold(),capped_exact_grid_coverage=capped_exact_grid_coverage(),modular_residue_coverage_gap=modular_residue_coverage_gap(),epsilon_constrained_denominator=epsilon_constrained_denominator(),certified_extended_epsilon_feasibility=certified_extended_epsilon_feasibility(),exact_bracket_resolution=exact_bracket_resolution(),exact_minimum_threshold_slack=exact_minimum_threshold_slack(),tightened_joint_minima=tightened_joint_minima(),exact_coverage_lower_witnesses=exact_coverage_lower_witnesses(),exact_coverage_threshold_regions=exact_coverage_threshold_regions(),exact_extra_denominator_cost_sensitivity=exact_extra_denominator_cost_sensitivity(),exact_inverse_ratio_cap_minima=exact_inverse_ratio_cap_minima(),exact_joint_absolute_relative_cap_frontier=exact_joint_absolute_relative_cap_frontier(),exact_supported_cap_tradeoffs=exact_supported_cap_tradeoffs(),exact_unsupported_convex_certificates=exact_unsupported_convex_certificates(),exact_strict_mixture_denominators=exact_strict_mixture_denominators(),exact_common_strict_mixture_grid=exact_common_strict_mixture_grid(),exact_eventual_common_mixture_grid=exact_eventual_common_mixture_grid(),exact_common_weight_overlap=exact_common_weight_overlap(),exact_minimum_shared_weight_cover=exact_minimum_shared_weight_cover(),exact_three_weight_common_grid=exact_three_weight_common_grid(),exact_eventual_three_weight_grid=exact_eventual_three_weight_grid(),exact_grid_cardinality_coverage_frontier=exact_grid_cardinality_coverage_frontier(),exact_unrestricted_grid_cover_dp=exact_unrestricted_grid_cover_dp(),exact_shared_weight_perturbation_slack=exact_shared_weight_perturbation_slack(),exact_maximin_weight_radius=exact_maximin_weight_radius(),exact_robust_radius_resource_frontier=exact_robust_radius_resource_frontier(),exact_inverse_robust_radius_thresholds=exact_inverse_robust_radius_thresholds(),exact_inverse_threshold_scalarization=exact_inverse_threshold_scalarization(),exact_global_lambda_region_sensitivity=exact_global_lambda_region_sensitivity(),exact_aggregate_formal_envelope=exact_aggregate_formal_envelope(),exact_inverse_aggregate_formal_budget=exact_inverse_aggregate_formal_budget(),exact_target_balanced_formal_weights=exact_target_balanced_formal_weights(),exact_continuous_normalized_gap=exact_continuous_normalized_gap(),exact_normalized_gap_integrals=exact_normalized_gap_integrals(),exact_cumulative_integral_zero=exact_cumulative_integral_zero(),exact_cumulative_discriminant_certificate=exact_cumulative_discriminant_certificate(),exact_cumulative_coefficient_boxes=exact_cumulative_coefficient_boxes(),exact_coupled_coefficient_scaling=exact_coupled_coefficient_scaling(),exact_normalized_ratio_polygon=exact_normalized_ratio_polygon(),exact_conditional_ratio_strip=exact_conditional_ratio_strip(),exact_analytic_ratio_extrema=exact_analytic_ratio_extrema(),exact_ratio_individual_caps=exact_ratio_individual_caps(),exact_continuous_cap_thresholds=exact_continuous_cap_thresholds(),exact_joint_cap_threshold_regions=exact_joint_cap_threshold_regions(),exact_joint_cap_region_areas=exact_joint_cap_region_areas(),exact_dimensional_boundary_metrics=exact_dimensional_boundary_metrics(),exact_retained_erosion_margins=exact_retained_erosion_margins(),exact_anisotropic_retained_erosion=exact_anisotropic_retained_erosion(),exact_budgeted_anisotropic_frontier=exact_budgeted_anisotropic_frontier(),exact_continuous_budget_phases=exact_continuous_budget_phases(),exact_inverse_retained_area_thresholds=exact_inverse_retained_area_thresholds(),exact_joint_threshold_budget_bands=exact_joint_threshold_budget_bands(),exact_coupled_threshold_budget_paths=exact_coupled_threshold_budget_paths(),exact_coupled_path_feasible_sets=exact_coupled_path_feasible_sets(),exact_simultaneous_coupled_path_sets=exact_simultaneous_coupled_path_sets(),exact_exclusive_coupled_path_sets=exact_exclusive_coupled_path_sets(),exact_coupled_path_overlap_ratios=exact_coupled_path_overlap_ratios(),exact_overlap_floor_threshold_classes=exact_overlap_floor_threshold_classes(),exact_overlap_joint_breakpoint_frontiers=exact_overlap_joint_breakpoint_frontiers(),exact_overlap_frontier_scalarization=exact_overlap_frontier_scalarization(),exact_overlap_continuous_weight_support=exact_overlap_continuous_weight_support(),exact_overlap_finite_grid_regret=exact_overlap_finite_grid_regret(),exact_overlap_uniform_grid_minima=exact_overlap_uniform_grid_minima(),exact_eventual_uniform_grid_thresholds=exact_eventual_uniform_grid_thresholds(),exact_nonuniform_candidate_grid_minimax=exact_nonuniform_candidate_grid_minimax(),exact_nested_candidate_grid_densification=exact_nested_candidate_grid_densification(),exact_targeted_candidate_grid_refinement=exact_targeted_candidate_grid_refinement(),exact_bounded_candidate_pruning=exact_bounded_candidate_pruning(),exact_simultaneous_optimal_path_union=exact_simultaneous_optimal_path_union(),exact_single_loss_union_resilience=exact_single_loss_union_resilience(),exact_pair_loss_union_resilience=exact_pair_loss_union_resilience(),exact_minimal_triple_obstructions=exact_minimal_triple_obstructions(),exact_minimal_fourth_obstructions=exact_minimal_fourth_obstructions(),exact_complete_family_transversals=exact_complete_family_transversals(),exact_feasible_loss_cardinality=exact_feasible_loss_cardinality(),exact_maximal_feasible_loss_sets=exact_maximal_feasible_loss_sets(),exact_maximal_extension_multiplicity=exact_maximal_extension_multiplicity(),exact_cardinality_extension_moments=exact_cardinality_extension_moments(),exact_third_cardinality_extension_moments=exact_third_cardinality_extension_moments(),exact_fourth_cardinality_extension_moments=exact_fourth_cardinality_extension_moments(),exact_fifth_cardinality_extension_moments=exact_fifth_cardinality_extension_moments(),exact_sixth_cardinality_extension_moments=exact_sixth_cardinality_extension_moments(),exact_extension_transform_inversion=exact_extension_transform_inversion(),exact_single_support_ablation=exact_single_support_ablation(),exact_pair_support_ablation=exact_pair_support_ablation(),exact_triple_support_ablation=exact_triple_support_ablation(),exact_fourth_support_ablation=exact_fourth_support_ablation(),exact_all_order_support_ablation=exact_all_order_support_ablation(),exact_ablation_inverse_sensitivity=exact_ablation_inverse_sensitivity(),exact_admissible_owner_transfer=exact_admissible_owner_transfer(),exact_balanced_two_unit_owner_transfer=exact_balanced_two_unit_owner_transfer(),scope="ordinary synthetic typed group payload count, missing/type/value and independent count-pin and declared group-context scope and typed lineage and expected count and typed expected lineage, scope, ancestry and ancestry-scope and next chain distinct",actual_sensing=False,actual_communication=False,entity_identified=False,measured_false_positive_rate=None)
if __name__=="__main__":print(json.dumps(packet(),indent=2))
