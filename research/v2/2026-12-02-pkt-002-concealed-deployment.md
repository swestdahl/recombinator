# PKT-002 — Concealed Deployment (2026-12-02)

User-supplied 60-card specimen; exact list:
```
4 Botanical Sanctum
3 Breeding Pool
4 Daydream
4 Deep Space 9
4 Ghalta, Stampede Tyrant
4 Growing Dread
3 Hallowed Fountain
2 Koma, World-Eater
2 Llanowar Elves
4 Manifest Dread
3 Progenitus
4 Raph & Mikey, Troublemakers
4 Splash Portal
1 Springleaf Drum
4 Starting Town
4 Summon: Knights of Round
3 Temple Garden
3 Web of Life and Destiny
```
17 lands, 24 expensive permanent payloads (17 creatures, 4 Spacecraft, 3 enchantments), 8 manifest enablers, 8 blink spells, 3 other acceleration slots. 44 permanent cards total. No full current format legality audit.

## Sources actually retrieved 2026-12-02
- https://magic.wizards.com/en/news/feature/duskmourn-house-of-horror-mechanics
- https://magic.wizards.com/en/news/feature/commander-2018-edition-release-notes-2018-07-27 (face-down object returns face up)
- https://www.mtg.wtf/card/dsk/216/Growing-Dread (face-up action is not entry; face-down characteristics)
- https://mtg.wtf/card/sos/9/Daydream
- https://mtg.wtf/card/blb/74/Splash-Portal
- https://www.mtgsalvation.com/cards/teenage-mutant-ninja-turtles/70885-raph-mikey-troublemakers
- https://mtg.wtf/card/lci/185/Ghalta-Stampede-Tyrant
- https://mtg.wtf/card/trk/263/Deep-Space-9
- https://mtg.wtf/card/om1/120/Web-of-Life-and-Destiny
- https://mtg.wtf/card/fin/36/Summon-Knights-of-Round
- https://mtg.wtf/card/pfdn/121s/Koma-World-Eater
- https://mtg.wtf/card/fdn/244/Progenitus
- https://magic.wizards.com/en/news/announcements/banned-and-restricted-november-30-2026 (future rotation discussion)
These are retrieved mutable web records, not archived Oracle snapshots.

## Goldfish witness, not frequency
T1 Botanical Sanctum, Llanowar Elves. T2 untapped Temple Garden, pay 1G with Sanctum and Elf for Manifest Dread, choose Raph & Mikey from top two. W Daydream on face-down creature; returns as 8/8 with haste and trample. Declare attack; first creature revealed is Ghalta (12/12 trample), enters tapped attacking. Ghalta can deploy additional creature cards from hand, but those do not enter attacking or retroactively attack. Unblocked damage 20. Splash Portal instead produces 19 in otherwise identical line. No interference, favorable ordering, not a probability claim. Two drawn lands, Elf, manifest spell, blink spell plus library payloads.

## Deep Space 9 branch
Manifest can conceal noncreature permanent cards, allowing creature-targeting blink to deploy an artifact or enchantment face up. Deep Space 9 costs nine and is a Spacecraft, not a creature card; it enters and each upkeep deploys permanent cards among four exiled cards. Its station 9+ anthem is a separate condition; not required for deployment. It can hit lands and noncreature permanents, unlike Ghalta, Raph/Mikey or Web. Web checks five at beginning of combat and deploys at most one creature, not attacking; Raph/Mikey scans to first creature and puts it attacking. Knights supplies three 2/2s on first chapter and repeats through chapter IV; convoke can use bodies even with summoning sickness, but bodies tapped for convoke are not available for ordinary attacks. Ghalta from hand can only deploy creatures; no Deep Space 9 or Web. Koma's output requires combat damage to player; Progenitus has protection when face up, not while manifested. No proof of sustained recursive chain.

## Packet boxes and negative controls
- Concealed Deployment: temporary characteristic substitution makes an underlying noncreature card eligible for creature-targeting effects. Face-up action alone is not blink. Instant/sorcery underlying card cannot return as permanent.
- Deployment Fan-out: deployed permanent unlocks multiple further deployments. Distinguish hand inventory vs library search vs fixed sample, one vs many, creature-only vs permanent domain.
- Triggered Entry vs Attack vs Damage: Ghalta, Raph/Mikey, Koma represent separate gates; entering attacking is not declared attack. Web deployment at beginning of combat does not grant haste.
- Functional Deployment Curve: printed mana value vs actual setup cost; payloads need not share colors with setup spells. Low land count is a design risk, not proven optimal.
- Threshold-sensitive substitution: Daydream vs Splash Portal differ in color, counter, flashback, conditional draw. None of listed large creature payloads qualifies for Splash Portal's Bird/Frog/Otter/Rat draw; no universal equivalence.
- Payload recursion in dependency graph: DS9 and Ghalta can act as both output and new deployment engine. Distinguish finite cascading deployment from sustainable feedback; actual Magic cascade keyword not implicated.
- Failure domains: removal of 2/2 before blink resolves; countering enabler; entry suppression; unfavorable library samples; duplicate legendary cards; insufficient colored mana; payloads stranded in hand without Ghalta; no claim of interaction-proof line.

## Next tests
Measure actual turn-two setup and lethal rate separately, using seeded draws, legal mulligan policy, land availability and life payments, source/target eligibility, legend rule, no-interaction baseline and removal perturbation. Compare PKT-001 temporary discounted deployment with PKT-002 hidden-characteristic deployment. No measured results yet. Frozen V1 verified before write; no active Fingerprint edits.
