"""Bounded QS-001 audit. Run: python3 -B research/qs-001/candidate_membership.py SNAPSHOT
FP e3c6891a251d6ede95608f2a00171efa3f2ea196; REC a40c0472b6c995ffb9329147210b6ebb76970694.
PR #8 e2fd9ab9574c5fd990a12ca9f0ea44163abd28dc: count links before uniqueness.
PR #10 pending; never promote candidate rows to Dilemma events.
Connector JS equivalent executed; Python replay and full verify pending.
"""
import hashlib
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
root = Path(sys.argv[1])
PINS = {
    "generators/all.jsonl": "50aef8ae6f92efb8dc48cc427c35aa79507a56d3",
    "cards/3e.jsonl": "6560c83b059deb6ee7432557758d9de151852282",
    "printings/3e2.jsonl": "1d11602bf8d63719e9c1fdac25dc12e9c39d63f0",
    "cards/0f.jsonl": "e23f7c428e7d8bcd1ea6774b57fa49f75d4c9948",
    "printings/0f4.jsonl": "de26f92c998b174595b950d68a4e26145cd8967f",
    "cards/8c.jsonl": "55c47bf95399a3c71d8b2ce5198956ac5b0892f8",
    "printings/8cc.jsonl": "fd793d12934fcbd035148e3fd20b000aaece7234",
    "precons/LimitBreakFinalFantasyVii_FIC.jsonl": "7628fd55f6e8b7e85f378607e29455ed73c98042",
    "precons/RevivalTranceFinalFantasyVi_FIC.jsonl": "e4ec3fd4ccd2dd39e0958e7a92e860af9a9b8d50",
    "precons/LimitBreakCollectorSEditionFinalFantasyVii_FIC.jsonl": "136cdcba2c9b40d59f8a025c0eb4c4c4dac909af",
    "precons/RevivalTranceCollectorSEditionFinalFantasyVi_FIC.jsonl": "424b8152648b9014e8c7435ba192720fcc77a9e2"
}
EXPECTED = {"rows":6,"decks":4,"identities":3,"printing_ids":4,"repeatable":2,"one_shot":1}
IDS = ["3e2034ee-adc5-4a24-9605-c9722bf813c1","0f4350ad-dc44-4942-b097-e4033e29d659","8cc7e418-cc5e-4aef-9757-874223fccd74"]

def read(p):
    b = (root / p).read_bytes()
    assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == PINS[p], p
    return b.decode()

def rows(p):
    return [json.loads(x) for x in read(p).splitlines()]

def match(e, p):
    return all(e[a] == p[b] for a,b in (
        ("oracle_id","oracle_id"), ("printing","printing"), ("uuid","uuid"),
        ("setCode","set"), ("number","number"), ("name","name")))

hits = [x for x in rows("generators/all.jsonl") if "LimitBreak" in x[0] or "RevivalTrance" in x[0]]
assert len(hits) == len(set(map(tuple,hits)))
observed = dict(rows=len(hits), decks=len({x[0] for x in hits}),
                identities=len({x[1] for x in hits}), printing_ids=0,
                repeatable=0, one_shot=0)
printings = set()
for k, oid, q in hits:
    d = json.loads(read("precons/" + k + ".jsonl"))
    e, = [e for e in d["commander"] + d["mainBoard"] if e["oracle_id"] == oid]
    assert e["count"] == q
    p, = [p for p in rows("printings/" + oid[:3] + ".jsonl") if match(e,p)]
    assert not match(dict(e, number="INVALID"),p)
    assert not match(dict(e, uuid="INVALID"),p)
    printings.add(e["printing"])
observed["printing_ids"] = len(printings)
for oid in IDS:
    c, = [c for c in rows("cards/" + oid[:2] + ".jsonl") if c["oracle_id"] == oid]
    assert c["commander"] == "legal"
    t = c["oracle_text"]
    if "Exile this artifact:" in t:
        observed["one_shot"] += 1
    elif "At the beginning of combat on your turn" in t:
        observed["repeatable"] += 1
assert observed == EXPECTED
print(json.dumps(dict(expected=EXPECTED, observed=observed), sort_keys=True))
