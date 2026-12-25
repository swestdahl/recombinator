# Engine composition and interference v1

Independent synthetic experiments; no production execution or writes to Codex branch. Extends functional equivalence report 4449d28826a5c86717560924b2b744dd4d971335.

## Executed controls
Scalar resource abstraction: actions are atomic net changes, negative balances forbidden. Zero net actions stipulate internal feasibility, not demonstrate it.
```json
[
  {
    "name": "Shared mana contention",
    "seed": 2,
    "a": -2,
    "b": -2,
    "expected": false,
    "trace": [
      2,
      0
    ],
    "ok": false,
    "closed": false
  },
  {
    "name": "Sequential resource restoration",
    "seed": 2,
    "a": 0,
    "b": 0,
    "expected": true,
    "trace": [
      2,
      2,
      2
    ],
    "ok": true,
    "closed": true
  },
  {
    "name": "Producer enables consumer",
    "seed": 0,
    "a": 2,
    "b": -2,
    "expected": true,
    "trace": [
      0,
      2,
      0
    ],
    "ok": true,
    "closed": true
  },
  {
    "name": "Consumer before producer",
    "seed": 0,
    "a": -2,
    "b": 2,
    "expected": false,
    "trace": [
      0
    ],
    "ok": false,
    "closed": false
  },
  {
    "name": "Finite surplus depletion",
    "seed": 3,
    "a": 1,
    "b": -2,
    "expected": true,
    "trace": [
      3,
      4,
      2
    ],
    "ok": true,
    "closed": false
  }
]
```
Separate ordering abstraction: one available creature, two mana; grant spends two and sets temporary flag; sacrifice consumes creature, produces two, and stipulated return occurs only with flag. No actual Magic rules resolution is modeled.
```json
{
  "grantFirst": {
    "ok": true,
    "trace": [
      {
        "mana": 0,
        "available": true,
        "granted": true
      },
      {
        "mana": 2,
        "available": true,
        "granted": false
      }
    ]
  },
  "sacrificeFirst": {
    "ok": false,
    "trace": [
      {
        "mana": 4,
        "available": false
      }
    ]
  }
}
```

## Findings
Individual feasibility does not imply joint feasibility. Net-positive composition does not imply feasible ordering. A feasible single composition does not imply closure (finite surplus depletion). Shared occurrence consumption changes subsequent eligibility. Internal costs must be exposed even when net resource change is zero.

## Proposed composition contract
Each engine exposes required roles, occurrence reservations, ordered costs, spendability predicates, outputs, restored roles, pending obligations, temporal conditions and finite inventory changes. Compose by checking producer-to-consumer compatibility and actual sequential transitions; do not add net vectors alone. Distinguish mutually exclusive alternatives, sequential reuse, simultaneous contention, prerequisite enablement and destructive interference.

## MTG research applications (proposed, not executed)
AAA supplies modular counters to crewed Pathmaker; counters spent cancelling minus counters are prerequisite restoration, not free surplus. Pathmaker searches consume finite inventory. Dross Scorpion untaps can enable further crew opportunities, but actual death, eligible target and trigger resolution must be established. Cormela restricted mana can enable spell payment but not generic activated ability payment. Torpor Orb can suppress a required tutor entry trigger while leaving entry itself intact. Shared sacrifice outlets cannot consume the same occurrence twice.

## Next fixtures
EC01 competing costs; EC02 order-dependent enablement; EC03 resource-class mismatch; EC04 shared occurrence reservation; EC05 suppression of another engine's trigger; EC06 finite inventory depletion; EC07 productive output diverted into prerequisite restoration; EC08 one engine changes another's target eligibility; EC09 independent engine schedules with shared timing window; EC10 identical net vectors with different intermediate feasibility.

Do not claim general composition or infinite loops from these abstractions. Recommend production transition replay and explicit engine-relative continuation contracts.
