# PKT-004 — More Infinite / Reciprocal Activation (2026-12-02)

User-supplied 60-card specimen, exact list:
```
2 Axgard Cavalry
4 D'Vana Tendi, Optimistic Ensign
4 Forensic Researcher
3 Giant's Boulder
4 Hawkeye's Bow
4 Impolite Entrance
13 Island
11 Mountain
4 North Pole Patrol
4 Opt
4 Sleight of Hand
3 Spock, Always Your Friend
```
24 lands, 12 untappers, 4 damage outlets, 6 haste enablers, 14 selection/utility slots. Roles overlap. Sources retrieved 2026-12-02 (mutable, not versioned snapshots):
- https://mtg.wtf/card/mkm/58/Forensic-Researcher
- https://mtg.wtf/card/tla/65/North-Pole-Patrol
- https://magicmeta-production.up.railway.app/cards/d-vana-tendi-optimistic-ensign
- https://www.mtg.wtf/card/msh/132/Hawkeyes-Bow
- https://commanderspellbook.com/combo/5475-7014-7786/
- https://mtg.wtf/card/fdn/189/Axgard-Cavalry
- https://www.mtgcompendium.com/cards/impolite-entrance
- https://www.mtg.wtf/card/trk/253/Spock-Always-Your-Friend
- https://mtg.wtf/card/hob/173/Giants-Boulder

## Mechanism
Two distinct battlefield objects with tap-to-untap-another-permanent abilities, both eligible to activate, at least one untapped, Bow equipped to either. Tap A targeting B, resolve, tap B targeting A, resolve. Repeat. After one preparatory activation if both initially untapped, repeating two-action cycle restores one untapped/one tapped state; each cycle yields one damage to each opponent from equipped creature. No incremental mana or card cost; no mandatory draw. Arbitrarily repeatable absent interference, finite lethal in ordinary game. Cannot claim infinite mana solely from two mutually untapping creatures: diverting an untap to land breaks restoration unless another mechanism supplies it. Bow triggers on becoming tapped, not activation itself. Damage prevention, removal, activation restriction, summoning sickness, target illegality break lethal or loop.

## FI-001 comparison
Researcher and Patrol share exact first ability, cost 2U; Tendi costs 1 hybrid GU hybrid GU and can target another player's permanent, is legendary, green-blue identity, has paid surveil. Researcher secondary ability uses collect evidence 3 plus tap, Patrol waterbend 3 plus tap, both tap opposing creature; Tendi secondary ability does not tap source. All 6 unordered type-pair combinations except Tendi/Tendi are supported under ordinary legend rule (two nonlegend copies allowed). 60 of 66 unordered physical two-card pairs among 12 are valid types, not draw probability. Tendi cannot replace mono-blue Commander slot due color identity; in Standard blue pays hybrid. Axgard Cavalry reusable haste, Impolite Entrance single-use haste/trample and draw conditional on legal target. Spock selects noncreature nonland from top four; can find Bow, not untappers. Boulder scry 2, paid mana filtering, expensive removal; not ramp. Opt/Sleight generic selection, no full card audit.

## Categorization
Activation renewal is an operation; reciprocal activation is a relationship; restored loop state is a proof obligation; tap-event monetization is a separate payoff. Distinguish renewable opportunity from resource gain and closed loop from finite cantrip chain (PKT-003 still unverified). Repeated action can produce damage, not necessarily mana. Compare payload replacements separately from engine substitutions. No measured win rates, full current format audit or implementation change. Frozen v1 blob checked before write.