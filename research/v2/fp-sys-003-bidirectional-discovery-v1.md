# Bidirectional architecture discovery v1

User clarification: bottom-up and top-down are equally valid. This extends cb8cd445aa0779ea6d49128cbb5185edd3fbf4d2 and supersedes any interpretation that bottom-up discovery is merely migration from an existing shell.

Top-down: start with commander/deck and explicit constraints, discover or refine capabilities, evaluate substitutions, validate engine and deck fit. Fixed color identity is a hard legality constraint. Other deck preferences may be hard or soft as specified.

Bottom-up: start with interactions, engine or desired capability, validate operational witnesses, derive union of component color identities and separate actual mana requirements, discover eligible commanders and support architecture. Commander identity must contain required union, not necessarily equal it. No existing shell or migration penalty assumed. A commander may fill an engine role or merely provide access; distinguish these. Evaluate actual acquisition, deployment, redundancy and payoff.

Both directions share semantic evidence, occurrence-aware execution, closure, deficit resolution and composition. Iterate between directions without silently relaxing fixed constraints. Explicitly distinguish required identity from chosen identity and card color from identity.

Example: Phyrexian Altar plus Skulkin/Prototype with Heartstone or Training Grounds is a candidate for fixed WU Pathmaker; black compensation candidates remain valid research branches in bottom-up discovery. The latter need not preserve Pathmaker or its tutor architecture unless required by the engine contract. These are proposed candidates, not new validated combos.

Next experiment: compare fixed-shell screening with unconstrained engine-first screening using the same candidate descriptors, derive minimum identity unions, distinguish commander role fulfillment from color access, and test whether adding colors provides useful supporting capabilities rather than assuming expansion is inherently beneficial. No production changes or new execution claims.
