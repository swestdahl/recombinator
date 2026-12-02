# Recombinator v2 — experimental ontology, draft 0.1

## Freeze contract
V1 is preserved as an immutable research baseline at Git blob 81cfc62173e752c4fc10458d906f7b3c2e015156 (commit 0d3be0fc438e0bdd235cedac38b37882ec89147c). 25 concepts, 168 written assessments, 111 commander configurations, 292 active assignments. All evidence caveats survive. Do not change its vocabulary, tags, scoring or pairing records in the course of v2 research. Corrections to historical facts belong in a separate errata ledger. V2 has no release or migration approval. New cards enter a separate candidate intake. No custom card designs.

## Challenge
Reject a flat taxonomy. Separate operation, qualifying condition, quantitative property, relation, strategy and experiment. A box is useful only if moving something into or out of it changes the analysis. Never infer a deck property from a commander alone. No fixed count or equal family size.

## Six working record types (not six new architectural families)
1. Operation: a change in game state or permission. Examples: movement, creation, modification, copying, payment, access, restriction, scheduling, information disclosure. Use MTG Fingerprint's semantic IR rather than duplicate its event vocabulary; these are provisional conceptual glosses.
2. Predicate: typed selection/eligibility condition, including controller, owner, zone, card type, subtype domain, characteristic, timing, quantity, comparison and duration. A threshold is a predicate, not an operation.
3. Measurement: named quantity, counted event, observation window, baseline, unit, and intervention. Accumulation, frequency, yield, concentration and diversity are not interchangeable.
4. Relationship: directed dependency between operations or packages, with seed, costs, event trace, termination, and failure domains. Includes feed-forward convergence, feedback, substitution and liability separation.
5. Strategy: a deck-level construction or objective with evidence from actual inventory; includes composition, optionality and multiple victory routes.
6. Comparison: intervention across legal configurations or game states; includes Flux and ablation. Declare what is held constant. No counterfactual claim without a comparator.

These are record roles, not exclusive buckets for cards. One ability may have multiple operations and predicates. Record type, subject scale and evidence status are independent.

## Crosswalk (v1 IDs are permanent)
| ID | V1 | V2 disposition |
|---|---|---|
| 0 | Convergence | Relationship: multiple distinct paths to a common resource; define path equivalence and resource |
| 1 | Recursion | Relationship: reuse after prior expenditure/loss; requires history, not just movement |
| 2 | Substitution | Relationship: alternate means to same functional end; distinguish payment, eligibility and replacement |
| 3 | Resource Migration | Decompose into movement, access and storage; store actual zone and permission |
| 4 | Persistence | Measurement/relationship: retention across a specified disruption or transition |
| 5 | Amplification | Measurement: output per named input event; split copy, quantity modification and scaling |
| 6 | Entanglement | Relationship: reciprocal dependency, with positive feedback and closed loop separately identified |
| 7 | Throughput | Measurement: count named events per declared window; no automatic equivalence to amplification |
| 8 | Transformation | Decompose into characteristic change, identity copy, eligibility and permission changes |
| 9 | Temporal Engineering | Operation/measurement: change schedule, timing window or delay; ordinary trigger timing not enough |
| 10 | Threshold Engineering | Predicate plus strategic exploitation; distinguish numerical cutoff, first/next gate, and comparative condition |
| 11 | Distribution | Operation/measurement: allocation across identified recipients; count and allocation rule |
| 12 | Event Interception | Quarantine: no independent classification until distinct counterexamples |
| 13 | Flux | Comparison: legal configurations with same inventory, divergent strategic behavior |
| 14 | Saturation | Strategy/measurement: concentration along named characteristic |
| 15 | Orthogonality | Strategy/measurement: diversity along named characteristic; test whether existing name misleads |
| 16 | Confluence | Strategy: independent victory paths, shared failure-domain analysis |
| 17 | Superposition | Strategy/state: multiple feasible future choices with actual preserved access |
| 18 | Choice Engineering | Decompose into option construction, chooser assignment, incentives and outcome normalization |
| 19 | Concealment | Operation/state: information access and disclosure; distinguish private inventory and hidden identity |
| 20 | Constraint Engineering | Operation: restriction of feasible actions; overlapping parent Decision Engineering |
| 21 | Asymmetry | Comparison: unequal outcomes/permissions under specified actors and baseline |
| 22 | Inversion | Relationship: adverse input or cost produces useful output; prove drawback, not mere cost |
| 23 | Decoupling | Relationship: obtain benefit while avoid or reduce linked liability; compare counterfactual |
| 24 | Externalization | Relationship: another actor supplies a necessary input; distinguish actor, owner, controller, beneficiary |

## Non-negotiable tests
- Do not use established Magic terms for unrelated abstract concepts. Actual game operations retain their rules names.
- Every claim identifies its subject and scope. Card, ability, package, deck and configuration are not interchangeable.
- Distinguish actual rules events from derived measurements. Trigger copies, spell copies, cast events, token count and token-entry batches are separate.
- For numerical claims declare numerator, denominator, time horizon and baseline.
- Require positive and negative controls. An unverified plausible interaction stays a hypothesis.
- No arbitrary tag cap; no reward for number of labels. An enabling contribution must identify the missing component and explain why this commander is specifically useful.
- Preserve provenance: source URL, text version/date, exact claim checked, confidence and counterexample. An absent source cannot be called verified.
- No promotion to deck-supported without legal configuration, inventory and dependencies. No promotion to tested without reproducible gameplay or simulation.
- V2 should outperform V1 on discrimination, useful recipe construction and false-positive rejection, not coverage alone.

## First experiments — conceptual traces, not new Oracle verification
| Specimen | Separate boxes | Negative control |
|---|---|---|
| Yarok | Extra triggered ability occurrences per qualifying permanent entry | Does not increase entry count |
| Obeka | Additional upkeep steps per combat damage amount | Does not add draw or untap steps |
| Tatyova | One land-entry predicate, two outputs | No intrinsic additional land plays |
| Volo | Copy operation; no-shared-type predicate across specified zones | Two creature types are not automatically sufficient; evaluate actual overlap |
| Zimone | Face-down creation or face-up conversion; resolution-index gate | Turning face up is not entry or casting |
| Maskwood Nexus | Creature subtype modification | Cannot grant enchantment subtype Shrine |
| Tivit | Vote ownership, token production, artifact inventory | Different votes need not yield different token types; fixed base token total depends on votes |
| Ghave | Paid resource conversion | Reciprocal sustainable engine not established without supporting cards |
| Go-Shintai | Enchantment recovery; Shrine-specific token predicate | No intrinsic independent victory paths |
| 20 Ways to Win | Multiple finishers and possible shared engines | Number of finishers not number of independent paths |

## Reject or retain after adversarial test
- Resource Migration fails the identity test: Elsha grants access without moving the top card; Roon moves without granting persistent access. Separate primitives.
- Throughput and Amplification are not redundant when the input event is fixed; they can overlap if the measurement boundary changes. Report the boundary, not a forced exclusive label.
- Saturation and Orthogonality are composition measurements on a declared dimension. A deck may be concentrated on creatures and diverse in creature types. They are not global opposites.
- Choice Engineering does not distinguish changing incentives from changing legal options; separate choice structure, restrictions and payoff mapping.
- Event Interception has no clear exclusive operation yet. Quarantine, do not delete evidence.
- Convergence can exist without reciprocal feedback. Multiple inputs -> shared output is not a cycle.
- Entanglement, Confluence and Flux survive as package/deck/comparison properties. Zero intrinsic commander tags is expected, not proof of invalidity.
- Asymmetry is a comparison, not a resource or game operation. Evaluate baseline and beneficiary; symmetric text can yield unequal outcomes without itself guaranteeing them.
- Thresholds exist in ordinary Magic rules everywhere; only strategic use of a breakpoint is architecturally meaningful. Avoid classifying all mana costs as Threshold Engineering.
- Accumulation is missing as an explicit measurement; do not confuse stored quantity with growth rate or multiplication. Test Skullbriar and experience counters.
- Agency is missing as a structured field, not necessarily a new architecture: record chooser, controller, owner, source actor, beneficiary separately.

## Next experiment
Construct paired v1/v2 records for a stratified sample, using independently retrieved Oracle text and official decklists. Score each representation on false-positive rejection, ability to reconstruct a usable recipe, number of distinct mechanisms collapsed, and amount of unsupported inference. Use blind negative cases (e.g. wrong subtype, wrong zone, wrong event, wrong beneficiary). No scores until the experiment actually runs. V1 remains unchanged.
