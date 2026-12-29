"""Keep scope and counterfactual reversals explicit."""
import json
from deck_validate import control, challenger, replace, swaps, validate
from omega_compare import experiment, db, policy


def ledger(results):
    for old, new in swaps.items():
        restored = replace(challenger, {new: old})
        validate(restored, db)
        cells = {s: r["cells"][old] for s,r in results.items()}
        n = policy["pairs_per_cell"]
        assert all(c["better"]+c["worse"]+c["tied"] == n for c in cells.values())
        yield dict(cut=old, added=new, eligible_builds=sum(old in d for d in (control, challenger)),
                   builds_examined=2, lost_roles=policy["lost"][old], pairs_per_scenario=n,
                   positive_cells=[s for s,c in cells.items() if c["delta"] > 0],
                   negative_cells=[s for s,c in cells.items() if c["delta"] < 0],
                   reinstatement_valid=old in restored and new not in restored,
                   adopted=False, decision="retain control pending lost-role tests")


if __name__ == "__main__":
    print(json.dumps(list(ledger(experiment())), indent=2))
