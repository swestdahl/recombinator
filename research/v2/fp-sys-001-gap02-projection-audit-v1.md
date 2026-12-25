# FP-SYS-001 GAP-02 — projection audit v1
Pinned Fingerprint c9c0850d0f70f922530a55ed3c4834e84b375fbc. GAP-01 v1 dc121ace4cd7e4479997598aafcb41b3ab9c0ebd and v2 273c2bb7667cb459f7b5cd1cd11c80cdd1b17704 remain open for runtime controls. Static audit only.
## Sources
catalogue.py a56369e5d5342ebbfc118f17ee970161bcbe6803: CAUSES, _ev, summarise, resource_outputs, CONSUMES_RESOURCE, _index_card, index.
synergy.py 11a21565ec148bbc1f68eeb9047b3ac9845e57b3: _subject_ok 137–166, _produced_closure 328–375, _resources 508–541.
semantic_ir.py pinned revision above: _instruction_events 2329 onward, _substitution_match, _potential_treasure_producer, build_postings 2395 onward.
## Findings
G02-01 resource_outputs maps all CREATE_TOKEN to CREATURE; _resources compares category only (except skips MANA), no cost object-type check. Synthetic Treasure/Food/Clue vs creature-sacrifice controls, creature token positive. Actual emitted edge labels and incidence not executed.
G02-02 CONSUMES_RESOURCE maps all SACRIFICE to CREATURE. Test sacrifice artifact vs creature vs land vs any permanent, including artifact creature intersection. Do not replace one coarse category with mutually exclusive categories.
G02-03 _produced_closure overwrites base object_type/kind/controller from object_count prerequisite. Count population and produced object must remain distinct. Synthetic create Treasure for each creature you control; reverse control create creature token for each artifact. Test downstream listener predicates and quantity separately.
G02-04 CAUSES RECUR -> ENTER_BATTLEFIELD without destination discrimination; _ev omits destination even though parser captures it. Test return creature card to hand vs battlefield; preserve conditional entry and zone identity.
G02-05 resource_outputs maps RECUR and PUT_ONTO_BATTLEFIELD to GRAVEYARD_CARD; EXILE cost maps to same category regardless origin. Test graveyard depletion vs replenishment and hand-to-battlefield deployment. Do not infer actual availability from coarse support.
G02-06 _ev omits token characteristics, destination, resolved referent, subject and several structured qualifiers; full source text survives. Inventory fields lost intentionally vs accidentally; distinguish legacy compatibility from new IR.
G02-07 IR postings are card-level event categories with separate modifier/suppressor/replacement/quantity/copy/sacrifice indexes. This is not intrinsically a defect; exact evaluator must filter. Unknown instructions populate fallback_unknown. Test candidate recall in GAP-03 rather than demand fully typed index.
## Reuse
IR _substitution_match checks creature types and artifact subtype union with explicit unknown. _potential_treasure_producer retains unknown subtype candidates. _instruction_events admits executable token/draw producers only. Reuse typed output characteristics and existing predicate evaluation; do not promote coarse legacy resource labels to executable facts.
## Next
Runtime controls should compare extraction, legacy facts, direct legacy edge, raw IR and indexed retrieval. Preserve unknown/unsupported. No production changes, no corpus counts, no runtime tests. Priority: G02-03 role conflation and G02-04 zone direction, then G02-01/02/05 typed resource compatibility. GAP-03 candidate parity next.