# FP-SYS-003 closure audit v1

Independent research; no implementation branch writes. Source: Fingerprint 7ef690246bca2d6e21c50184535ce3cd11b12a70 docs/research/evidence/fp-sys-002/engine-accounting.json. That artifact explicitly labels AAA production closure unverified and Cormela operational restoration stipulated.

## Executed independent arithmetic controls
Cormela abstraction: start with n unrestricted units, zero restricted red; each stipulated iteration consumes one unrestricted unit and adds one restricted red. Tested n=0..8 in JavaScript. Exactly n iterations, total mana n throughout, usable activation mana zero at termination. This is a resource counterexample, not a full rules execution.
AAA abstraction: start two unrestricted colorless and Prototype plus=2. Each iteration spends two, restores two, exports current plus counters to a legal recipient (assumed accepted), returns with plus=1. Five iterations yield cumulative exported counters 2,3,4,5,6; mana remains two. This is arithmetic only, not proof of legal transitions.

## Closure dimensions
- Required resource classes: compare spendability, not aggregate counts.
- Occurrence continuity: compare role-equivalent fresh objects, never require identical IDs; preserve ownership, relevant characteristics and external references.
- Pending obligations: compare stack/trigger/cleanup conditions at matching boundaries.
- Productive outputs: distinguish retained resources from exported counters or other payoffs.
- Finite inventory: library acquisition reduces remaining available targets; repeated searches need not imply unlimited acquisitions.
- Timing and external dependencies: explicitly bound turn, priority, target legality, replacement evidence and interaction assumptions.

## Proposed controls
CL01 equal total mana, decreasing spendable mana (Cormela).
CL02 transient first iteration vs steady-state AAA (2 then 1 modular counters).
CL03 decline modular placement: same resource restoration, zero exported counters.
CL04 recipient disappears: distinguish failed output from engine failure.
CL05 finite library of N eligible occurrences: at most N successful acquisitions absent replenishment; search/entry repeatability separate.
CL06 fresh IDs with unchanged functional roles vs stale external target references.
CL07 pending obligations accumulate despite matching resource totals.
CL08 zero net resource change but required timing window expires.
CL09 replenishment returns cards to library but fails to restore required characteristics or access.
CL10 output consumes a prerequisite: counter placement on crewed Pathmaker may restore a necessary counter state rather than constitute freely exportable output.

## Acceptance recommendation
Report separately assembly witness, finite execution witness, resource restoration, functional-state restoration, productive output and repeatability argument. Do not infer arbitrary repetition solely from three successful iterations. A bounded repeatability argument needs a transition invariant, legal continuation assumptions and accounting for all relevant decreasing resources. No claim of general decidability or full Magic simulation.

Pathmaker's library consumption and AAA's steady-state counter production must remain separate subsystems. The larger engine can have finite useful acquisition output even if a constituent recycling loop is repeatable.
