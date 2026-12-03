# V2-002 — Functional interchangeability (2026-12-02)
V1 index verified unchanged: 81cfc62173e752c4fc10458d906f7b3c2e015156.
Sources actually retrieved: https://magic.wizards.com/en/news/feature/double-masters-2022-release-notes-2022-06-24 ; https://www.magic.wizards.com/en/news/feature/core-set-2020-release-notes-2019-06-25 ; https://magic.wizards.com/en/news/feature/the-lost-caverns-of-ixalan-release-notes ; https://mtg.wtf/card/lcc/116/Strionic-Resonator ; https://mtg.wtf/card/soc/272/Hardened-Scales .
## Executed fixture
Column order Pan/Yarok/Throne/Resonator. Each row is independent, one ordinary unrestricted base trigger if indicated. Matching source means another creature of chosen type, except synthetic Throne self-trigger. Ready means legal stack target, mana and untapped Resonator. Entry source/controller checked separately from entrant. Death assumes last-known source characteristics/control. No game simulation.
| Case | Expected | Actual |
|---|---|---|
| Matching creature ETB |1111|1111|
| Nonmatching creature ETB |1101|1101|
| Artifact ETB |1101|1101|
| Ordinary land enters; matching source |0111|0111|
| Noncreature nonartifact enchantment enters; matching source |0111|0111|
| Creature enters; enchantment source |1101|1101|
| Matching attack |0011|0011|
| Matching death |0011|0011|
| Nonmatching attack |0001|0001|
| Opponent controls trigger/source |0000|0000|
| Replacement, no trigger |0000|0000|
| Matching ETB; Resonator unavailable |1110|1110|
| Ordinary land; enchantment source |0101|0101|
| Matching spell-cast trigger |0011|0011|
| Throne itself; hypothetical granted ETB |1101|1101|
| Opponent's entrant; own matching source |1111|1111|
64/64 agreement, positive counts 7,10,8,13. Naive all-positive baseline 38/64, 26 false positives; NOT an actual v1 score. Labels and evaluator authored from same rules: encoding consistency, not independent blind validation. Evaluator for these restricted fixtures: if !own || !trigger return 0000; otherwise [entry && entrant artifact/creature, entry, source other matching creature, ready]. Multi-type objects and source/ability-control divergence not represented.
## Qualitative extensions (rules-derived, not executed simulation)
Modal trigger: independent occurrences permit separate modes; stack copy inherits selected mode, new targets possible but number and division fixed. Panharmonicon+Yarok on qualifying event: three occurrences, not four. Resonator copies one of these for four instances, not twice the set. Three qualifying entries between untaps: each applicable static modifier adds three occurrences; Resonator generally adds only one copy with payment absent untap effects. Replacement effects aren't triggered abilities. Static modifier removal after triggering doesn't undo existing instances; copy target removal before resolution defeats copy. Scope inclusion is directional, and color identity, mana, card type, and commander access matter.
## Ontology consequences
Separate entrant/event cause and ability source, source/controller and beneficiary, last-known information, evaluation time, choice-binding stage, resource availability, additional occurrence vs stack copy. Compare outcome vectors, not a scalar similarity. Broader eligibility does not guarantee higher production. No universal substitute demonstrated. Next: independently authored holdouts and multi-event stateful accounting, then actual deck reconstruction. No v1 changes.