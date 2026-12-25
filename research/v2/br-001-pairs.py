"""BR-001 pass 2. Manual interaction evidence plus bounded arithmetic controls.
Run in research/v2 after br-001.py. No deck or factory classifications overwritten.
"""
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


def satya(energy, combats, copy=True):
    """Resolve Satya before Runners. Pay on the last Runner trigger only."""
    runners = 1
    balances = []
    for _ in range(combats):
        energy += 2 + 2*runners
        if energy < 8:
            break
        energy -= 8
        balances.append(energy)
        runners += int(copy)  # fresh token first declared NEXT combat
    return balances


def haze(mana, prior, attempts, artist=True):
    """Artist already present. Four mana with buyback. Red available."""
    balances = []
    for _ in range(attempts):
        if mana < 4:
            break
        mana -= 4
        if artist:
            mana += 1 + prior
        balances.append(mana)
        prior += 1  # copies do not add to the storm count
    return balances


def basker(energy, creatures, combats):
    for i in range(combats):
        energy += creatures + 2
        if energy < 8:
            return i
        energy -= 8
    return combats


def controls():
    # Finite probes corroborate inequalities. No Magic game runner here.
    assert satya(6, 6) == [2, 0, 0, 2, 6, 12]
    assert satya(5, 6) == [1]
    assert satya(6, 6, False) == [2]
    assert len(satya(2 + 4, 50)) == 50
    minima = [min(m for m in range(15) if len(haze(m, n, 25)) == 25) for n in range(5)]
    assert minima == [10, 7, 5, 4, 4]
    assert haze(9, 0, 5) == [6, 4, 3]
    assert haze(10, 0, 5) == [7, 5, 4, 4, 5]
    assert haze(10, 0, 5, False) == [6, 2]
    assert basker(0, 6, 50) == 50
    assert basker(8, 5, 50) == 8
    assert basker(2, 2, 50) == 0
    for life in range(1, 101):
        loss = (life + 1)//2
        assert life - loss - loss <= 0
        assert life - loss > 0 or life == 1
    print("Startup mana for Haze at 0..4 prior casts:", minima)


# ID: (classification, required additional role or route, output, stock examples to cross-check)
cases = {
 3: ("assisted", "Extra surviving target at trigger placement. See one-body route.",
     "Repeat deaths and counter placements. Mandatory draws can cap the line.", ["Ignoble Hierarch","Auntie Ool, Cursewretch"]),
 4: ("assisted", "Two expendable bodies. Prossh supplies both.",
     "Repeat sacrifices with zero net bodies. Damage needs a payoff.", ["Prossh, Skyraider of Kher","Goblin Sharpshooter"]),
 9: ("pair", "Pair banks its own energy over normal combats.",
     "Repeat extra combats with growing Runner count.", []),
 10: ("assisted", "Four more bodies for steady state with no outside energy.",
      "Repeat extra combats at six creatures.", []),
 13: ("assisted", "Initial legal instant or sorcery of mana value at most four.",
      "Repeat copies. Artist makes Treasure if present.", ["Prismari Command","Storm-Kiln Artist"]),
 14: ("pair", "Venser must be a Dack hit. Topdeck setup improves reliability.",
      "Renew entry triggers and copy available opposing permanents.", ["Brainstorm"]),
 15: ("pair", "Artist already present. Ten mana suffices from zero prior spells.",
      "Repeat casts and copies, pump and surplus Treasure.", []),
 60: ("assisted", "Damage to Reckoner. Neither piece supplies the first hit.",
      "Repeat damage events. Exit hit retains original size.", []),
 115: ("assisted", "Untapped Vampire required for kicker.",
       "Eliminate one opponent at ordinary life totals. No recurrence.", ["Vampire Nighthawk"]),
 117: ("assisted", "A counter placement after the copy exists.",
       "Arbitrary growth. Combat conversion separate.", ["Ghave, Guru of Spores"]),
 141: ("assisted", "A counter placement before the temporary copy expires.",
       "Arbitrary growth. Shalai and Hallar adds damage.", ["Gavony Township","Shalai and Hallar"]),
}


def main():
    controls()
    raw = gzip.decompress(Path("pc-001-fp-evid-stock-v3.json.gz").read_bytes())
    assert hashlib.sha256(raw).hexdigest() == "e6b2df9e6381c254b734a27a7c3e1aeb7d9a48f43ae82e8639614723807996b1"
    inventory = {d["id"]: d for d in json.loads(raw)["decks"]}
    with open("br-001-stock.csv", encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["id"] for r in rows}) == 178
    wanted = {f"PC-001.{i:03d}" for i in cases}
    assert wanted == {r["id"] for r in rows if r["review"] == "Discuss B4"}
    output = []
    for r in rows:
        if r["id"] not in wanted:
            continue
        deck = inventory[r["id"]]
        assert r["deck"] == deck["name"] and r["starting_table"] == "B3"
        names = {e["name"].split(" //")[0] for e in deck["entries"]}
        a, b = r["assessment"].split(". ", 1)[0].split(" + ")
        kind, need, result, support = cases[int(r["id"][-3:])]
        assert {a,b,*support} <= names
        table = "B4" if kind == "pair" else "B3"
        output.append(dict(id=r["id"], deck=r["deck"], first=a, second=b,
                           finding=kind, table_if_planned=table, condition=need,
                           output=result, stock_examples=" | ".join(support), pc_source=r["pc_source"]))
    with open("br-001-pairs.csv", "w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, fieldnames=output[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
    calls = {r["id"]: r["starting_table"] for r in rows}
    calls.update({x["id"]: x["table_if_planned"] for x in output})
    print("Factory", Counter(calls.values()))
    with open("br-001-league-overrides.csv", encoding="utf8") as f:
        for override in csv.DictReader(f):
            calls[override["id"]] = override["list_screen"]
    print("League restoration only", Counter(calls.values()))


if __name__ == "__main__":
    main()
