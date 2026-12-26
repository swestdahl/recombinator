"""Run python3 research/gp-001/crypt_windows.py. Bounded two-object control.
Follow-up to checkpoint-2026-12-25.json, not a reconstruction of the full rig.
CR 2026-11-06: 117.3b-c, 400.7, 603.3d, 605.3b, 608.2b.
Fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196 QS-DATA-002.1 IDs below.
Active player's main phase, clear stack, normal priority, no other effects.
Opponent uses one ready Crypt targeting us. All other players pass.
Return window requires voluntary pass, cast window requires passing on spell.
No counters, discounts, token triggers, other targets or further resources.
"""
import json

ids = {
    "Myr Retriever": "d07d3be3-f69d-4484-8467-cffd43871788",
    "Junk Diver": "08c595da-9305-42a9-b72f-5ccc546edc01",
    "Ashnod's Altar": "4d18bcba-a346-445e-a182-6cc30b7e066d",
    "Tormod's Crypt": "1573f7f9-672c-421a-b1ac-3d0d8aea59ca",
}


def run(window, reserve=1, *, pass_before_cast=False, sacrifice_diver=True):
    """One exchange. A requested return interruption needs an explicit pass."""
    if window not in ("control", "sacrifice", "return", "cast") or reserve < 0:
        raise ValueError("Invalid window or reserve")
    zones = {"Retriever": "B0", "Diver": "G0", "Crypt": "B0", "Altar": "B0"}
    mana = reserve
    trace = []

    def record(action):
        trace.append(dict(action=action, mana=mana, objects=zones.copy()))

    def move(card, source, dest):
        old = zones[card]
        assert old[0] == source
        zones[card] = dest + str(int(old[1:]) + 1)

    def grave():
        return [k for k in ("Diver", "Retriever") if zones[k].startswith("G")]

    def interrupt(point):
        if point != window:
            return
        move("Crypt", "B", "G")  # Opponent's graveyard, targeting active player.
        record("Crypt activated at " + point)
        for card in grave():
            move(card, "G", "E")
        record("Crypt resolved")

    def recover(body):
        nonlocal mana
        assert zones["Altar"] == "B0"
        move(body, "B", "G")
        mana += 2
        record(body + " sacrificed for mana")
        targets = [c for c in grave() if c != body]
        if not targets:
            record("Trigger removed without target")
            return "no return target"
        target, = targets
        identity = zones[target]
        record("Target " + target + "." + identity)
        if body == "Retriever":
            interrupt("sacrifice")
        if zones[target] != identity:
            return "illegal target"
        move(target, "G", "H")
        record(target + " returned, active player priority")
        if target == "Diver" and pass_before_cast and window == "return":
            interrupt("return")
        cost = {"Diver": 3, "Retriever": 2}[target]
        if mana < cost:
            return "short payment"
        move(target, "H", "S")
        mana -= cost
        record(target + " cast")
        if target == "Diver":
            interrupt("cast")
        move(target, "S", "B")
        record(target + " resolved")

    record("Main phase, empty stack")
    stop = recover("Retriever")
    if not stop:
        if sacrifice_diver:
            stop = recover("Diver")
        else:
            stop = "Diver preserved"
    if not stop:
        assert zones["Retriever"] == "B4" and zones["Diver"] == "G4"
        stop = "orientation restored"
    return dict(trace=trace, mana=mana, objects=zones, stop=stop)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    results = {w: run(w, pass_before_cast=w == "return")
               for w in ("control", "sacrifice", "return", "cast")}
    for key, stop, mana, retriever, diver, crypt in [
        ("control", "orientation restored", 0, "B4", "G4", "B0"),
        ("sacrifice", "illegal target", 3, "E2", "E1", "G1"),
        ("return", "no return target", 2, "E2", "G4", "G1"),
        ("cast", "no return target", 2, "E2", "G4", "G1"),
    ]:
        r = results[key]
        assert (r["stop"], r["mana"]) == (stop, mana)
        assert r["objects"] == dict(Retriever=retriever, Diver=diver, Crypt=crypt, Altar="B0")
    for key, zone, mana in [("sacrifice", "G0", 3), ("return", "H1", 3), ("cast", "S2", 0)]:
        event, = [e for e in results[key]["trace"] if e["action"] == "Crypt activated at " + key]
        assert (event["objects"]["Retriever"], event["objects"]["Diver"], event["mana"]) == ("G1", zone, mana)
    short = run("control", 0)
    assert (short["stop"], short["mana"], short["objects"]["Diver"]) == ("short payment", 2, "H1")
    assert run("control", 2)["mana"] == 1
    assert run("return", pass_before_cast=False) == results["control"]
    for key in ("return", "cast"):
        kept = run(key, pass_before_cast=True, sacrifice_diver=False)
        assert kept["mana"] == 0 and kept["objects"]["Diver"] == "B3"
        assert kept["objects"]["Retriever"] == "E2"
    print(json.dumps(results, indent=2))
