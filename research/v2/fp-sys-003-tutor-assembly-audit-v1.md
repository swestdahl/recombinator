# FP-SYS-003 independent tutor assembly audit v1

Source: swestdahl/mtg-fingerprint revision 99a877969ac1909d264278c87d78003aadc8f774, mech/p2a/tutor.py and tutor_assembly.py. Source inspection only; no runtime or corpus claim. No writes to Codex's implementation branch.

| ID | Evidence | Boundary |
|---|---|---|
| TA-001 | _COUNT recognizes one/two/up to etc; _text_fields does not retain count | eligibility predicate is not executable search instruction |
| TA-002 | normalize uses clause.casefold().find(text.casefold()) despite retaining span | repeated text may associate wrong continuation; synthetic reproduction required |
| TA-003 | candidates accepts owner only | distinguish searching player, searched library, owner, destination controller |
| TA-004 | destination and threshold independent of predicate | bind to same instruction evidence before committing |
| TA-005 | posting_match compares posting_key with query_keys | local key compatibility not actual retrieval completeness |
| TA-006 | library_view accepts caller override verbatim | attestation not independent derivation |

## Proposed adversarial fixtures (not executed)
1. Same predicate, search one vs up to two: eligibility identical, selection cardinality differs.
2. Repeated search phrase with first continuation valid and second unsupported qualifier: use exact source span, reverse ordering control.
3. Search opponent library, destination under searching player's control: ownership unchanged.
4. Same artifact predicate, destination hand vs battlefield: cannot substitute destination descriptor from another instruction.
5. Candidate key compatible but source omitted from actual index: distinguish retrieval omission from predicate rejection.
6. Printed nonartifact with attested artifact library view: re-evaluate destination characteristics separately; do not carry library-only effects across zones.
7. Restricted search may find zero despite eligible cards; unrestricted mandatory search differs. Do not infer obligation from candidate count alone.
8. Two copies of same Oracle ID: two occurrences, one definition; acquisition consumes selected occurrence only.
9. Search prohibition or replacement: eligible card does not establish permission or actual destination.
10. Tutor to hand followed by deployment: independently validate costs, timing and resources; do not credit battlefield availability early.

## Assembly model
Definition eligibility -> occurrence availability -> search permission and selection cardinality -> destination proposal -> replacement resolution -> committed zone transition -> entry/SBA/trigger obligations -> usable component. Each stage has distinct evidence and failure modes. Search result, reveal, shuffle and optionality belong to instruction execution, not just card matching.

Pathmaker threshold routes eligible artifacts; it does not constrain search eligibility to MV <=2. Higher MV artifacts remain eligible and require subsequent deployment. Repeated acquisition consumes finite library inventory; repeatable AAA resource closure does not prove unlimited tutor outputs. Separate productive counters, mana, library depletion and pending obligations.

Recommend Codex consume these as independent controls; no claim of production defects beyond source-level representation/interface observations.
