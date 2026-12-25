# BR-001 revision B • stock precons

Draft checkpoint based on [PR #2 at f41d64b](https://github.com/swestdahl/recombinator/tree/f41d64b1c637a27a83aa57001819dbdba5fa69ab/research/v2). The original reports and outputs remain the historical record. [Deck calls](decks.csv) · [20 route assessments](interactions.csv) · [All scenarios](totals.csv) · [Source evidence](../BR-001-pairs.md).

**One proposed table change.** Nature’s Vengeance moves from B2 to B3 for discussion under the same assisted-engine heuristic used for Jeskai Striker. Both need a seed spell. [Fury Storm](https://mtg.wtf/card/c18/22/Fury-Storm) also needs a commander cast from the command zone. One named card can require multiple outside functions. Compare PC-D339 in [batch 032](../pc-001-batch-032.md) with PC-D022 in [batch 005](../pc-001-batch-005.md).

| Scenario | B2 | B3 | B4 | B5 | Hold |
|---|---:|---:|---:|---:|---:|
| Historical factory after pair review |135|32|6|2|3|
| Historical league after pair review |136|32|6|2|2|
| B factory |134|33|6|2|3|
| B league |135|33|6|2|2|

## Boundary

[Wizards, December 14](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026) excludes intended two-card combos and multiple-turn plans at B1–3, and mass land denial through B4. Accidental interactions and opponent-supplied opportunities warrant different treatment. B3 allows three Game Changers excluding permanent fast mana. B4 allows six including up to three permanent fast mana. [Earlier land guidance](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta) and the [named bans](https://magic.wizards.com/en/banned-restricted-list) inform the screen.

**Local proposal.** B2 is the comparison baseline. Theme, pace and actual pilot intent remain unmeasured. Each route has unknown intent because inventory membership alone cannot establish design or pilot intention. The revised columns model planned use of the recorded lines. The list screen remains available separately. Hold and B5 take precedence. Existing independent PC engine judgements remain B3 or higher. A renewable pair or finite table win without external functional support gets a planned B4 recommendation. Assisted lines get a B3 discussion flag, regardless of how replaceable their inputs are. A finite threat alone leaves the floor unchanged. Take the highest applicable recommendation once per deck.

## Reading a route

Each row in routes.psv describes one witnessed or proposed path. Semicolon-delimited names are the exact core identities, including a commander when specific. Named count is computed. Starting objects include zones and necessary board state. Functions describe how the cards work. Outside requirements identify the missing function or substrate even when many substitutes work. Expendable material includes temporary uses such as tapping. Internally created copies, tokens, energy and spell history do not add named cards. Opponent dependency records attack access, targets or control separately. Costs start at the listed state and include only the stated sequence. Burst examples are sufficient costs, not universal minima. Renewable means scalable within one turn assuming continued legal choices and survival. Conversion records what actually wins. Evidence of deliberate inclusion requires a separate sourced revision.

### Eleven disputed lines

* **009, 014, 015** join the original 002, 005 and 067 in planned B4. Satya can bank six across ordinary combats. Entering attacking does not trigger Runner. A Dack hit gives you Venser’s entry trigger before donation. Both copies trigger despite the legend rule. Reuse the donated original, resolving the spare trigger first. Without alternative targets renewal can become mandatory.
* **Goblin Storm correction.** With Artist in play and s prior spells, four mana buys back Haze and returns s+1 Treasures. Only the cast adds to storm history. At zero prior spells ten becomes 7, 5, 4, 4, 5. Nine stalls at three. Three prior spells merely lower startup to four. The revised assessment supersedes the original CSV wording.
* **003, 004, 010** need a live target, two expendable bodies or four additional persistent creatures respectively. Hapatra must target an existing Snake before the replacement arrives. Resolve the token trigger first. Two tokens can come from a single producer.
* **013, 060, 115** need a pending spell, incoming damage or an untapped Vampire. With Expansion, after Reversal resolves recast the returned original at the lower copy. Repeatedly copy the lower spell without targeting the resolving spell itself. Reckoner exits with one hit. Tribute removes one opponent.
* **117, 141** need a new counter event after the second Scalelord exists. Ordinary copies omit counters. Flameshadow also limits the window to before exile. Growth alone does not deal damage.

### Discovery cases and land review

* **051** [Stage](https://mtg.wtf/card/eos/179/Thespians-Stage) and [Mirror](https://mtg.wtf/card/sld/2030/Mirage-Mirror) independently copy [Dark Depths](https://mtg.wtf/card/dmr/454/Dark-Depths) in place. Neither reenters. Keep the copy and sacrifice it on resolution. Copy Land enters with counters. Two distinct routes yield one threat each.
* **067** Walker at X=20 triggers [Ascendancy](https://mtg.wtf/card/rna/207/Simic-Ascendancy) for twenty counters. At X=19 [Aria](https://mtg.wtf/card/arb/121/Mayaels-Aria) adds the twentieth power before checking. Intervention at X=5 from 40 life meets Test of Endurance. These high-cost or life-dependent lines stress the finite-win interpretation. Biovisionary with kicked Rite already establishes the projected table.
* **137 and 163** retain B5 for Ruination and the conservative Vorinclex untap reading. **112/158** review Magus land disparity. **129/135** compare Wave of Vitriol and From the Ashes when basics run out. **166** investigate intentional Warp World asymmetry. Limited effects stay visible without automatic escalation. Review Navigator, Throng and Ral for multiple-turn intent separately.
* **168** retains PC-D621, two Mossfire Valleys, factory hold. Only the league replaces one with Nissa, Voice of Zendikar. Historical printing intent remains conjectural. The other holds are Dockside Extortionist and Trade Secrets.

## Reproduce

From research/v2/br-001b with Python 3.11+ and no network

    python3 build.py --check
    python3 -m unittest -v

Run python3 build.py to regenerate only the three local CSVs. SHA-256 pins cover the decompressed PC-001 stock v3 manifest, original CSVs and rules. Stock IDs and route membership are checked without parsing assessment prose. The 178 decks include nine publisher evidence gaps. No leak data or live catalog expansion enters this run. Tests include bounded arithmetic, abstract stack and trigger controls, mutation checks and output replay. These are manual card readings with focused executable examples. Full Oracle enumeration, gameplay simulation and exhaustive legality remain open.
