# Deficit-driven discovery v1

Independent research, no Codex branch writes. Extends substitution report 5545746c4d20a5e8fa48cf2a047dd7a12ae4a732.

## Deficit
Phyrexian Altar produces one unrestricted mana per sacrifice; Skulkin grant costs two generic. Assuming otherwise valid AAA return, recurring deficit is one usable mana. Search for applicable activated ability cost reduction or renewable death-linked usable mana. Spell-only reductions, delayed mana and life output are negative controls.

## Executed screening
Nine manually authored candidate descriptors based on known card abilities, not freshly verified archived Oracle records. JavaScript screening computes cost and output under stipulated scope and trigger resolution. This is neither corpus retrieval nor actual rules execution.
```json
[
  {
    "name": "Heartstone",
    "cost": 1,
    "out": 1,
    "delta": 0,
    "admitted": true
  },
  {
    "name": "Training Grounds",
    "cost": 1,
    "out": 1,
    "delta": 0,
    "admitted": true
  },
  {
    "name": "Biomancer's Familiar",
    "cost": 1,
    "out": 1,
    "delta": 0,
    "admitted": true
  },
  {
    "name": "Foundry Inspector",
    "cost": 2,
    "out": 1,
    "delta": -1,
    "admitted": false
  },
  {
    "name": "Goblin Anarchomancer",
    "cost": 2,
    "out": 1,
    "delta": -1,
    "admitted": false
  },
  {
    "name": "Pitiless Plunderer",
    "cost": 2,
    "out": 2,
    "delta": 0,
    "admitted": true
  },
  {
    "name": "Pawn of Ulamog",
    "cost": 2,
    "out": 2,
    "delta": 0,
    "admitted": true
  },
  {
    "name": "Black Market",
    "cost": 2,
    "out": 1,
    "delta": -1,
    "admitted": false
  },
  {
    "name": "Zulaport Cutthroat",
    "cost": 2,
    "out": 1,
    "delta": -1,
    "admitted": false
  }
]
```
Heartstone, Training Grounds, Biomancer's Familiar: candidate reductions applicable to creature activated abilities, minimum one mana. Pitiless Plunderer: other controlled creature death creates Treasure; sacrifice Treasure for mana. Pawn of Ulamog: nontoken creature death under your control may create Eldrazi Spawn, sacrifice for colorless. Verify exact archived text, timing, token characteristics, ownership, controller and color identity before acceptance. Death outputs require actual trigger resolution and token activation, not automatic mana. Foundry Inspector and Goblin Anarchomancer reduce spells, not this activation. Black Market delayed main-phase mana cannot be credited each iteration. Zulaport Cutthroat life output does not pay mana.

## Retrieval design
Query deficit by resource kind, quantity, spendability, recipient, required timing, repeatability, source event and target scope. Retrieve reduction and production routes separately. Rank only after eligibility and context evaluation. Preserve negative controls and unresolved evidence. Candidate screening must not be represented as corpus precision.

## Commander constraints
For the white-blue Guidelight Pathmaker deck, Heartstone and Training Grounds are plausible color-identity-compatible candidates; Biomancer's Familiar, Pitiless Plunderer and Pawn of Ulamog are not. This is an additional deck-construction filter, not a rules-level incompatibility.

## Next validation
Use archived records to verify all nine descriptors, run actual indexed retrieval with denominator, compare direct eligibility, then execute admitted candidates using production transitions. Test reduction floors, source type, control, death replacement, token suppression/replacement, trigger timing, finite resource depletion and color identity. No claim of novel combo or production closure.
