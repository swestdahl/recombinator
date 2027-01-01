"""Replay edition membership before checking both printing sides."""
import json
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def resolve(e, card, rows):
    a, b = sorted(rows, key=lambda p: p["side"])
    assert (a["side"], b["side"]) == ("a", "b")
    assert a["uuid"] == e["uuid"] != b["uuid"]
    assert e["count"] == 1 and card["oracle_id"] == e["oracle_id"]
    for p in (a, b):
        assert all(p[k] == e[k] for k in ("oracle_id", "printing", "number", "name"))
        assert p["set"] == e["setCode"] and p["layout"] == a["layout"]
        assert p["status"] == a["status"]
    names = [a["faceName"], b["faceName"]]
    assert " // ".join(names) == e["name"]
    if a["layout"] == "adventure":
        assert a["otherFaceIds"] == b["uuid"] and b["otherFaceIds"] == a["uuid"]
        assert card["layout"] == "adventure" and card["name"] == e["name"]
        assert names == [f["name"] for f in card["card_faces"]]
    else:
        assert a["layout"] == "reversible_card" and names == [card["name"]]*2
    return [e["oracle_id"], e["printing"], e["number"], a["uuid"], b["uuid"],
            a["layout"], a["status"], names]


def run(root):
    data = subprocess.check_output([sys.executable, "-B", here/"edition_pairs.py", root])
    results = {}
    for deck, entries in json.loads(data)["face_evidence"].items():
        results[deck] = []
        for e in entries:
            oid = e["oracle_id"]
            with (root/"cards"/(oid[:2]+".jsonl")).open() as f:
                card, = [c for c in map(json.loads, f) if c["oracle_id"] == oid]
            with (root/"printings"/(oid[:3]+".jsonl")).open() as f:
                rows = [p for p in map(json.loads, f) if p["printing"] == e["printing"]]
            results[deck].append(resolve(e, card, rows))
            for field in ("uuid", "number", "printing", "oracle_id"):
                try:
                    resolve({**e, field: "invalid"}, card, rows)
                except AssertionError:
                    continue
                raise AssertionError(field)
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    result = run(Path(sys.argv[1]))
    assert result == json.loads((here/"faces.json").read_text())
    print(json.dumps(result))
