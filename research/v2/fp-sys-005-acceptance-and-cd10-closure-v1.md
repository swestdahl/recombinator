# FP-SYS-005 — Independent acceptance reconciliation and CD03/CD10 closure design

Date: 2026-12-10. Independently inspected GitHub PR46 at `0084be9e37620c35efa3b30b0f27a4eab28c2c5e`, its capability-dynamics review, final report, acceptance evidence, and `integrated.json` section structure; read the relevant production tests. No changes to Fingerprint/PR46.

## Provenance and acceptance precision

- PR46 remains **open, draft, unmerged**, targeting `fp-sys-004-continuation` at `6f866f3c4d238a77536710caf56be75f1fec5830`.
- `0084be9` is *one commit ahead of* `21797a39b6e93fc85a28da088ba326a1ef93f42f` and changes only `docs/research/FP-SYS-005-capability-dynamics-review.md` (added 24 lines) and `docs/research/FP-SYS-005-final-report.md` (added two lines). This follow-up is documentation-only.
- FP-SYS-005 initial implementation tested `b38b2fe2a82bc0aec9ef9fc3147cd8503c91a04d`. Allocation follow-up benchmark tested `c66bfe7acb157be3ab65220e072c5dfed2a8e377`; its identical evidence SHA-256 is `f8f0c7e434ce23e1014326f890785b01c2f9bb26bf9b44bc82da08afc7693b46`. The reviewed head adds no code changes.
- Final acceptance records focused 79, dataset-independent 475 (one corpus-dependent test deselected), full corpus 476 plus 1,078 subtests, 18 verified dataset checks, smoke, and standalone identity 16,276 entries, zero failures/unresolved. The narrower documentation follow-up reports 52 focused tests; this is not a full rerun. GitHub Actions run `48655690388` concluded success on reviewed head. The initial full-corpus local suite should not be presented as newly rerun at documentation head.
- Archived baseline SHA `fa6da9189698128c6e831f98881e58ec9fc1f0ba4a8effaf595acd64e3bd8c25`. FP-SYS-004 replay present.

## Empirical findings

Read evidence structure: P01 `productive` has Sol Ring and Arcane Signet cases with three cycles each. R01 `replacements` has uncompensated failure, three Heartstone cycles, three Training Grounds cycles; R02 has three Pitiless Plunderer+Treasure cycles. P02 `combined` has four reducer/rock pairings, three cycles each. `negative_controls` includes missing rock, illegal target, exile, diverted first untap, and both-rock outcomes. `capability_allocation` has:
- Dross / Sol Ring: +2 C, Dross ready, three cycles.
- Sol Ring / Dross: +2 C, Dross ready, three cycles.
- Sol Ring / Sol Ring: +4 C on attempt, Dross remains tapped, next crew rejects `crew_creature_not_available`.

The review maps CD01, CD02, CD04, CD05, CD07, CD08 to concrete production traces; CD06 to transition with synthetic intervening state; CD09 to production payment; CD11 to production payment plus contract; CD12 to structural comparison contract. CD03 is open synthetic scheduler control, CD10 lacks unified fuel-positive-output-to-exhaustion witness. Avoid incorrectly marking all twelve as game-level production proofs.

## CD03 — deadline counterfactual (synthetic, explicitly not Pathmaker behavior)

The real Pathmaker engine has **no requirement that Dross be untapped between the two deaths**; swapped untaps succeed. To test scheduling semantics without inventing an actual rules constraint, add an isolated contract fixture with two untap opportunities, first after Prototype death and second after Pathmaker death, plus a *stipulated extra requirement* Dross untapped **before** Pathmaker death (or a separate intervening consumer with an attested requirement).
- Dross then rock should satisfy interim and terminal requirements and produce +2.
- Rock then Dross should fail the interim requirement, even though its terminal state could be restored and resource total equal.
- Rock then rock should fail interim and terminal crew readiness.
- Clearly label synthetic requirement; do not modify true Dross or crew Oracle behavior. Add a known-live eligibility and distinct event occurrence assertion. This tests deadline semantics, not another Pathmaker rules claim.

## CD10 — proposed **actual-state**, finite crew fuel witness

A stronger fixture can extend the existing production both-Sol-Ring failure into **several** productive cycles using finite fresh crew creatures. This uses archived card definitions, actual Pathmaker library acquisition, and crew costs instead of scalar fuel.

Assumptions and construction:
1. Maintain existing Altar, Skulkin, Prototype, Dross, Sol Ring, Pathmaker engine; retain the two-C reserve and main-phase timing. From archived FP-SYS-004 records, **Alpha Myr** and **Bronze Sable** are distinct artifact creatures of mana value 2 and printed power 2. Pathmaker can acquire either from library to battlefield. They are legal Crew 2 contributors; tapping a newly controlled creature for a vehicle's crew cost is allowed.
2. In all measured iterations, target **Sol Ring with both** Dross untap triggers, tapping it for +2 C before each untap. Dross is never untapped, after its initial crew use, until the scenario ends. No other card untaps Dross, Myr or Sable. Keep every iteration within the same turn; allowing a normal untap step would invalidate the finite-fuel claim.
3. Crew Pathmaker the first productive iteration with initially untapped Dross (or stage Pathmaker appropriately). After its persist return, choose its optional search to acquire the first 2-power artifact creature to the battlefield, using actual inventory and trigger obligations. On next iteration, crew with that fresh creature (now tapped and unavailable for further same-turn crew); then tutor the second 2-power creature. On third iteration, crew with the second. Dross remains tapped. At the next crew attempt, Prototype is only 1 power; other crew sources are tapped; both finite 2-power creatures are tapped. Search inventory is exhausted. The exact fourth attempt should reject Crew 2. 
4. Expect +4 C realized on each of three productive iterations (as long as both Dross death triggers occur), and two finite library acquisitions progressing 2→1→0 on the selected crew supply. No direct claim that the engine's general mana capability is infinite. The *both-rock productive subarchitecture* terminates due to consumed untapped creature supply, while the ordinary one-untap-for-Dross architecture would remain possible if assignments change and Dross is restored; prove this distinction.
5. Benchmark must bind real archived Oracle IDs, actual origin and resulting fresh IDs, battlefield entry, non-tap-cost creature crew, targeted Dross trigger placement/resolution, tap status, Pathmaker search per-return, library inventory, deadlines and no intervening untap. Ensure initial staging does not consume a supply card during warmup inadvertently. If the exact sequence cannot be legally staged, record the failing step rather than silently injecting a creature.
6. Controls: one supply creature only (earlier stop), Dross restored on either trigger (renewable alternative), step into a new turn with untap (finite same-turn exhaustion no longer holds), supply in hand instead of battlefield (not yet crew capable until deployed), absence of sufficient power, and a prohibited/exiled search target.

This is a **proposed production test**, not an executed trace; count and outputs require verification. It represents a stronger CD10 case than simply counting tutor cards added to hand: each spent creature loses a same-turn crew resource, and positive mana accumulation is halted by that depletion.

## Other discoveries, scope and next gate

- Exact event occurrence versus obligation vs fresh object identity is now production-grounded for an admitted death/entry path.
- Win condition still not executed. Walking Ballista is only a candidate; requires proper X-cost casting, counters, damage activations, legal targets, priority and opponent life. Do not claim lethal yet.
- General death listeners, broad event-time characteristic derivation, opposing interaction, alternative commander roles and state-wide exact game semantics remain bounded.
- Candidate substitution is validated for specific reducers and Treasure mechanics, not universal interchangeable cards.
- Recommend **one small follow-up fixture cohort** with CD03 contract and CD10 finite crew-fuel, rather than refactoring ontology or re-running full corpus for a documentation-only update. On new implementation commit run focused + deterministic evidence, and full acceptance if modifying production transitions. Preserve all prior benchmark hashes and PR46 as draft until release decision.

Sources:
- https://github.com/swestdahl/mtg-fingerprint/pull/46
- https://github.com/swestdahl/mtg-fingerprint/blob/0084be9e37620c35efa3b30b0f27a4eab28c2c5e/docs/research/FP-SYS-005-capability-dynamics-review.md
- https://github.com/swestdahl/mtg-fingerprint/blob/0084be9e37620c35efa3b30b0f27a4eab28c2c5e/docs/research/FP-SYS-005-final-report.md
- https://github.com/swestdahl/mtg-fingerprint/blob/0084be9e37620c35efa3b30b0f27a4eab28c2c5e/docs/research/evidence/fp-sys-005/integrated.json
- https://github.com/swestdahl/mtg-fingerprint/blob/0084be9e37620c35efa3b30b0f27a4eab28c2c5e/docs/research/evidence/fp-sys-005/acceptance.json
