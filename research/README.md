# Research guide

Resolve main and retain its SHA. Use [manifest.json](manifest.json) for paths relative to this directory and [acceptance.json](acceptance.json) for original heads. Read the dated record for a claim before using it. The shared command checks preserved evidence and executable controls. Manual judgments require reading their sources.

## Which evidence to use

* [REC-001 closeout](v2/rec-001-closeout-2026-12-18.md) defines the frozen comparison. Pairing scores measure tag overlap. The older HTML and early pairing audits remain historical.
* [PC-001 closure](v2/pc-001-closure/FINAL-REPORT.md) and [reconciliation v3](v2/pc-001-phase2-reconciliation-v3.md) distinguish catalog, editions and unresolved provenance. Use [stock v3](v2/pc-001-fp-evid-stock-v3.json.gz) with [integrity metadata](v2/pc-001-fp-evid-stock-v3-integrity.json). Preserve all quantities. Inventory and resolution parts are addressed by their manifests. Supplement v4 builds on earlier hashed observations. Candidate observations do not establish validated combinations.
* [PC-001-P](v2/pc-001-nauctis-provisional-cohort-02-sanity-audit.md) and [BR-001C](v2/br-001c/README.md) keep the four leaked lists separate. Preserve the 101-card observation and alias sensitivity. Use the [original intake](https://github.com/swestdahl/recombinator/blob/07c7d43df17d2aa16bcc35aa39bac839a90c4bec/research/v2/provisional/nauctis/intake-v1.json) only for provenance.
* [BR-001](v2/BR-001.md) records the December screen. [Revision B](v2/br-001b/README.md) reclassifies assisted routes. Use C for count, support and intent. Keep the factory duplicate, inferred league substitution and hypothetical repair distinct. [BR-002](v2/br-002/README.md) separates restoration and conversion.
* [XRA-001](v2/xra-001-engine-consolidation-v3.md) and [XRA-002](v2/xra-002-cross-thread-sweep-v1.md) track earlier evidence. Consult [XRA-003](XRA-003.md) for later availability, FP-EVID selectors, FP-SYS and PH boundaries.
* [GP-001](gp-001/crypt_windows.py) follows the [December 25 checkpoint](gp-001/checkpoint-2026-12-25.json). Retain earlier startup, payoff and production traces. [PRICE-001](gp-001/price-001/README.md) uses archived offers. Do not refresh prices during replay.

## Guidelight interruption control

Pending PR #11: [Macabre controls](gp-001/checkpoint-2026-12-31.json), run `node research/gp-001/macabre-control.js`. Five outcome cases and two rejected selections; pinned card identity and reachable prefix. No recurrence claim.

[GP-001 follow-up](gp-001/crypt_target.py) runs with `python3 -B research/gp-001/crypt_target.py PATH_TO_QS_DATA_002_SNAPSHOT`. PR #9 correction retained. Recheck one-mana loss and voluntary preservation. Pass priority on Diver, then compare five continuations. Sacrificing Ornithopter before Crypt resolves, after resolution before Diver dies, or after the targetless trigger leaves four mana but puts it in exile, hand or graveyard respectively. Opponent owns Crypt. No retargeting. Next compare selective exile.

Run `python3 -B research/gp-001/crypt_windows.py`. Use the four Oracle IDs in the script with the pinned Fingerprint QS-DATA-002.1 cards and [November 6 rules](https://media.wizards.com/2026/downloads/MagicCompRules%2020261106.txt) 117, 302.1, 400.7, 601.2, 603.3d, 605.3b and 608.2b. B, G, H, S and E denote battlefield, graveyard, hand, stack and exile. The number increments on each zone change.

Start in your main phase with priority, empty stack, one spendable mana, Myr Retriever and Ashnod's Altar in play, Junk Diver alone in your graveyard and an opponent's ready Tormod's Crypt. No other relevant effects. Altar immediately adds two. Crypt can respond to the targeted trigger, exiling both cards. After return you may cast immediately. The return interruption requires passing and the opponent acting. If everyone passes on an empty stack the phase ends. After casting, opponents can respond before resolution. Both later interruptions exile only Retriever from your graveyard. Keeping Diver leaves zero mana. Voluntarily sacrificing it yields two and no legal target. Uninterrupted exchange restores orientation at a net cost of one. No renewable loop or payoff follows. Next compare an additional legal artifact target with preserving Diver.

## Retired work lists

The [v1 queue](https://github.com/swestdahl/recombinator/blob/c7bd8576f703307166ab06e90c401c812c55a8bc/research/v2/pc-001-phase2-unresolved-v1.json) held 76 tasks. The [v2 queue](https://github.com/swestdahl/recombinator/blob/c7bd8576f703307166ab06e90c401c812c55a8bc/research/v2/pc-001-phase2-unresolved-v2.json) retained 21 publisher checks, Angels designation and five shared tasks. Twelve publisher comparisons subsequently matched. Use [exceptions](v2/pc-001-phase2-exceptions-v3.json), the [closing ledger](v2/pc-001-closure/closing-ledger-v1.json) and XRA-003 for current status. Nine publisher gaps remain. Preserve the original designation uncertainty for Bruna and Gisela.

## Quantum Deckbuilding

[QS-001 follow-up](qs-001/edition_pairs.py) runs with `python3 -B research/qs-001/edition_pairs.py PATH_TO_QS_DATA_002_SNAPSHOT`. PR #8 correction retained. Count all links before partitioning. A mixed-link negative control checks ambiguity. All 12 excluded PC IDs uniquely match paired 100-card inventories by names and counts. Within each pair Oracle quantities, commander colors and candidate rows agree. Limit Break and Revival Trance add two candidate hits in a separate sensitivity analysis. Preserve the 59/29 strict counts. Face audit records one Adventure and five reversible labels. Next verify printing selectors and ability eligibility.

Use Fingerprint research/qs-data-001 for historical comparisons and research/qs-data-002 for the newer research snapshot. Resolve names by initial, cards and rulings by two Oracle ID digits, printings and fingerprints by three. Match the full ID and retain the snapshot pin. Keep comparative screens, mechanical evidence and QS hypotheses distinct.

Run `python3 -B research/qs-001/coverage.py PATH_TO_QS_DATA_002_SNAPSHOT` with [Fingerprint snapshot](https://github.com/swestdahl/mtg-fingerprint/tree/e3c6891a251d6ede95608f2a00171efa3f2ea196/research/qs-data-002/snapshot). The [coverage audit](qs-001/coverage.py) checks all 208 observations including two MTGO records. Of 178 stock IDs, 166 link uniquely to paper observations, eight tie and four lack a single link. Across all observations 83 candidate rows cover 46 Oracle IDs. Black-inclusive commander identity gives 40 rows and 24 IDs. Unique historical hits are 59 and 29 respectively. Among the 59, raw stock name and quantity comparisons match 57 exactly. Check face labels on PC-001.165 and .166 before joining. Verify printing membership and ability text separately. Absence from this screen cannot rule out relevant abilities.

### QS-001 replay and face membership

At Recombinator a40c0472b6c995ffb9329147210b6ebb76970694 plus PR #10 dc8e0a23f0a69c0a7ad3bdb0fc179702bea8869d, use Fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196 research/qs-data-002/snapshot as S.
Run from repository root with Python assertions enabled.

```sh
for script in edition_pairs candidate_membership face_membership; do
    python3 -B research/qs-001/$script.py "$S" || exit 1
done
python3 -B research/verify.py
```

Replay passed for 12 pairs, two additional candidate decks in sensitivity only, six candidate rows across four decks and six physical slots across PC-001.165/.166. Strict 59/29 unchanged. [Face fixture](qs-001/faces.json) records Oracle ID, printing, SLD number, front and paired UUIDs, layout, source status and labels. Virtue has reciprocal Adventure references with conflicting release metadata. Five reversible pairs share printing and identity with distinct sides and UUIDs. No new slots or resolution of release dates. Optional original AAA PDF unavailable.

[Omega lists, modal controls, paired mana experiments and cut ledger](qs-001/README.md)

## Acceptance for independent sessions

Resolve swestdahl/recombinator main once. Read [acceptance-ledger.json](acceptance-ledger.json) via GitHub Contents with repository path `research/acceptance-ledger.json` and ref set to that full SHA. Independently check with `git show "$SHA:research/acceptance-ledger.json"` after fetching. If Git succeeds and the connector returns 404, investigate connector access. Keep [acceptance.json](acceptance.json) for original cumulative provenance. A closed PR can contribute through #6 without a direct merge.

Schema 1 stores chronological records per PR. Append events, never replace earlier decisions. The last event governs. Pending may become accepted, partially accepted, rejected or superseded. Partial acceptance may advance to accepted or superseded. Accepted may become superseded. Use a new PR after a terminal decision. Null historical fields indicate unavailable evidence. Tests identify the replay scope. Paths are relative to research/. Run `python3 -B research/verify.py` offline with Node. For separate snapshot commands set S to research/qs-data-002/snapshot in Fingerprint at the record's fingerprint SHA.

Use manifest projects' accepted_pr and the corresponding next_investigation. Dated pending notes describe submission time. GP #11 distinguishes current mana from future recovery. QS #12 preserves the reconstructed control and leaves adoption open.
