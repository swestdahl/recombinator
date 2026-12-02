# REC-001 — 2026-12-02 — Boundary discrimination pilot

Frozen index blob independently fetched at baseline commit and current main: 81cfc62173e752c4fc10458d906f7b3c2e015156 (identical). No v1 edits.

## Method
Seven purposively selected commanders across event, zone, permission, agency and predicate domains. Fresh Oracle transcriptions and rulings retrieved from mtg.wtf, independent of catalog summaries, not direct Gatherer certification. Manual retrospective open-book annotation; not blind, not an engine test. V1 comparator uses existing tags AND why summaries, marks absent explicit information unknown rather than false. V2 is manually expanded from sources; expected answers and v2 annotations share evidence, so score is descriptive coverage, not independent predictive accuracy. Cases selected after seeing source text. No gameplay simulation.

| Card | Query | Expected | V1 explicit answer | V2 annotation |
|---|---|---|---|---|
| Yarok | extra trigger | true | true | true |
| Yarok | extra entry | false | false | false |
| Yarok | opponent entry triggers own permanent | true | unknown | true |
| Yarok | replacement counter doubled | false | unknown | false |
| Obeka | extra upkeep | true | true | true |
| Obeka | extra draw step | false | unknown | false |
| Gonti | cast exiled spell after removal | true | unknown | true |
| Gonti | play exiled land | false | unknown | false |
| Gonti | new controller inherits permission | false | unknown | false |
| Elsha | cast top noncreature with flash timing | true | true | true |
| Elsha | play top land | false | unknown | false |
| Elsha | cast top creature | false | false | false |
| Roon | return to owner | true | unknown | true |
| Roon | return commander moved to command zone | false | unknown | false |
| Volo | copy disjoint creature spell | true | true | true |
| Volo | copy overlapping graveyard type | false | false | false |
| Volo | copy counts as cast | false | unknown | false |
| Zimone | later resolution turns eligible permanent up | true | true | true |
| Zimone | turning up causes entry | false | unknown | false |
| Zimone | instant turns face up | false | unknown | false |

Counts: {"v1":{"correct":8,"wrong":0,"unknown":12},"v2":{"correct":20,"wrong":0,"unknown":0}}. V1 abstains on 12 cases; no demonstrated false positives under conservative interpretation. V2 annotations cover all cases by construction; no claim of superior predictive accuracy.

## Paired records and source provenance (retrieved 2026-12-02)
- Yarok [5,14]: https://mtg.wtf/card/m20/220/Yarok-the-Desecrated . V2: static modifier adds a trigger occurrence, not a copy operation; entering permanent can be opponent-controlled, triggered ability source must be your permanent. Replacement effects excluded. Measurement: triggers per qualifying entry, not entries per turn.
- Obeka [9,7]: https://mtg.wtf/card/otj/222/Obeka-Splitter-of-Seconds . Combat damage to player, amount d, resolution schedules d additional upkeep steps after current phase; no draw/untap in added beginning phases. No mana activation cost. Measurement: added upkeep steps per damage event.
- Gonti [3,19,21,4]: https://mtg.wtf/card/sld/1566/Gonti-Lord-of-Luxury . Entry trigger targets opponent; controller selects one of top four, exiles face down, gets personal cast permission while exiled, normal timing and costs, flexible mana types. Permission persists after source leaves or changes control; land excluded. Storage is derived relation, not separate game action.
- Elsha [3,17,19,9]: https://mtg.wtf/card/c19/40/Elsha-of-the-Infinite . Continuous look and noncreature cast permission from own library top, flash timing override, costs remain; no pre-cast movement or stored entitlement. Top card changes dynamically; optionality not guaranteed. Prowess outside this scoped test.
- Roon [3,9]: https://mtg.wtf/card/sld/2173/Roon-of-the-Hidden-Realm . Pay two generic and tap; another target creature, exile then delayed return to owner at next end step. Commander moving to command zone breaks return. Not a play permission; delayed return is linked to specific exiled card. Token return not tested here.
- Volo [15,5]: https://mtg.wtf/card/afr/238/Volo-Guide-to-Monsters . Own creature spell cast, no shared creature subtype with own controlled creatures or creature cards in own graveyard, copy spell. Distinguish copy from cast; no extra mana payment for copy. Composition is deck-level; eligibility is dynamic.
- Zimone [8,19,10]: https://www.mtg.wtf/card/dsc/8/Zimone-Mystery-Unraveler . Own land entry; first resolution each turn manifests dread, later resolution optionally turns own permanent face up. Instant/sorcery cannot turn face up; no new entry. No separate activation payment. Track ability resolution index, not lands played.

## Structural changes proposed (not adopted)
1. Split Resource Migration into zone transition and permission; storage is a derived relationship requiring a retained object and retrieval path, not primitive. Gonti vs Elsha vs Roon distinguish these.
2. Split permission into action verb, actor, object selector, zone, duration, timing override, cost override and dependency on source. Gonti and Elsha differ on source persistence and selector.
3. Separate trigger occurrence modifier from copying a stack object. Yarok is not a copy effect. Obeka schedules steps. Volo copies spells. All three can increase downstream yield but cannot substitute for each other.
4. Threshold record must identify counted entity and scope. Zimone counts resolutions of its ability, not land plays.
5. Keep Event Interception quarantined; no independent operation established by this sample.
6. Record unknown separately from false. V1's compactness is not itself an error.

## Historical stock membership
Official 2019 Mystic Intellect list includes Elsha in the 99 under Sevinne: https://magic.wizards.com/en/news/feature/decks-commander-2019-edition-2019-08-08 . Official Jump Scare! list includes Zimone and Evolving Wilds: https://magic.wizards.com/en/news/announcements/duskmourn-house-of-horror-commander-decklists . Candidate recipe: with Zimone and an unused first-resolution gate, play Evolving Wilds, resolve manifest dread, then activate Wilds for another land entry and later face-up action. Wilds text not independently retrieved in this run; recipe is membership-supported hypothesis, not verified trace. No deck-level performance or independence claim.

## Next experiment
Freeze this pilot as training data. Hold out fresh cards and independently author expected labels before evaluating structured records. Compare equal evidence budgets (same Oracle input for v1 and v2), measure wrong answers, abstentions, and recipe completeness separately. Retrieve Wilds text and test actual trace, including empty library and countered trigger. New-card intake deferred this run to avoid diluting controls. No invented mechanics.
