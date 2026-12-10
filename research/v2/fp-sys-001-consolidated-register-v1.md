# FP-SYS-001 consolidated implementation register v1
2026-12-10. Baseline Fingerprint c9c0850d0f70f922530a55ed3c4834e84b375fbc. Reconciliation of seven GAP reports and XRA-002 5e85f8d04d8ff7e5764c435d6417be13b9d2ffea; DISC checkpoint 085fc4c53ce6a853272f9bdbc713590fc86f4aa8. Original IDs retained; grouping is not deletion or proof of equivalence.
| Work package | Primary findings | Acceptance boundary |
|---|---|---|
| W01 Evidence and coverage | G03-07,G04-07,G06-03,05,06,09 | Exact selectors, pair-attempt ledger, distinguish unqueried/filtered/empty/unsupported/rejected/supported; no inference of rejection from empty result |
| W02 Retrieval parity | G03-01,02,03,05,06,G02-07 | Direct vs indexed vs materialized bounded comparison; Named Tutors reuse; report truncation and fallback cost |
| W03 Typed extraction and projection | G01-01,02,03,04,07,08,09; G02-01,02,03,04,05,06; DISC-010 | Payer, resource eligibility, measurement population, output, zone destination and uncertainty independent; G01-09 nondefect unless reproduced |
| W04 Context and instruction semantics | G01-05,06,G04-01,02,05,06,08; DISC-009,014,015 | Reuse SEM001A, facets, typed predicates; admitted quantified draw only; preserve event-time context and unknown multiplicity |
| W05 Occurrence and state continuity | G03-04,G04-03,04,09,G05-01,02,03,04,05,07; DISC-013–017 | Reuse cast-copy identity and existing composition; one sacrifice cannot pay twice; actual vs projected events; preserve replacement choices and bounded exhaustion |
| W06 Engine accounting | G05-06,08,G06-08; DISC-018 | Restricted mana, life, readiness, obligations, intermediate feasibility; graph cycles hypotheses only |
| W07 Discovery and reporting | G06-01,02,04,07 | Reproduce import defect; manifest population; distinguish degree from value, heuristic from measured; discovery consumes W01–06 evidence |
All 49 GAP IDs assigned once as primary ownership (9+7+7+9+8+9). Cross-dependencies allowed. DISC-011/012 retain existing order and latent-index research, not proven defects; DISC-010/017 distinct measurement and temporal concerns. No new ontology.
## Shared fixture registry (logical IDs, not new executable fixtures)
F01 exact stock/face identity: FP-EVID PR43 111 rows; facets Prepare/Room controls.
F02 tutor passive target: Named Tutors; direct/index/materialized parity.
F03 token vs sacrifice: Treasure/Food/Clue/creature/artifact creature; G02/G04.
F04 measured vs produced: Treasure per creature, creature per artifact; DISC-010.
F05 zone and payment: Rest in Peace sacrifice, two competing costs, hand vs battlefield recursion; DISC-013.
F06 entry and replacement: Torpor Orb/Panharmonicon, Divine Visitation, Scute grouping; DISC-014/015.
F07 occurrence: Volo spell copy not cast or token creation, repeated resolution IDs; DISC-016.
F08 modal and thresholds: Quandrix Charm existing SEM001A, QS printed/contextual/realized options, XP Mizzix cast threshold.
F09 resource closure: PC D693–695 Sliver, D704 Cormela, D714 Chauffeur, mandatory Banner draw; XRA v3.
F10 unsupported/unknown: quantified draw vs ordinary draw, unsupported pair, residual text, unknown fallback.
Reuse existing fixture IDs and exact source evidence before creating tests; registry is planning crosswalk, not authenticated card evidence.
## Execution order
W01 first, then W02 bounded measurements; choose one reproduced W02/W03 defect, no simultaneous broad rewrite. W04 only as needed for chosen slice. W05 separate follow-on, W06 after continuity, W07 descriptive fixes may be isolated but no discovery claims before coverage. Preserve production branches, frozen ledgers, existing tests. XP closure review only; QS/REC/PC continue independent research, DISC becomes hypothesis input not parallel implementation. No automation changes or merges authorized here.
## Limitations
Static reconciliation, no production execution, no latest REC verification, no archive verification. 49 findings are not 49 bugs. No assertion that all DISC or deck findings are exhausted.