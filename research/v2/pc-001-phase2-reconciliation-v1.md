# PC-001 Phase II evidence reconciliation v1

December 10, 2026. This is an inventory checkpoint. The frozen Phase I record remains the authority for the 178 historical IDs and 675 findings.

| Publisher comparison result | Historical decks |
| --- | ---: |
| Card names and quantities match | 107 |
| Exact name or quantity differences need review | 46 |
| Complete comparable publisher list still pending | 24 |
| Publisher stock recovered through a recorded delta | 1 |
| Total | 178 |

All 178 PreCon catalog records join to Phase I and to a pinned Fingerprint fixture. The original fixtures contain 177 lists of 100 cards and one list of 99. All 178 fixture blob IDs were recomputed from the bytes. The inventory stores source claims, separate catalog and fixture labels, and the exact printer-facing decklist comparisons where available. A name and quantity match establishes inventory agreement at that level. Product editions, collector numbers, finishes, and Oracle IDs require separate evidence. The comparison preserves face and variant labels where publisher and fixture strings differ.

## Resolved and open cases

- **World Shaper (PC-001.016).** The publisher list contains one Wastes absent from the 99-card fixture. Apply the explicit +1 Wastes overlay to reconstruct the published 100-card stock inventory. [Wizards](https://magic.wizards.com/en/news/announcements/edge-of-eternities-commander-decklists)
- **Upgrades Unleashed (PC-001.168).** Wizards confirms the factory deck had two Mossfire Valleys. The inventory preserves both and records a separate optional playable example replacing the extra copy with a Forest. Wizards allows the player's choice of replacement land. [Wizards](https://magic.wizards.com/en/news/feature/kamigawa-neon-dynasty-commander-decklists-2022-02-07)
- **Multiverse Reforged (PC-001.014).** The pinned fixture and publisher list differ by six one-for-one substitutions. The queue retains the conflict pending release-revision or SKU evidence. [Wizards](https://magic.wizards.com/en/news/announcements/reality-fracture-multiverse-reforged-commander-decklist)
- **Angels, Urza, and Everyone’s Invited!** All three map to apostrophe-to-hyphen fixture paths and match the publisher card-name quantities. Angels’ fixture names Gisela and PreCon names Bruna. Both are in the deck and both appear as display cards in Wizards’ announcement. The designated face commander remains open. [Wizards](https://magic.wizards.com/en/news/announcements/secret-lairs-next-commander-deck-takes-flight)
- **Foundations Commander (PC-001.151–155).** The five lists match the publisher’s quantities. Their product family is Foundations Commander, released alongside Reality Fracture. The original catalog designation is preserved in each row. [Wizards](https://magic.wizards.com/en/news/announcements/foundations-commander-decklists)
- **Mardu Surge (PC-001.176).** Bare fixture rows count once and prefixed rows retain their counts. The normalized total and card-name quantities match the publisher’s 100-card list. [Wizards](https://magic.wizards.com/en/news/announcements/tarkir-dragonstorm-commander-decklists)

## Recovery and FP-EVID-001

The migration baseline records an earlier successful check of all 18 generated datasets. A prior acceptance log locates the tarball in a Copilot session directory inside a different Codespace. This workspace did not expose the tarball, the three requested JSONL files, or a rulings snapshot, so current byte verification remains pending. The manifest preserves all 18 expected sizes and hashes. Fingerprint fixtures retain mixed provenance, including entries attributed to the user-provided Precon Decklists 122 export. The standalone Archivist holdings and source export remain unlocated.

The source manifest pins the downloaded November 6, 2026 Comprehensive Rules text by URL, effective date, byte count, and SHA-256. It also pins the publisher HTML retrieved for comparison. A changed publisher page requires a fresh source entry.

The inventory is keyed by PC-001 deck ID and supplies the FP-EVID-001 implementation contract with fixture paths, blob and SHA-256 pins, source claims, publisher status, and typed-by-field overlays. Use the fixture plus its publisher stock overlay where available. The optional playable example is a separate input. Records with conflicts stay queued. After archive recovery, run Fingerprint’s strict verifier before resolving names against the identity, printing, and alias stores. Keep stock membership, identity resolution, Oracle freshness, rules trace, executable reference, and production support as independent results. The exporter remains proposed in the existing contract. [FP-EVID-001 contract](https://github.com/swestdahl/recombinator/blob/49d11d5eb3220d35e4e804282cc807e19bec02e8/research/v2/pc-001-phase2-evidence-infrastructure-v1.md)
