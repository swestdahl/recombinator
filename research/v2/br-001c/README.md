# BR-001C • Cardinality and provisional Nauctis review

Stacked on [revision B at 4367ba5](https://github.com/swestdahl/recombinator/tree/4367ba5bd2fb7767fd5b7c041ae43da7b1185c4f/research/v2/br-001b). Research checkpoint only. No change to the catalog, the league rules or the historical evidence.

[Stock projections](stock.csv) · [Stock routes](stock_routes.csv) · [Stock totals](stock_totals.csv) · [Provisional projections](nauctis.csv) · [Provisional routes](nauctis_routes.csv)

## Decision rule

B labels synthetic renewable A, A+B and A+B+C as pairs when they need no outside support. The regression reproduces this on B before checking C. B is called only for historical replay and shared input/screen utilities. C reclassifies the routes independently.

* Named count counts distinct core cards in the semicolon-separated field. A named commander counts. Tokens and fungible inputs do not. Invalid, duplicated or absent names fail validation. Identity normalization covers front names, apostrophes and the specified Jaws alias, with no claim of comprehensive Oracle matching.
* Self-sufficiency asks whether the stated outcome requires another function or a resource borrowed from an opponent. A generic spell, spare creature or counter source remains support even if interchangeable. A recipient, ordinary combat opportunity or legal target is separately visible. Venser requires a recipient but the deck supplies the donated permanent. Deliberate theft of an opponent's resources is treated conservatively as dependent.
* Only a self-sufficient **exactly two-card** renewable line or finite table win enters the planned-pair test. Scheduled engines need another turn or phase. Bounded engines consume resources without replenishing them. Conversion is independent of the number of cards. A reusable cast sequence can lack a kill.
* Intent requires a separate demonstration and source locator. The program checks locator form. Human review must establish that it documents intent. No captured route has such evidence. A hypothetical planned route can get a B4 recommendation while the evidence-only scenario withholds that promotion. Unknown intent does not establish accidental inclusion. Neither output grants permission to play a known combo at a lower table.
* [December Wizards guidance](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026) distinguishes intended combos from accidental opportunities. The cardinality test, B2 comparison baseline, B3 discussion of renewable engines and assisted eliminations, and these intent scenarios are local proposals. Preserve list floors, B's independent PC engine judgements, B5 land calls and legality holds. B2 here measures screened restrictions only. Deck speed, optimal play, undiscovered combos and actual bracket suitability remain open.

## Stock results and tracker comparison

| Scenario | B2 | B3 | B4 | B5 | Hold |
|---|---:|---:|---:|---:|---:|
| B and C factory, planned |134|33|6|2|3|
| B and C league, planned |135|33|6|2|2|
| C league, documented intent only |135|39|0|2|2|
| League planned, full bans |5|3|1|0|0|
| League planned, alternate required |1|2|0|0|0|
| League planned, remaining catalog |129|28|5|2|2|

No deck changes among 178. The synthetic cases and the new three-card loop expose a defect the original 20 routes did not. PC-D621 remains two Mossfire Valleys in factory and one exchanged for Nissa, Voice of Zendikar in league only.

[Tracker snapshot](https://github.com/swestdahl/PreCon/blob/09c0a70011ba8ab4f8597617bf7f66659cd81cde/index.html) · [extracted names and restrictions](tracker.json). Full bans take priority over commander flags. The three additional alternate requirements are Breed Lethality, Elven Empire and Timeless Wisdom. These are catalog-level comparisons, not simulations with alternate commanders. Goblin Storm is the only full ban among the six projected B4s. Family Matters, Miracle Worker, Creative Energy, Multiverse Reforged and 20 Ways to Win lack a full ban. Both B5 land cases also lack a full ban. A bracket threshold alone would not reproduce the league list.

## Separate provisional evidence

[PC-001-P original intake](https://github.com/swestdahl/recombinator/blob/07c7d43df17d2aa16bcc35aa39bac839a90c4bec/research/v2/provisional/nauctis/intake-v1.json) · [DeckCheck transcriptions](https://deckcheck.co/blog/nauctis-commander-precons) · [MTG Oracle overview](https://www.mtgoracle.gg/news/nauctis-commander-decklists-leaked) · [frozen name/quantity inputs](provisional.json). Reviewed December 14, 2026. DeckCheck provides all four inventories. MTG Oracle copy lists match the first two and differ in one name for Sharks. Secondary sites can share the same upstream leak. No official deck designation or release verification. No promotional path into the stock input.

| Deck | Reported slots | Screen | Comparison and uncertainty |
|---|---:|---|---|
| [Seal the Deal](https://www.mtgoracle.gg/precons/seal-the-deal) |100|B2, prioritize playtesting|Gallorte, Manufactor and Fireweaver deal 4X per opponent in the ideal second main. Four uninterrupted triggers at X=1,2,3,4 total 40. Opponents each get ten Treasures over the same period. Unlike banned Goblin Storm the line does not renew its own phase. Test clock and shutdown options before treating B2 as a fit.|
| [Merfolk Regiment](https://www.mtgoracle.gg/precons/merfolk-regiment) |100|B2|Hanno must remain tapped through resolution. Resolve his trigger before Commerce untaps. Schooling consumes counters and excludes token recipients. Compare banned Sliver Swarm and conditional Elven Empire for board scaling, without assuming typal synergy alone warrants a ban.|
| [Blood in the Water](https://www.mtgoracle.gg/precons/blood-in-the-water) |101|Hold, B2 sensitivity|Shredmouth resembles banned Edgar Markov in supplying value from the command zone. The reported trigger needs a Shark attack, and converting Blood to a token with Carcha spends mana and a land card. The +3/+3 bonus needs the battlefield. Review commander and deck restrictions separately.|
| Terrors of the Abyss |100, earlier 61|B3 discussion|Hullbreaker Horror, Sol Ring and Arcane Signet form a self-sufficient **three-card** cast loop. No net mana or verified automatic kill. Compare the stock Hullbreaker lines in 007/008. A one-time command-zone mill does not supply repeated reanimation from that zone. The later transcription fills a prior evidence gap, pending official reconciliation.|

**Sharks identity.** Use the league researcher's clarification that Spawn of Kalekao is the Universes Within reprint of Jaws, Relentless Predator. DeckCheck gives two Spawn, MTG Oracle one Spawn and one Jaws. Both normalize to quantity two for one identity. Preserve both slots in the raw total. Removing just the duplicated identity gives a hypothetical 100-card list with a B2 screen. This does not establish the printed list. The candidate analysis is unchanged in that scenario.

**Loop witness.** With Horror and untapped Ring in play, cast Signet using Ring. Return Ring with the trigger before Signet resolves. Tap Signet for a commander color to cast Ring. Return Signet on that trigger and resolve Ring. Hand, battlefield, readiness and mana return to the start. Removing either rock prevents renewal. Record the cast and entry events separately from a payoff.

None of the four names appears in the tracker. Unlisted does not mean approved. No named Game Changer, named ban or watched land-denial match surfaced in these transcriptions. No planned pair emerged among ten selected provisional routes. This is a targeted review of reported text, not an exhaustive legality, Oracle, intent or win-rate audit. Recheck quantities, identity, commander text and lists on release. Do not infer a ban from these results alone.

## Reproduce

Python 3.11+, standard library, from research/v2/br-001c

    python3 harden.py --check
    python3 -m unittest -v
    (cd ../br-001b && python3 build.py --check && python3 -m unittest -v)

Run python3 harden.py to regenerate only the five C CSVs. The loader pins the provisional and tracker inputs, replays B from its pinned evidence and compares every B output. Stock totals iterate over stock records only. Tests include malicious cardinalities, missing evidence, opponent support, alias collisions, cross-cohort injection, zero-net closure and all 178 historical calls.

Optional source checks use python3 tracker.py PATH_TO_PINNED_INDEX_HTML and python3 reconcile.py DC1 DC2 DC3 DC4 ORACLE1 ORACLE2 ORACLE3 with plain copied deck text in table order, starting at the first quantity. These checks ran against the retrieved catalog declarations and seven list transcriptions. The offline tests require neither live service.
