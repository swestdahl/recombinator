"""Conditional one-slot interventions. The held control never spends on its old slot."""
import json
import random
from itertools import combinations, product
from deck_validate import HERE, cards, charms, swaps, validate, control, challenger
from mana_accounting import Unit, boundary, payment, refresh

policy = json.loads((HERE/"policy.json").read_text())
db = cards()
water = "Bender's Waterskin"
chimes = "Victory Chimes"


def pay(tapped, bank, active, cost, purpose, orrery):
    sources = list("WUBRG")+["Command Tower"]
    if active in (water, chimes):
        sources.append(active)
    ready = [s for s in sources if s not in tapped]
    for size in range(len(ready)+1):
        for taps in combinations(ready, size):
            flex = [s for s in taps if s in (water, "Command Tower")]
            for colors in product("WUBRG", repeat=len(flex)):
                chosen = dict(zip(flex, colors))
                units = [Unit(chosen.get(s, "C" if s == chimes else s))
                         for s in taps]
                left = payment(bank+units, cost, purpose, orrery)
                if left is not None:
                    assert all(u.retained for u in left)
                    tapped.update(taps)
                    bank[:] = left
                    return True
    return False


def trial(active, requests, scenario):
    tapped, bank = set(), []
    omnath = scenario != "no_omnath"
    orrery = scenario == "orrery"
    if active:
        assert pay(tapped, bank, "", db[active][4], "setup", orrery)
    setup = len(tapped)
    if scenario == "removed":
        active = ""
    if scenario == "hit":
        if active == "Nature's Will":
            banked = len((set("WUBRG") | {"Command Tower"}) - tapped)
            bank = [Unit("B", retained=True)] * banked
        tapped = refresh(tapped, "hit", active)
    banked = len(bank)
    paid = spent = used = expired = 0
    for name in requests:
        # Float only sources guaranteed to untap. Other sources stay available.
        all_sources = set("WUBRG") | {"Command Tower"}
        if active in (water, chimes):
            all_sources.add(active)
        renewing = all_sources - refresh(all_sources, "opponent", active)
        for source in sorted(renewing - tapped):
            bank.append(Unit(source if len(source) == 1 else "C" if source == chimes else "B"))
            tapped.add(source)
            banked += 1
        expired += 0 if omnath else len(bank)
        bank = boundary(bank, omnath)
        tapped = refresh(tapped, "opponent", active)
        before = len(bank) + len(all_sources - tapped)
        held = len(bank)
        if pay(tapped, bank, active, db[name][4], "instant", orrery):
            paid += 1
            spent += before - len(bank) - len(all_sources - tapped)
            used += held - len(bank)
    assert banked == used + expired + len(bank)
    return [paid, setup, spent, banked, used, expired, len(bank)]


def experiment():
    for deck in (control, challenger):
        validate(deck, db)
    rng = random.Random(policy["seed"])
    requests = [rng.sample(charms, 3) for _ in range(policy["pairs_per_cell"])]
    results = {}
    for scenario in policy["scenarios"]:
        held = [trial("", r, scenario) for r in requests]
        cells = {}
        for old, new in swaps.items():
            assert old in control and new in challenger
            tests = [trial(new, r, scenario) for r in requests]
            deltas = [b[0]-a[0] for a,b in zip(held, tests)]
            cells[old] = dict(new=new, totals=list(map(sum, zip(*tests))),
                              better=sum(d>0 for d in deltas), worse=sum(d<0 for d in deltas),
                              tied=deltas.count(0), delta=sum(deltas))
        results[scenario] = dict(held=list(map(sum, zip(*held))), cells=cells)
    return results


if __name__ == "__main__":
    print(json.dumps(experiment(), sort_keys=True))
