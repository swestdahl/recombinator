"""Check reconstructed lists against QS-DATA-002.1. Costs are printed, before modifiers."""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = Path(__file__).resolve().parent
fixture = json.loads((HERE/"omega.json").read_text())
base = fixture["base"]
charms = base[1:21]
swaps = fixture["v0.6b"]


def replace(deck, changes):
    assert all(deck.count(old) == 1 for old in changes)
    return [changes.get(s, s) for s in deck]


control = replace(base, fixture["v0.5"])
challenger = replace(control, swaps)


def extract(root):
    ids = dict(fixture["oracle"])
    ids.update(json.loads((HERE/"modes.json").read_text())["extra"])
    rows = {}
    for prefix in sorted({oid[:2] for oid in ids.values()}):
        with (root/"cards"/(prefix+".jsonl")).open() as f:
            for c in map(json.loads, f):
                name = c["name"]
                if ids.get(name) == c["oracle_id"]:
                    assert name not in rows
                    rows[name] = [c[k] for k in ("oracle_id", "commander", "color_identity",
                                                 "type_line", "mana_cost")]
                    rows[name].append(hashlib.sha256(c["oracle_text"].encode()).hexdigest())
    assert set(rows) == set(ids)
    return rows


def validate(deck, rows):
    assert len(deck) == 100 and deck[0] == "Omnath, Locus of All"
    assert len({rows[s][0] for s in deck}) == 100
    assert set(charms) <= set(deck) and len(set(charms)) == 20
    assert all(s.endswith(" Charm") and rows[s][3] == "Instant" for s in charms)
    assert "Legendary Creature" in rows[deck[0]][3]
    identity = set(rows[deck[0]][2])
    assert identity == set("WUBRG")
    symbols = Counter()
    lands = 0
    reveals = 0
    for s in deck:
        oid, legal, colors, kind, cost, digest = rows[s]
        assert oid == fixture["oracle"][s] and legal == "legal" and set(colors) <= identity
        parts = re.findall(r"\{([^}]+)\}", cost)
        assert "".join("{"+p+"}" for p in parts) == cost
        assert cost or "Land" in kind
        symbols.update(parts)
        lands += "Land" in kind
        reveals += s != deck[0] and sum(bool(set(p)&identity) for p in parts) >= 3
    assert lands == 36
    return dict(size=len(deck), lands=lands, charms=len(charms), symbols=symbols,
                omnath_reveals_in_99=reveals)


def cards():
    return json.loads((HERE/"cards.json").read_text())


if __name__ == "__main__":
    rows = cards()
    if len(sys.argv) > 1:
        assert rows == extract(Path(sys.argv[1]))
    print(json.dumps({k: validate(d, rows) for k,d in
                      [("v0.5", control), ("v0.6b", challenger)]}, sort_keys=True))
