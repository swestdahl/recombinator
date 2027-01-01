"""python3 -B research/gp-001/crypt_target.py SNAPSHOT
REC a40c0472b6c995ffb9329147210b6ebb76970694. PR #9 3a2975efeb21ff860958a29c1ac74664e8f92be0
requires explicit passes, one-mana control and voluntary sacrifice. CR as in
crypt_windows; same main phase. Add one battlefield Ornithopter (no dies trigger).
Fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196 research/qs-data-002/snapshot.
Next test targeted exile instead of a sweep. No claim of sustained production.
"""
import hashlib
import json
import sys
if not __debug__:
    raise RuntimeError("Assertions required")
from pathlib import Path
from crypt_windows import run

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert digest(Path(__file__).with_name("crypt_windows.py")) == "03eb38b3e179c04212c7d6ea99fbcbd2a526b8a708403559306a97d1289d7cfa"
path = Path(sys.argv[1]) / "cards/a3.jsonl"
assert digest(path) == "16d1f45ca4586edfe619f19bd6663b88e0cef703b488d788853d65d5984b1dce"
card, = [c for c in map(json.loads, path.read_bytes().splitlines())
         if c["oracle_id"] == "a3a98bc9-caa0-49b7-951c-fe4e4f54e4ba"]
assert card["type_line"].startswith("Artifact Creature") and card["oracle_text"] == "Flying"
assert run("control")["mana"] == 0 and run("sacrifice")["stop"] == "illegal target"
assert run("cast", sacrifice_diver=False)["mana"] == 0

def trial(when, spend):
    # Replay accepted cast-window prefix until opponent's Crypt goes on stack.
    trace = []
    for row in run("cast", sacrifice_diver=False)["trace"]:
        row["objects"]["Ornithopter"] = "B0"
        trace.append(row)
        if row["action"] == "Crypt activated at cast":
            break
    assert trace[-1]["action"] == "Crypt activated at cast"
    z = trace[-1]["objects"].copy()
    m = trace[-1]["mana"]

    def move(name, src, dst, action, gain=0):
        nonlocal m
        assert z[name][0] == src
        z[name] = dst + str(int(z[name][1:]) + 1)
        m += gain
        trace.append(dict(action=action, mana=m, objects=z.copy()))

    def cash():
        move("Ornithopter", "B", "G", "Altar with priority", 2)

    trace.append(dict(action="Crypt controller passes priority", mana=m, objects=z.copy()))
    if when == "before":
        cash()  # opponent passed after Crypt activation
    for name in ("Retriever", "Ornithopter"):
        if z[name][0] == "G":
            z[name] = "E" + str(int(z[name][1:]) + 1)
    trace.append(dict(action="All pass; Crypt resolves simultaneously", mana=m, objects=z.copy()))
    move("Diver", "S", "B", "All pass on Diver; active player gets priority")
    if when == "after":
        cash()
    if spend:
        move("Diver", "B", "G", "Sacrifice Diver", 2)
        locked = [(n, obj) for n, obj in z.items() if n in ("Retriever", "Ornithopter") and obj.startswith("G")]
        if locked:
            (name, obj), = locked
            assert z[name] == obj
            move(name, "G", "H", "All pass; return locked " + name + "." + obj)
        else:
            trace.append(dict(action="No target; remove trigger", mana=m, objects=z.copy()))
            if when == "late":
                cash()  # no retroactive target
    return [m, z["Diver"], z["Ornithopter"]], trace

expected = {"before": [4,"G4","E2"], "after": [4,"G4","H2"],
            "late": [4,"G4","G1"], "keep": [2,"B3","G1"], "both": [0,"B3","B0"]}
for key, want in expected.items():
    actual, trace = trial("after" if key == "keep" else key, key not in ("keep","both"))
    if actual != want:
        raise AssertionError((key, actual, want))
    print(json.dumps(dict(case=key, expected=want, observed=actual, trace=trace)))
