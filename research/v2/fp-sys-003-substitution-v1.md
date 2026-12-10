# Engine substitution and minimal prerequisites v1

Independent research extending engine composition e91e159d198d01c7318b0f8dbc74708bb19eca23. No production branch writes.

## Executed synthetic controls
Seed two unrestricted mana, one available creature. Each iteration pays grant cost, sacrifices creature, produces specified mana, and stipulates return success or failure. Restricted output cannot pay grant. Cap eight iterations. No actual card rules or triggers executed.
```json
[
  {
    "name": "Baseline Altar",
    "cost": 2,
    "output": 2,
    "restricted": false,
    "returns": true,
    "iterations": 8,
    "unrestricted": 2,
    "restrictedMana": 0,
    "available": true,
    "capReached": true
  },
  {
    "name": "One-mana outlet",
    "cost": 2,
    "output": 1,
    "restricted": false,
    "returns": true,
    "iterations": 1,
    "unrestricted": 1,
    "restrictedMana": 0,
    "available": true,
    "capReached": false
  },
  {
    "name": "Restricted two-mana outlet",
    "cost": 2,
    "output": 2,
    "restricted": true,
    "returns": true,
    "iterations": 1,
    "unrestricted": 0,
    "restrictedMana": 2,
    "available": true,
    "capReached": false
  },
  {
    "name": "Reduced grant cost",
    "cost": 1,
    "output": 1,
    "restricted": false,
    "returns": true,
    "iterations": 8,
    "unrestricted": 2,
    "restrictedMana": 0,
    "available": true,
    "capReached": true
  },
  {
    "name": "Three-mana outlet",
    "cost": 2,
    "output": 3,
    "restricted": false,
    "returns": true,
    "iterations": 8,
    "unrestricted": 10,
    "restrictedMana": 0,
    "available": true,
    "capReached": true
  },
  {
    "name": "Return failure",
    "cost": 2,
    "output": 2,
    "restricted": false,
    "returns": false,
    "iterations": 1,
    "unrestricted": 2,
    "restrictedMana": 0,
    "available": false,
    "capReached": false
  }
]
```

Baseline and hypothetical reduced-cost/three-mana variants reach cap; one-mana output fails after one iteration from seed two; restricted output and failed return also fail after one. Cap reached is not proof of infinity. The one-mana case is an abstraction of Phyrexian Altar substitution, not an exhaustive evaluation of that card in a larger engine.

## Capability contract
Sacrifice outlet: eligible occurrence, cost timing, actual sacrifice, resource quantity/class, recipient, repeatability. Grant: target predicate, payment, resolution, duration. Return: death eligibility, last known counters, owner, new occurrence, entry and SBA. Productive output: legal recipient and counter quantity. A substitute must satisfy the composed contract, not merely share a role label.

## Minimality distinctions
Card count, bootstrap mana, recurring cost, external conditions, and required capabilities are separate objectives. A smaller card set can require a larger bootstrap or narrower context. Test necessity by removing a component and replaying; test substitution by replacing its capabilities and replaying. A failed deletion in one witness does not prove global necessity.

## Proposed controls
SU01 one-mana outlet with larger finite seed; SU02 restricted output; SU03 reduced activation cost (hypothetical, verify actual cost reducer scope); SU04 output surplus; SU05 return failure; SU06 alternative target predicate; SU07 one card fills multiple roles without incompatible timing; SU08 two cards jointly replace one capability; SU09 tutor access vs actual deployment; SU10 substitute changes productive output while preserving closure.

## Discovery recommendation
Use role matches for candidate retrieval, then compare typed capability contracts and execute bounded witnesses. Preserve resource deficits and missing conditions as actionable explanations. Search for compensating capabilities only after identifying the deficit. No claim of real replacement cards beyond the illustrative Altar contrast; no corpus search performed.
