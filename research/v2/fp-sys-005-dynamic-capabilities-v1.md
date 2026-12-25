# Dynamic capability generation v1
Synthetic state-space experiment, not Magic production replay. Start with two opportunities; D and X are required restoration flags, R yields two abstract surplus units, decline consumes opportunity. Every action consumes one opportunity. In generation variant first D creates one extra opportunity (bounded once). Shared variant D also restores X. Invalidation variant D makes subsequent X illegal. Enumerate all terminal paths; feasible iff both flags restored. No actual card behavior asserted for X or generation.
```json
[
  {
    "name": "fixed",
    "terminal": 16,
    "feasible": 2,
    "max": 0,
    "best": [
      "D/X",
      "X/D"
    ]
  },
  {
    "name": "generated opportunity",
    "terminal": 37,
    "feasible": 13,
    "max": 2,
    "best": [
      "D/X/R",
      "D/R/X",
      "X/D/R",
      "R/D/X"
    ]
  },
  {
    "name": "shared restoration",
    "terminal": 16,
    "feasible": 7,
    "max": 2,
    "best": [
      "D/R",
      "R/D"
    ]
  },
  {
    "name": "target invalidation",
    "terminal": 15,
    "feasible": 1,
    "max": 0,
    "best": [
      "X/D"
    ]
  },
  {
    "name": "combined",
    "terminal": 37,
    "feasible": 28,
    "max": 4,
    "best": [
      "D/R/R",
      "R/D/R"
    ]
  }
]
```
Interpretation: fixed assignment cannot capture newly generated supply, shared effects, or order-dependent target eligibility. Shared restoration is not double spending: one event may satisfy multiple predicates if actual semantics establish both. Generated opportunity must carry causal provenance and fresh identity, and bounded generation must not be mistaken for recurrence. Invalidation requires re-evaluation at action time. Path counts are not probabilities or deck strength. Next controls: repeated generation with finite fuel vs renewable fuel, cycle detection modulo fresh IDs, pending obligations and productive deltas. Compare actual Magic analogues: death event triggers Dross and modular independently (shared cause, distinct obligations); persist return creates entry event (new opportunity); fresh object invalidates stale target. These analogues are grounded in FP-SYS-004 but this synthetic experiment does not execute them. No changes to Codex branch.