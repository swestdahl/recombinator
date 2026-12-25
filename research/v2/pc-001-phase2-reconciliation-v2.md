# PC-001 Phase II queue follow-up v2

December 10, 2026. This update applies to the v1 inventory at commit `160bc12bda6cba297f49e36cda19a13aa620cde6`. It preserves the Phase I record, the v1 inventory, and the original Fingerprint fixtures.

## Archive verification

The prior acceptance log identifies the migration tarball in the old Codespace's Copilot session storage. GitHub Codespaces redirected to sign-in, the local GitHub CLI has no authenticated session, and neither the connected repository tools nor the current filesystem exposed the archive. The pinned Fingerprint MANIFEST.json matches the recorded blob `128f9593024416447bc01e1608bc11c9944f8f5a` and declares 18 files. Current archive verification remains pending. The historical 18-file migration attestation applies to its own run. When the preserved tarball becomes accessible, use Fingerprint's strict verifier in an isolated checkout and record the archive SHA-256 and every file result.

## Stock reconciliation

| Result for 71 queued deck records | Count |
| --- | ---: |
| Publisher label difference with stock membership corroborated by MTGJSON | 45 |
| Newly matched directly to Wizards | 3 |
| Matched to MTGJSON with a direct primary comparison still pending | 21 |
| Published stock recovered from documented league build | 1 |
| Publisher stock match, designated face commander still open | 1 |

**Multiverse Reforged (PC-001.014).** The pinned fixture's notes explicitly identify its six swaps as an October 22, 2026 pool-supported rebuild. Reversing the swaps matches Wizards' published stock list and MTGJSON's 100-card list. The v2 inventory overlay removes Airbender Ascension, Gathering of Darkness, Giant's Boulder, Identity Echo, Rage into the Valley, and Stock Up, and adds Brainsurge, Currency Converter, Dack Fayden, Helping Hand, Niv-Mizzet, Ghost Counsel, Occult Epiphany, and Stroke of Midnight. Use the overlay for PC-001 stock membership and keep the October build for league research. [Publisher list](https://magic.wizards.com/en/news/announcements/reality-fracture-multiverse-reforged-commander-decklist)

The other 45 stock differences are publisher labels or presentation differences at the card-name and quantity level. Examples include front-face names and full Adventure names, variant labels on staple printings, numbered Goblin Storm Mountains, and Ransom Note printing labels. MTGJSON's Raining Cats and Dogs record also represents five double-faced art variants with the name repeated on both faces. Keep those printing distinctions in FP-EVID-001.

MTGJSON provides coverage for all 71 queued records and may source its lists from Wizards. The 21 records with only secondary name-and-quantity agreement remain queued for a direct primary comparison. Angels' card membership agrees with Wizards. MTGJSON and Fingerprint label Gisela as commander and PreCon labels Bruna. Wizards shows both display cards, so the designated face label stays open.

The v2 queue contains 27 entries, including 21 primary comparisons, the Angels designation, and five shared tasks. The name-and-quantity reconciliation supplies stock membership evidence to the FP-EVID-001 contract. Exact printings, application of Oracle identity, and semantic validation remain separate work.
