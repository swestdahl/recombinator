# QS-001 • Omnath, Locus of All

Use [v0.5](Omega-v0.5.txt) as the control. [v0.6b](Omega-v0.6b.txt) is a challenger. Both pass the bounded snapshot checks. Keep the human baseline, sideboard and historical observations separate. No substitutions adopted.

## Recovery

Reconstructed from December 22, 2026 conversation evidence (UTC). The 03:49:11 v0.4 list supplies all 100 names including 36 lands. Apply the 03:52:46 Orrery and Elsha substitutions, then the 18:55:53 five substitutions. The latter inherits unchanged slots. These are reconstructed versions, without independent authentication of original exports. The new ledger does not claim to reproduce any missing prior ledger.

[omega.json](omega.json) SHA-256 d72b7c0511eb3a041295a5f08c0a0d30c2db1270c5cfe675eb3f14eec23a7c65 freezes the source order and deltas. Recombinator main a40c0472b6c995ffb9329147210b6ebb76970694, PR 10 dc8e0a23f0a69c0a7ad3bdb0fc179702bea8869d. Fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196 research/qs-data-002/snapshot is S. Each cards.json row contains Oracle ID, Commander status, identity, type, mana cost and SHA-256 of Oracle text. Optional snapshot replay compares every field. This tests snapshot legality only. Both lists have 100 distinct Oracle IDs, 20 preserved instant Charms, 36 lands and a five-color commander. Printed mana symbols include commander and optional Phyrexian payment. X is variable. Omnath reveal eligibility falls from 21 to 20 in the 99. No guarantee of on-curve access.

## Modal cases

[modes.json](modes.json) pins November 6, 2026 rules and ordered cases. Fields are source, turn, proposed modes, commander present, inherited copy and expected new Dilemmas. Assume a single instance per permanent, other costs and targets legal, and one stack occurrence per call. CR 700.2 and 700.17 count one actual choice even for two modes. Inherited copies make no fresh choice. Gala history resets by turn. Phoenix Down consumes the artifact. Seven listens and Lwaxana targets. Umaro's random selection remains null pending attribution. Fifteen cases yield six events, eight negatives and one unresolved. Hand classifications cover named fixtures only.

## Paired experiment

Python 3.12, seed 12292026. For each changed slot, give both players the same three distinct uniformly sampled Charms, one request per opposing turn. Reuse 128 ordered triples across all cells. Condition on Omnath, five untapped basics (one each) and Command Tower. Five basics alone failed both double-green setups. Hold the old card without casting it or deploy its replacement precombat. No other changed cards enter play. Assume legal response windows, no draw or combat payoff except the named scenario. Requests measure payment feasibility only. A missed request expires.

Minimize taps in WUBRG, Tower, rock order, spending banked mana first where legal. Float renewing sources before opposing untaps and before the specified Nature's Will untap. Unspent mana becomes black under Omnath or expires without him. Chimes gives its controller colorless. Orrery is already tapped and provides spending permission. Removal occurs immediately after setup before mana use. Hit assumes one successful combat trigger. No second own turn, so Connections has no upkeep or main-phase payoff here. The active window excludes the old spells' utility and cannot rank whole decks.

[Results](results.json) totals in order are requests paid, setup mana, response mana, floated units, bank spent, expired units and bank remaining. Better, tied and worse compare requests paid in each pair. Normal hold paid 227/384. Muse paid 384, Waterskin 223, Chimes 138, Connections 108 and Will zero. Immediate removal reduced Muse to zero. Will reached 250 with a hit. Orrery moved both rocks to 268 against 258 held. [Ledger](ledger.json) describes lost card roles, not proven deck-wide gaps. Each cut occurs in one of two lists. Every single reversal passed structural validation. Require tests of lost roles before adoption.

## Reproduce from repository root

```sh
set -e
q=research/qs-001
for x in edition_pairs candidate_membership face_membership deck_validate; do
    python3 -B "$q/$x.py" "$S"
done
for x in modal_eligibility deck_validate mana_accounting omega_compare cut_ledger test_omega; do
    python3 -B "$q/$x.py"
done
python3 -B research/verify.py
```

The second loop runs offline. Six test groups include deck mutations, export parity, double-green failure, spending restrictions, history, removal and exact replay. The repository verifier skips its optional original AAA PDF check without that input.
