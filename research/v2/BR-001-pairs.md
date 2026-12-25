# BR-001 • How many cards make the combo?

[Eleven results](br-001-pairs.csv) · [Reproduction](br-001-pairs.py) · [Original screen](BR-001.md)

The [December update](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026) places planned two-card combos at B4 or above. It distinguishes incidental and opponent-supplied interactions. The counting convention below is a proposal for PreCon League. Wizards has not adjudicated these eleven examples here.

## Proposed table rule

**Count a planned two-card combo when two cards from your deck can, with ordinary mana and normal game actions, produce a repeatable loop or decisive finish without borrowing a necessary effect or game object from elsewhere. Count your commander.**

Name the result before counting. A repeatable loop means a sequence the pilot can keep renewing in the same turn beyond any fixed initial supply, assuming ordinary survival, legal targets and no interference. A finite win can qualify independently. An ordinary value engine refreshed by a new turn does not count on that basis alone. A pair can loop without winning. Count the damage outlet separately.

1. Start with those cards in legal zones. Allow normal draws, combat, opponents, time and finite mana with the right colors. Do not grant free creatures, counters, damage, prior spells or special land abilities. Ordinary combat can connect. A specific block is outside help.
2. Ask whether the pair can establish each condition by itself. Tokens, copies, energy or spell history produced by the pair are internal. A commander, utility land or even an interchangeable spell supplying a missing function is external. Count each physical card once. Two tokens need not cost two cards.
3. Remove each external input. If the line still works more slowly or less reliably, identify the slower route. Record the minimum route separately from the best one. A favorable library order is possible without a tutor. State when a line depends on that order.
4. Ask what the pilot means to do. Disclose assisted loops even if they pass this narrow count. A recurring plan with routine support may still belong at a stronger table. A decklist alone cannot prove intent, and a pair diagnosis is never a complete deck rating.

## Three pairs I would move to B4 if planned

**009 Creative Energy** • [Satya](https://mtg.wtf/card/m3c/146/Satya-Aetherflux-Genius) and [Lightning Runner](https://mtg.wtf/card/drc/103/Lightning-Runner), PC-D014. Start from zero. Attack once with Satya alone for two energy, choosing zero targets. On a later turn attack with both for four more, decline the payment and let the copy go at end step. Start the next attack with six. Resolve Satya first and pay on the last declared Runner trigger. Each combat adds one hasty Runner for the next declaration. Entering attacking gives no attack trigger. After payments the balances are 2, 0, 0, 2, 6, 12. Five starting energy instead fails at combat two. This is the threshold for this schedule, assuming the attackers survive. These are combats, not extra turns.

**014 Multiverse Reforged** • [Dack](https://mtg.wtf/card/frc/4/Dack-Fayden-Helping-Hand) and [Venser](https://mtg.wtf/card/frc/9/Venser-Fervent-Forger), PC-D024–026. Dack can hit Venser naturally. You control its entry trigger, then Dack hands the creature to an opponent before targets are chosen. Copy that opponent-controlled original twice. The legend rule removes excess legends but leaves both triggers. Aim one back at the donated original and spend the other on an available opposing permanent. Stop by choosing other legal targets for the remaining triggers, e.g. opposing lands. The opponent supplies no special card for renewal. If the original Venser is the only legal choice, the mandatory triggers risk a forced loop. Missing Venser or losing the donated target breaks the route. Brainstorm adds deliberate positioning. It is a third card in that version. No guaranteed table kill.

**015 Goblin Storm** • [Storm-Kiln Artist](https://mtg.wtf/card/sld/2352/Storm-Kiln-Artist) and [Haze of Rage](https://mtg.wtf/card/plst/TSR-169/Haze-of-Rage), batch 006. Start with Artist on the field from a previous turn. Pay four including red for Haze with buyback. With s earlier spells the cast and s copies make 1+s Treasures. Only the cast increases s. Let everything resolve before recasting. From zero prior casts and ten usable mana the balances become 7, 5, 4, 4, 5 and then grow. Nine stalls at three mana after cast three. The former three-spell condition reduces startup cost to four. It is optional. This produces pump, casts and surplus mana. Access to combat and damage conversion are separate.

## Eight assisted lines I would disclose at B3

| Deck and evidence | Remove the support | Restore it and bound the result |
|---|---|---|
| 003 Blight Curse, batch 002 | Hapatra can seed a counter but Blowfly needs its next target before the new Snake exists. | One extra 1-toughness body such as Ignoble Hierarch suffices across two attacks. First hit puts a counter on Hapatra and creates a Snake. Next hit kills the Hierarch with a counter. Target the old Snake with Blowfly and resolve Hapatra above it. Alternate survivors. With Auntie Ool present the mandatory draws limit safe repetitions. |
| 004 Power Hungry, batch 002 | Primal Vigor and Tooth and Claw cannot supply the first two sacrifices. | Prossh can supply both. Two bodies out and two back renew deaths and entries. Goblin Sharpshooter is a separate damage outlet. |
| 010 Living Energy, PC-D015 | With just Basker and Runner an attack earns four and costs eight. Even a large finite reserve runs out. | Six creatures earn eight. At five, each combat consumes one banked energy. Four extra creatures need only exist when Basker's trigger resolves. |
| 013 Jeskai Striker, PC-D022 | Neither Expansion nor Narset's Reversal starts on an empty stack. | Cast Prismari Command, target it with Expansion, then Reversal the Expansion. Leave the new Expansion copy pending and recast the returned Expansion targeting it. Keep copying that pending spell. Exit by targeting the seed. Copies do not renew cast triggers. Storm-Kiln Artist is another card. |
| 060 Blame Game, PC-D118 | Redemption Arc gives indestructible and goad. Neither it nor Reckoner supplies the initiating damage. | A hit for d lets Reckoner repeatedly target itself for d. Switching to a player deals d once. Even a hundred iterations do not bank a hundred hits. |
| 115 Vampiric Bloodlust, PC-D358 | Neither Blood Tribute nor Sanguine Bond is an untapped Vampire. | Tap one such as Vampire Nighthawk to kick Tribute. Target the same player with Bond. Twice the rounded-up half covers odd and even life totals. One opponent dies under ordinary conditions. No recurring loop. |
| 117 Breed Lethality, PC-D369 | Spitting Image copies Enduring Scalelord without starting a counter event. Existing counters do not copy. | Ghave can make a Saproling then sacrifice it to put a counter on a Dragon. Alternate optional triggers for growth. The bodies still need to connect. |
| 141 Call for Backup, PC-D487 | Flameshadow Conjuring creates the second Scalelord but supplies no counter. | Activate Gavony Township while both are present. Its special ability counts as support even though it is a land. Decline triggers to stop. Shalai and Hallar adds direct damage. The token expires at the next end step. |

### Reading the result

These conditional judgements update only the eleven specified lines. With the league Nissa correction, B2/B3/B4/B5/hold becomes **136/32/6/2/2**. Factory counts are **135/32/6/2/3**. This retains pass one's three other deliberate B4 calls and conservative land-denial readings. No other deck has been cleared of potential combos.

Run `python br-001.py && python br-001-pairs.py` from research/v2. The second script matches every pair and named stock example to the frozen stock file and checks the eleven IDs. It runs bounded arithmetic for the energy, storm and life-loss cases. Stack, combat legality and trigger cases are manual traces. No live Phase execution, game simulation, win-rate test or change to league rules is implied.

### Additional card references

[Hapatra](https://mtg.wtf/card/ecc/123/Hapatra-Vizier-of-Poisons) · [Blowfly](https://mtg.wtf/card/ecc/46/Blowfly-Infestation) · [Auntie Ool](https://mtg.wtf/card/ecc/2/Auntie-Ool-Cursewretch) · [Primal Vigor](https://mtg.wtf/card/mar/81/Primal-Vigor) · [Tooth and Claw](https://mtg.wtf/card/ema/151/Tooth-and-Claw) · [Basker](https://mtg.wtf/card/paer/104s/Aetherwind-Basker) · [Expansion](https://mtg.wtf/card/plst/GRN-224a/Expansion) · [Reversal](https://mtg.wtf/card/slc/14/Narsets-Reversal) · [Reckoner](https://mtg.wtf/card/mkc/201/Boros-Reckoner) · [Arc](https://mtg.wtf/card/soc/163/Redemption-Arc) · [Blood Tribute](https://mtg.wtf/card/zen/81/Blood-Tribute) · [Sanguine Bond](https://mtg.wtf/card?q=%21Sanguine+Bond) · [Scalelord](https://mtg.wtf/card/c16/196/Enduring-Scalelord) · [Spitting Image](https://mtg.wtf/card/c21/229/Spitting-Image) · [Flameshadow](https://mtg.wtf/card?q=%21Flameshadow+Conjuring)
