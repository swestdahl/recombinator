# PC-001 Batch 47 — Tarkir: Dragonstorm
2026-12-10. Initial manual engine decomposition. Independent Oracle and executable validation pending. Three explicit quantity fixtures total 100; Mardu mixed format normalization pending.

## PC-001.175 Abzan Armor
Evidence: c54e780f16a5e11edbc68129ed51ae9272752799
- PC-D656 Felothar toughness combat and defender attack permission, paid sacrifice draw/discard conversion; Betor full-color alternate life-gain/loss engine, exact new-card Oracle pending. Assault Formation and Wakestone Gargoyle redundant attack infrastructure.
- PC-D657 Axebane Guardian mana per defender, Overgrown Battlement green per defender; Seedborn Muse refreshes each opponent untap. Crashing Drawbridge grants haste, enables new mana creatures. No unrestricted immediate refresh.
- PC-D658 Wingmantle Chaplain produces Birds per defender on entry and subsequent defender entries; Birds do not replenish defender count. Towering Titan converts total other toughness into counters and sacrifices defender for trample.
- PC-D659 Tower Defense and Assault Formation toughness buffs convert to damage only with enabling effect. Indomitable Ancients deals ten instead of two; Behind the Scenes skulk checks actual power, not toughness.
- PC-D660 Slaughter the Strong retains total power<=4, favorable to Walls. Colfenor's Urn delayed recovery of high-toughness deaths competes with graveyard access. Wall of Reverence life based on power not toughness; Rhox Faithmender doubles life gain.
No verified unrestricted loop.

## PC-001.176 Mardu Surge
Evidence: dd7e790acc2bd948ba1b554016473993719b885f
- PC-D661 Zurgo observes own creature tokens leaving, distinguishes attacking tokens; Neriv alternate token engine, exact new-card Oracle pending. Adeline and Hero of Bladehold create attacking tokens, not declared attackers.
- PC-D662 Blade of Selves and Legion Loyalty grant myriad; legendary copies subject legend rule, exile end combat. Divine Visitation replaces creature token production with Angels, can suppress copied entry abilities. Goldnight Commander observes individual entries.
- PC-D663 Ophiomancer upkeep creates Snake if none controlled; Viscera Seer or Yahenni free sacrifice enables next upkeep production, Bastion drains. Four upkeeps per four-player round can yield four Snakes if consumed between, not immediate infinite.
- PC-D664 Twilight Drover counter per creature token leaving including exile; 2W removes counter for two Spirits, sacrificing both restores two counters, net one counter but mana deficit three. Kaya doubles tokens for turn, no renewable mana bridge established.
- PC-D665 Thalisse end step creates Spirits equal tokens created this turn. Hour of Reckoning preserves tokens but removes support; Grand Crescendo protection and production, Sun Titan restores MV<=3.
No verified unrestricted loop.

## PC-001.177 Sultai Arisen
Evidence: 6af720a5cb4a73e0cd7bd92604a84447df0faf66
- PC-D666 Teval attack mills and restores land; graveyard departure produces Zombie Druid, exact Oracle pending. Kotis alternate pending. Life from the Loam returns lands, dredge replaces draw and mills three.
- PC-D667 Gravecrawler graveyard cast B requires Zombie; Woe Strider free sacrifice not Zombie. Teval token supplies eligibility, departure generates token; River Kelpie draws on graveyard cast and entry from graveyard (check zone of entry: cast Gravecrawler enters from stack, so only cast trigger). No renewable B bridge.
- PC-D668 Lord of Extinction scales all graveyards; Jarad paid sacrifice another creature drains each opponent equal power. Delve and Dauthi Voidwalker reduce inventory. Crypt of Agadeem finite mana per black creature card.
- PC-D669 Living Death exiles graveyard creatures then sacrifices battlefield creatures then returns exiled cards; sacrifice victims not included. Dauthi replacement can exile opposing sacrifice victims. Colossal Grave-Reaver exact Oracle pending.
- PC-D670 Meren scheduled recovery, Phyrexian Reclamation paid life/mana to hand, Conduit of Worlds restricted casting and land access. Wonder graveyard flying benefit lost on exile.
No verified unrestricted loop.

## PC-001.178 Temur Roar
Evidence: 0b414a245356b3876e6d7477a9781d9659163789
- PC-D671 Eshki and Ureni full-color alternatives, exact new-card Oracle pending. Dragonlord's Servant and Sarkhan reduce generic costs. Temur Ascendancy haste and draw on power>=4 entry; Elemental Bond threshold three; Dragon's Hoard readiness competes between mana and draw.
- PC-D672 Reflections of Littjara copies Dragon spells, copy not cast and permanent copy token. Lathliss observes other nontoken Dragon entry, not copy; Dragon Tempest observes both and Lathliss token.
- PC-D673 Scourge of the Throne first qualifying attack against highest-life player adds combat and untaps attackers; Atarka grants attacking Dragons double strike. Two unblocked Atarka attacks 24 commander damage if commander, narrower identity requires edits.
- PC-D674 Hellkite Courser deploys commander from command zone with haste and delayed return, not cast, no tax increment. Copied Courser cannot deploy same commander twice simultaneously. Keiga and Atsushi death payoffs bypassed by exile.
- PC-D675 Nesting Dragon Eggs die to create Dragons; Blasphemous Act can kill Eggs and existing Dragons, new Dragons enter after damage. Spit Flame paid return on Dragon entry; Haven sacrifices to restore Dragon or Ugin card.
No verified unrestricted loop.

Initial targeted records only; exhaustive semantic coverage not established.
