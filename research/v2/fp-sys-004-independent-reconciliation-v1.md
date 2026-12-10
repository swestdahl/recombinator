# FP-SYS-004 independent evidence reconciliation — 2026-12-10

## Inspected sources and revisions
- Draft PR45 in swestdahl/mtg-fingerprint: base FP-SYS-003 b8bb90d54f22d84ffdcdacc93df959ac04b1614e; published head 6f866f3c4d238a77536710caf56be75f1fec5830; open, unmerged. Implementation tested e70229583f1df32138ae0ee97566f8f65bc32773.
- Read exact final report, acceptance JSON, integrated JSON and engine_contract.py from published head. GitHub Actions run 48648878429 job 149518506049 concluded success (dataset-independent lane). Archive hash fa6da9189698128c6e831f98881e58ec9fc1f0ba4a8effaf595acd64e3bd8c25 verified in local acceptance evidence.
- Recorded local gates: focused70, isolated466 with one deselected, corpus467 plus 1,078 subtests, integrity18, smoke, standalone identity16,276 with zero unresolved/failures. The GitHub Actions run independently verifies the isolated lane, not necessarily local full-corpus replay. Two fp_sys_004 evidence generations have same hash d457d89989ab67f962f1480c0529e71801cefe68a334cb56bce830f6c70d3b27.

## Empirical execution result
Two traces, accepting vs declining earlier modular placement on Skulkin, each contain 112 committed/rejected trace steps and exactly three archived Dross-assisted cycle boundaries. Inspected execution[].renewable_cycles[].before/after in integrated.json, not just the prose report.

For each of all six measured cycles:
- Alice begins and ends with exactly two unrestricted C mana units; unrelated Bob green mana persists.
- Library occurrence count zero before and after; no new library components are consumed.
- Stable background Altar, Skulkin, Dross, two graveyard cards. Skulkin remains tapped at both sides; Dross remains untapped.
- Prototype has exactly one +1/+1 counter and no -1/-1; fresh identity on return. Pathmaker is uncrewed artifact with exactly one -1/-1 counter, new identity on return.
- All tracked pending crew, death, entry and grant obligations are empty before/after.
- The earlier Skulkin modular choice creates either 0 or 4 +1/+1 counters on Skulkin; that unchanged difference is a branch-specific invariant, not one common state.
- Cycle sequence is Dross crew Pathmaker, sacrifice/recur Prototype and transfer modular to Pathmaker while Dross untaps itself, sacrifice/recur Pathmaker and decline optional search with exhausted library.
Thus the bounded continuation witnesses establish functional-state recurrence under supplied event-time, priority, replacement, target and ordering attestations. They demonstrate no net mana or card production by themselves and no win condition. They do not establish a rules-complete unbounded infinity proof, payoff or universal portability to other board states.

## W01/W03 findings
- Archived Renowned Weaponsmith named alternatives Heart-Piercer Bow/Vial of Dragonfire now both indexed, direct-eligible and separately acquired. Repeated search text uses verified source spans; ambiguous named patterns abstain. Indexed multi-family retrieval of Sol Ring does not imply an eligible tutor edge.
- Contextual index inspected seven caller-attested occurrences. Same-definition multiplicity and outside-library/unknown-owner rejection retained; printed vs effective index differences recorded. This is explicit-inventory acceptance, not a globally derived contextual state index.

## W04 ontology transfer
Current engine_contract.py supplies Capability(resource,quantity,purpose,deadline,recipient,phase), ordered Step costs/outputs/occurrence preconditions/consumption/pending obligations, Boundary role/occurrence/mana/pending/turn/window/replacement context, compare_boundaries with injective role mapping and stale reference preservation, Replacement and discover with explicit commander identity screening and deployment pool checks. It is conservative screening. The abstract compose greedy resource allocation is not a production rules engine and its feasibility is not proof of state recurrence.

The Pathmaker experiment provides a high-value gold standard for both bottom-up (start from renewable engine, choose possible commander and support) and top-down (existing WU shell needs specific cards/identity/tutor/deployment). Heartstone and Training Grounds remain contract screens, not executed replacement engines. Pitiless Plunderer introduces B and a Treasure dependency, not automatic improvement; Tivit WUB shell only demonstrates identity compatibility, not engine operation.

## Proposed next checkpoints
1. Productive observable payoff preserving recurrence: opponent life loss, opponent damage, counted triggers, or legal draw outlet; type each output and prove no necessary resource/inventory consumed. Do not call mere tutor requests infinite draw.
2. One real replacement replay: Heartstone's cost reduction/ability scope and actual acquisition/deployment, or black Treasure pathway with actual death triggers, Treasure sacrifices, correct zone control and replacement effects. Contrast fixed WU vs engine-first shells.
3. A stronger bounded recurrence-to-proof bridge: explicit invariant, transition preconditions, outstanding obligations, turn window, trigger ordering, control, finite library exhaustion, resource floors, and any missing semantic support. A 3-cycle witness is a counterexample detector, not inductive proof.
4. Generalization boundary: Dross death listeners beyond Altar special case, contextual derivation beyond caller attestations, alternative search forms, zero-toughness SBA and interaction cases. Maintain no-merge posture until user chooses release.

Sources:
- https://github.com/swestdahl/mtg-fingerprint/pull/45
- https://github.com/swestdahl/mtg-fingerprint/blob/6f866f3c4d238a77536710caf56be75f1fec5830/docs/research/FP-SYS-004-final-report.md
- https://github.com/swestdahl/mtg-fingerprint/blob/6f866f3c4d238a77536710caf56be75f1fec5830/docs/research/evidence/fp-sys-004/integrated.json
- https://github.com/swestdahl/mtg-fingerprint/blob/6f866f3c4d238a77536710caf56be75f1fec5830/docs/research/evidence/fp-sys-004/acceptance.json
