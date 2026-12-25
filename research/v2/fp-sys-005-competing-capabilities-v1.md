# Competing capability allocation v1
Independent synthetic enumeration, not production execution. D = Dross restoration, R = tap/untap rock for two surplus mana, X = hypothetical second restoration consumer. Each opportunity assigned one target or declined. Required targets must receive an assignment by specified inclusive opportunity deadline. Assumes independent eligible targets, no intermediate state changes beyond readiness, each rock assignment can produce two mana. X is synthetic, not a claim about a specific card.

Results:
```json
[
  {
    "name": "baseline",
    "total": 9,
    "feasible": 5,
    "maxSurplus": 2,
    "best": [
      "D/R",
      "R/D"
    ]
  },
  {
    "name": "early restoration",
    "total": 9,
    "feasible": 3,
    "maxSurplus": 2,
    "best": [
      "D/R"
    ]
  },
  {
    "name": "two required consumers",
    "total": 16,
    "feasible": 2,
    "maxSurplus": 0,
    "best": [
      "D/X",
      "X/D"
    ]
  },
  {
    "name": "target restriction",
    "total": 9,
    "feasible": 1,
    "maxSurplus": 0,
    "best": [
      "D/X"
    ]
  },
  {
    "name": "conflicting deadlines",
    "total": 16,
    "feasible": 0,
    "maxSurplus": null,
    "best": []
  },
  {
    "name": "third opportunity",
    "total": 64,
    "feasible": 13,
    "maxSurplus": 2,
    "best": [
      "D/R/X",
      "D/X/R",
      "R/D/X",
      "X/D/R"
    ]
  }
]
```

Finding: raw opportunity count is insufficient. Two opportunities can satisfy two consumers but produce zero surplus; two consumers with first-opportunity deadlines are infeasible despite equal total supply. Target restrictions can force a unique allocation. A third opportunity restores productive capacity only if timing and eligibility permit. The baseline has exchangeable restoration assignments; imposing early deadline removes one productive ordering. Model as occurrence-to-demand assignment with eligibility and deadlines, then replay actual transitions; static matching is a screening relaxation, not closure proof. Requirements may consume multiple units, share a single event, or dynamically change eligibility; do not assume universal one-to-one matching. Preserve optionality and distinguish infeasible from unknown. Next controls: shared event satisfies multiple listeners, target becomes invalid after earlier action, allocation produces new opportunity, and finite bootstrap inventory. No Codex branch writes.