# BR-002 · Stock engines and winning outlets

Draft research against [BR-001C](https://github.com/swestdahl/recombinator/tree/41de64b11ce391126cd3ee2d891823b33611a27a/research/v2/br-001c). Read [the three Hullbreaker audits](Hullbreaker.md) and [PH-004 handoff](PH-004.md). No bracket calls, bans, catalog records or upstream fixtures are changed.

| Inventory | Minimal reviewed engine | Net per pass | What actually wins |
|---|---|---|---|
| 007 Mind Flayarrrs | Horror, Sol Ring, Everflowing Chalice | +1 colorless | Add Arcane Signet, Woe Strider and Dusk Mangler. The six-card macro drains four from every opponent without spending a card, life or mana reserve. |
| 008 Fae Dominion | Horror, Sol Ring, Cloud of Faeries, plus ordinary land mana | zero with one Island, +U with two | Add Obyra. One life each per Cloud entry, even at mana parity. Bauble repeats without a qualifying entry. |
| P.004 Terrors of the Abyss | Horror, Sol Ring, Arcane Signet | zero | No supported kill. Both triggers are committed. Some leaked text remains unresolved. |

## Inventory and coverage

* [178 stock rows](stock-scope.csv) · [43 stock witnesses](engines.psv) · [machine records](stock.jsonl) · [stock outlet review](stock-review.jsonl)
* [Four provisional rows](provisional-scope.csv) · [one provisional witness](provisional.jsonl) · [provisional outlet review](provisional-review.jsonl)

The 43 stock records cover 24 decks, including all 13 C renewable routes and additional named PC witnesses. The provisional record covers C's remaining renewable route. Source discovery used C’s route rows, the 178 historical source pointers, their batch notes and the later Sliver audit. Input scope is same-turn recurrence already identified or directly derived from those witnesses. Records are representative paths with explicit substitutions. Different opening resources and outlet configurations can share a record. The scope ledgers distinguish a missing retained witness from an absence proof. This is not a new all-subset combo search. Prior publisher gaps remain.

**Activity** means a specified next occurrence can be produced. **Neutral** restores enabling resources without a demonstrated spendable surplus from the core. Damage, temporary history, spent attackers and queued work are tracked separately. **Positive** can accumulate a usable resource or board advantage, sometimes after a finite startup deficit. **Interaction** needs a renewable way to pay and a continuing legal target. Removing all eligible permanents saturates the output. A triggered ability already spent restoring the engine cannot simultaneously interact with a different object.

**Intrinsic** means the stated core itself can deliver lethal from the described state. **Deterministic** means a named stock extension supplies a finite lethal sequence against arbitrary finite ordinary life totals under the explicit conditions. **Conditional** depends on further conversion, attack access, opposing inputs or a bounded threshold. **None** means no scaling win established on that path. **Unresolved** preserves evidence gaps. All lines assume legal priority, no disruption, no unmentioned compulsory triggers, no prevention, no loss replacement and legal targets. Selector costs and assembly odds are outside these labels. A win always takes a finite number of iterations. No result estimates draw consistency.

| Stock witness outcomes | Count |
|---|---:|
| Intrinsic | 4 |
| Deterministic with stock extension | 16 |
| Conditional | 18 |
| No established scaling kill on path | 5 |

22 neutral and 21 positive core witnesses. Do not sum this table into deck power rankings. Several records share a deck. The Terrors uncertainty is outside all stock totals.

## Findings beyond Horror

* **Counter Blitz** restores one Ballista counter without Scales. Hardened Scales turns that restoration into a bank of damage. Start at two so the Ballista survives payment. See [Gatta and Luzzu](https://mtg.wtf/card/fic/19/Gatta-and-Luzzu).
* **Blight Curse** has a printed death converter. [Grave Venerations](https://mtg.wtf/card/ecc/9/Grave-Venerations) drains on own creature deaths, including tokens. With Blowfly, order the drain and replacement creation above the already-targeted next counter. Keep Auntie Ool and The Scorpion God off the battlefield for the uncapped witness. Ool's mandatory draw is a real clock. This resolves the open lead in batch 004.
* **Breed Lethality** needs only three named pieces for the split-payment witness. Remove a counter from [Crystalline Crawler](https://mtg.wtf/card/plst/C16-54/Crystalline-Crawler) for mana and a different counter from [Ghave](https://mtg.wtf/card/c16/200/Ghave-Guru-of-Spores) to make the Saproling. [Cathars’ Crusade](https://mtg.wtf/card/inr/483/Cathars-Crusade) returns one to each. Ghave needs two before payment because it is a 0/0. Crawler is a 1/1. Spending both counters on Crawler instead needs the modifier in D368. Growing bodies do not by themselves win this turn.
* **Eldrazi Incursion** preserves pending lower triggers. Copied spells do not count as casts. D097's Fleshraker pays in Spawn and deals damage. D098's Redeemer requires three earlier nontoken deaths, and its Scions cannot supply that history. Pending spell copies accumulate, so only the enabling projection recurs. The first delta counts the initial two copied spells, not a constant stack-growth rate.
* **Sliver Swarm** has three distinct life-restoration paths. A second Lavabelly grant, lifelink on actual damage or an additional replicated entry can repay Hibernation. Start above two life. See [the earlier audit](../pc-001-phase2-sliver-swarm-audit-v1.md).
* **Jeskai Striker, Mystic Intellect and Nature’s Vengeance** renew copies above a stationary target. Distinguish spell copies from casts, and copying a copy instruction from repeatedly resolving its seed. Only the Jeskai witness demonstrated a scalable stock mana observer. Mystic Intellect's historical legality hold remains.
* **Combat engines** distinguish adding combats from winning them. Satya’s attacking token was not declared. Saheeli’s beginning-combat copy can be declared immediately. Stone Idol counts attackers and Basker counts controlled creatures. A postcombat commander trigger or extra turn is a different time domain.

## Negative and unresolved edges

* 016 Gitrog/Dakmor consumes library. 017 Vrondiss fails survival without durable protection. 018 Gilraen/Bell-Ringer and 019 Fifth Doctor/Adric lack proven renewable creature mana. 089 Guide/Image lacks a reusable sacrifice witness on the recorded line.
* 105 Dualcaster Mage has flash. Correcting D307 timing alone does not regenerate a copy instruction. 116 Inalla’s Necromancer line still needs paid renewal and a sacrifice path. 120 Breath of Fury cannot immediately attack with a new Saproling absent haste. 154 Goldlust Triad’s combat-damage Treasures do not fund the current Charger attack trigger. One hit per opponent at a four-player table also falls short of seven for the next payment. 166 Whitemane Lion still spends white mana.
* 051 and 067 have finite threat or win routes. 115 needs a Vampire and kills one player. These remain in historical records rather than being promoted to renewable witnesses.
* P.001 Gallorte waits for another second main. P.002 Hanno uses end-step timing and schooling consumes counters. P.003 Blood costs a discard, a tap and mana. The 101 reported slots and the separate Jaws/Spawn interpretation remain in C. No automatic promotion of any leaked list.

## Reproduce

From research/v2/br-002 on Python 3.11+ with the parent evidence present

    python3 build.py --check
    python3 -m unittest -v

Run python3 build.py to regenerate only local outputs. Source contracts are UTF-8 pipe-delimited files. The provisional row shares the engines.psv header. SHA-256 checks cover the decompressed stock and frozen provisional manifest. The role review covers all 300 slots across the three case decks using one row per printed name and a quantity. Sources include [batch 003](../pc-001-batch-003.md), [the stock pointers](../br-001-stock.csv), [C provisional evidence](../br-001c/README.md) and card links in the case report. Only the selected executable witnesses were replayed. No live Phase, Rust or production Fingerprint execution is claimed.
