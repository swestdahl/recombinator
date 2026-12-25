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


def run(window, reserve=1):
    grave = ["Diver.G0"]
    exile, trace = [], []
    mana = reserve

    def interrupt(point):
        if point == window:
            exile.extend(grave)
            grave.clear()
            trace.append([point, "Crypt sacrificed; exile", exile.copy()])

    # Altar mana resolves before priority. Sole target is the other card.
    grave.append("Retriever.G1")
    mana += 2
    trace.append(["Retriever.B0 dies", mana, "target Diver.G0"])
    interrupt("sacrifice")
    if "Diver.G0" not in grave:
        return dict(trace=trace, mana=mana, exile=exile, stop="illegal target")
    grave.remove("Diver.G0")
    trace.append(["Diver.H1"])
    interrupt("return")
    if mana < 3:
        return dict(trace=trace, mana=mana, exile=exile, stop="short payment")
    mana -= 3
    trace.append(["Diver.S2", mana])
    interrupt("cast")
    trace.append(["Diver.B3 resolves"])
    # Probe the next activation only. With no legal target the trigger is removed.
    mana += 2
    grave.append("Diver.G4")
    if "Retriever.G1" not in grave:
        return dict(trace=trace, mana=mana, exile=exile, stop="no return target")
    grave.remove("Retriever.G1")
    assert mana >= 2
    trace.append(["Retriever.H2", "Retriever.S3", "Retriever.B4"])
    return dict(trace=trace, mana=mana-2, grave=grave, stop="orientation restored")


if __name__ == "__main__":
    results = {w: run(w) for w in ("control", "sacrifice", "return", "cast")}
    assert [(r["stop"], r["mana"]) for r in results.values()] == [
        ("orientation restored", 0), ("illegal target", 3),
        ("no return target", 2), ("no return target", 2)]
    assert run("control", 0)["stop"] == "short payment"
    print(json.dumps(results, indent=2))
