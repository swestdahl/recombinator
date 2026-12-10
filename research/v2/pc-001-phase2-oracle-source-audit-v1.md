# PC-001 Phase II — Oracle source audit v1
2026-12-10. Reuse before acquisition.
Fingerprint main indexed revision d0dc131df318779aab5ed711ff1b4a891ac43297. Retrieved evidence blobs:
- docs/P0 - Identity Store.md b45393cdc5635ebc4606f36b5c3d366bc2ae089e
- build/p0-report.json d4e9fdfe99ec5314a0705b6616f1b5e7f57f4852 (source 2026-11-24T10:01:58.508Z)
- docs/MIGRATION_BASELINE.md 48e04b00e1e2c13229b8c13c10df2c7b430bf78c
- MANIFEST.json 128f9593024416447bc01e1608bc11c9944f8f5a
- fixtures/cards_reference.jsonl 21f896a3d0b57d0335ada6e0273249689cf40dd7 (15 records actually retrieved)
- docs/reports/mtgjson_crosscheck.json 7cce76568e86a0488bb640ec38efef8c5e5802ef
- docs/P1 08 - MTGJSON cross-validation.md 83d349e113d4b714373680bcc19e521240bf717d
Historical identity baseline 35420 playable identities, 110744 printings, 32643 Commander-legal identities; MTGJSON same legal identity set, zero disagreement. Not a text-equivalence or interaction validation. Migration reports 18 datasets verified, 228.6 MB. Full archive mtg-fingerprint-data.tar.gz ignored, not retrieved. cards.jsonl expected 48821842 bytes SHA256 22c2f22b5b79cecc468fd6222ea16e252ce3a1e0593f5e52cf0a56c5e07dede5.
Search of Fingerprint, PreCon and Recombinator located stock fixtures and source architecture; no separate Archivist repository established. Other local workspace archives not inspected. Do not assert absence.
Next: recover existing archive or verified bounded export; verify manifest before reading; resolve stock names/aliases to oracle IDs, retain ambiguity, faces and printing IDs; deduplicate across 178 decks; compare snapshot freshness and acquire only missing/changed records; separate Oracle text evidence, rulings and semantic trace. Scryfall bulk documentation https://scryfall.com/docs/api/bulk-data fallback. Do not publish private bulk data to public Recombinator. No new corpus-wide validation performed; historical counts only. Phase I frozen unchanged.