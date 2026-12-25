# FP-SYS-005 — Capability dynamics: research handoff v1

## Basis
Independent research alongside Codex, not production acceptance. Prior reports: a7bf1417eaf95fb58018e276abe59ae6f8ffbe9a (allocation), e214685bdcc46e58da7337296d75801bbdbbc0e1 (competition), da6c35a84769d992bcefd786c947ba4a9476e3f4 (dynamic generation). Production anchor FP-SYS-004 6f866f3c4d238a77536710caf56be75f1fec5830.

## Findings
Dross two-opportunity abstract model: 9 allocations, 5 restore engine, 2 productive assignments. Either untap can restore Dross if deadline is next crew; diverting first alone is not a valid failure control. Competition: 123 paths across six configurations, feasible counts 5,3,2,1,0,13 respectively. Equal supply/demand insufficient under deadlines and target restrictions. Dynamic model: 121 terminal paths across five configurations, feasible counts 2,13,7,1,28; maximum surplus 0,2,2,0,4. Generation, sharing and invalidation change feasible sequences. Shared cause does not imply shared resolution or double spending.

## New finite fuel experiment
Executed bounded scalar simulation: each cycle consumes one fuel, generates two output units; renewable variant restores one fuel before next cycle. Cap eight iterations. Results:
```json
[
  {
    "renewable": false,
    "seed": 0,
    "cycles": 0,
    "fuel": 0,
    "output": 0,
    "cap": 8
  },
  {
    "renewable": false,
    "seed": 1,
    "cycles": 1,
    "fuel": 0,
    "output": 2,
    "cap": 8
  },
  {
    "renewable": false,
    "seed": 3,
    "cycles": 3,
    "fuel": 0,
    "output": 6,
    "cap": 8
  },
  {
    "renewable": true,
    "seed": 0,
    "cycles": 0,
    "fuel": 0,
    "output": 0,
    "cap": 8
  },
  {
    "renewable": true,
    "seed": 1,
    "cycles": 8,
    "fuel": 1,
    "output": 16,
    "cap": 8
  },
  {
    "renewable": true,
    "seed": 3,
    "cycles": 8,
    "fuel": 3,
    "output": 16,
    "cap": 8
  }
]
```
Zero seed cannot bootstrap even renewable variant. Finite fuel produces finite output despite positive per-cycle productivity. Renewable variant reaches cap, not proof of indefinite recurrence. Fuel is synthetic; Magic analogues include library occurrences, expendable tokens, restricted mana and once-per-turn permissions. Do not treat these as interchangeable.

## Proposed representation
Capability descriptor; opportunity occurrence with causal event, controller, target predicate and window; demand with deadline and resource restrictions; allocation with consumed opportunity and actual outcome; generated opportunities with lineage; boundary with live occurrence mapping, pending obligations, finite inventories, permissions and resource ledger. Distinguish restoration, productive output, unused opportunity and rejected/expired opportunity. All labels provisional. Preserve actual MTG terminology.

## Production fixture requests
CD01 swap Dross assignments; CD02 both rock output but failed crew readiness; CD03 deadline conflict synthetic; CD04 one death creates distinct modular/persist/Dross obligations; CD05 persist entry creates fresh trigger; CD06 stale target invalidation; CD07 finite library tutor depletion; CD08 renewable resource reserve; CD09 zero seed bootstrap; CD10 positive output with declining fuel; CD11 same aggregate mana different restrictions; CD12 compare reference-preserving boundary with pending obligation mismatch. Use archived definitions and actual transitions where applicable; mark synthetic controls explicitly. Do not claim infinity from cap exhaustion. A recurrence argument needs invariant preservation, admissible transition sequence, no hidden depletion, and relevant timing/interaction assumptions.

## Discovery implications
Top-down fixed shell and bottom-up engine-first search both use same opportunity and demand semantics. Candidate retrieval can be static; feasibility needs state-dependent replay. Rank only feasible allocations; retain unresolved alternatives separately. Compensation may consume latent output, create new dependencies, or change identity. No production code or Codex branch changes. No merge.
