# XRA-001 v2 — acceptance boundary and reference checks
2026-12-10. Supplements v1 at 7f273e24b1a0a06dddd986d3bf137b667ecedc26.
## Source inspection
Fingerprint c9c0850d0f70f922530a55ed3c4834e84b375fbc: cardstore.py name_candidates returns all exact case-insensitive evidence; oracle_id_by_name prefers unique parent then rejects multiple IDs. scripts/export_card_evidence.py resolve intersects name IDs, exact printing intersection and explicit Oracle ID; missing printing returns missing, disagreement unresolved. Same Oracle ID is insufficient for conflicting printing keys. Preserve each contract.
Existing tests/test_identity_resolution.py covers standalone/component, literal slash, component indices, alias collisions, ordering, printing evidence and legacy parent policy. tests/test_identity_corrections.py covers null metadata, exact IDs and printing mismatch. tests/test_card_evidence.py covers evidence, factory quantities, banned cards and failure atomicity. Extend rather than duplicate.
## Proposed integration acceptance
A: generic discovery unchanged for all 15 collision names. B: derived inventory selectors resolve all 111 rows against verified historical archive; missing selector record must remain missing, no fallback. C: conflicting printing keys even same Oracle ID unresolved. D: source language unknown remains unknown; no inferred English. E: exact selected Prepare record normalizes template but context reader abstains. F: display/challenge eligibility based on product evidence, not layout or blanket legality. G: v2/v3 inventory comparison per row, provenance and overlays, not just totals. H: archive before/after 18-file integrity, export hashes and reproducibility. No production policy changes authorized by this report.
## Executed bounded reference checks
A JavaScript arithmetic reference was executed in the tool runtime, not Fingerprint. Four delta-vector cases and one sequential Chauffeur case passed. The reference only checks nonnegative deltas for explicitly designated required resources; it is not a proof of legal startup, repeatability or game outcomes. Life payment must leave positive life before recovery; targets and readiness require separate predicates. Resource closure requires preservation of all necessary state, not merely nonnegative numeric totals.
```json
{
  "results": [
    {
      "id": "R01",
      "start": {
        "mana": 0,
        "life": 3,
        "library": 10
      },
      "delta": {
        "mana": 0,
        "life": 0,
        "library": 0
      },
      "expected": true,
      "observed": true
    },
    {
      "id": "R02",
      "start": {
        "mana": 0,
        "life": 3,
        "library": 10
      },
      "delta": {
        "mana": 0,
        "life": 0,
        "library": -1
      },
      "expected": false,
      "observed": false
    },
    {
      "id": "R03",
      "start": {
        "unrestricted": 1,
        "restricted": 0
      },
      "delta": {
        "unrestricted": -1,
        "restricted": 1
      },
      "expected": false,
      "observed": false
    },
    {
      "id": "R04",
      "start": {
        "mana": 0,
        "life": 3
      },
      "delta": {
        "mana": 0,
        "life": -1
      },
      "expected": false,
      "observed": false
    }
  ],
  "chauffeur": {
    "sequence": [
      4,
      8,
      16
    ],
    "citizens": 28,
    "original": 32
  },
  "passed": 5,
  "total": 5
}
```
Reproduction: for each delta vector evaluate Object.values(delta).every(x=>x>=0). Chauffeur starts after all three copies and alliance triggers at original=4, copies=[4,4,4]; shift first copy, add its count to Citizens and surviving Chauffeurs, repeat. Outputs 4,8,16; 28 Citizens; original 32. These are reference arithmetic only, not independently authenticated Oracle traces.
## Next evidence gates
Acquire exact archived Oracle and pinned rules for each XRA engine case, then map to FI A/B fixtures and semantic IR before adding primitives. Full archive inaccessible in this runtime; no production tests executed. XP/QS artifact review deferred. No production changes.