# Functional state equivalence v1

Independent FP-SYS-003 research. No implementation branch writes. Builds on closure audit 90d3e6afac03fe243da3a7c86f65d43c8b9380e7.

## Executed synthetic experiment
A JavaScript signature projects role-labelled objects without occurrence IDs, retaining counters, owner, mana classes, pending obligations, turn and library count. Baseline Prototype plus1/minus0 owner A, Altar, Skulkin, two C, no pending, turn t1, library count3. Seven one-variable controls:
- fresh identity: equivalent=true; expected=true; pass=true
- restricted mana: equivalent=false; expected=false; pass=true
- minus counter: equivalent=false; expected=false; pass=true
- pending trigger: equivalent=false; expected=false; pass=true
- different owner: equivalent=false; expected=false; pass=true
- library depletion: equivalent=false; expected=false; pass=true
- turn change: equivalent=false; expected=false; pass=true

This is a synthetic projection experiment, not production execution or proof of behavioral equivalence. Library count and turn equality are deliberately conservative; they may be irrelevant to a local AAA subsystem.

## Critical limitation: reference preservation
Dropping IDs is unsafe when pending triggers, targets, attachments, delayed effects or other objects refer to them. A valid correspondence must preserve reference relationships and distinguish stale references from references to current occurrences. Example: pending target p1 with current Prototype p2 is not equivalent to pending target p2 with current Prototype p2. Never rewrite a stale reference to a new occurrence merely to obtain matching signatures.

## Proposed architecture
Define an explicit engine boundary and continuation contract. Compare required role predicates, spendable resources, relevant characteristics, pending obligations, external references, timing and finite inventories. Separate exact snapshot identity, structural correspondence, prerequisite satisfaction and demonstrated continuation. A signature is a candidate filter, not proof. Validate the next transition under each state; inductive repeatability requires a preserved invariant and assumptions.

## Next controls
1. Fresh occurrence with no external references vs fresh occurrence with stale target.
2. Two identical definitions occupying distinct roles: enforce injective correspondence.
3. Same mana count, different spending permissions.
4. Same counters, different temporary grants or active characteristics.
5. Same local AAA state, different library inventory: local equivalence may hold while Pathmaker assembly equivalence fails.
6. Same pending count, different trigger order or targets.
7. Same role inventory, different controller/owner.
8. Same state projection, different legal timing or replacement context.

Report equivalence relative to a named continuation, not a universal claim about game states. Preserve unknowns. Do not merge occurrence identities in the actual execution state.
