"""Run python3 -B research/qs-001/coverage.py PATH_TO_QS_DATA_002_SNAPSHOT.

Fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196, research/qs-data-002/snapshot.
Rows include all editions. Hits count historical IDs with exactly one unambiguous
paper observation. Neither stock membership nor Dilemma qualification is inferred.
"""
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from uuid import UUID

PINS = {
    "index/precons": "11fdaba47ac11bd5551cd96ea1771b18dd2bc150b839b115c00c537314fe8fdb",
    "generators/all": "deb9022d0bca8143e77e95730bc0680fe73b0cc5ff1e0cf95344fe30e6c4d231",
    "generators/black": "907bfb5a632ad59c4de0814fd2cb57309e7bdccba702912d1eb4430300d0aae7",
}


def partition(index, stock):
    observations = defaultdict(list)
    unique, tied, missing = {}, [], []
    assert len({d["file"] for d in index}) == len(index)
    for d in index:
        if d["type"] != "Commander Deck":
            continue
        links = d["pc"] or []
        for link in links:
            assert link["id"] in stock
            observations[link["id"]].append((d["file"], len(links)))
    for key in sorted(stock):
        refs = observations[key]
        if len(refs) == 1 and refs[0][1] == 1:
            unique[refs[0][0]] = key
        elif any(size == 1 for _, size in refs):
            tied.append(key)
        else:
            missing.append(key)
    return unique, tied, missing


def audit(root):
    def rows(name):
        data = (root / (name + ".jsonl")).read_bytes()
        assert hashlib.sha256(data).hexdigest() == PINS[name], name
        return list(map(json.loads, data.splitlines()))

    index, candidates, black = map(rows, ("index/precons", "generators/all", "generators/black"))
    stock_path = Path(__file__).resolve().parents[1] / "v2/pc-001-fp-evid-stock-v3.json.gz"
    with gzip.open(stock_path) as f:
        stock = [d["id"] for d in json.load(f)["decks"]]
    assert len(stock) == len(set(stock)) == 178
    links, ties, missing = partition(index, stock)
    assert (len(index), len(links), len(ties), len(missing)) == (208, 166, 8, 4)
    quantities = {}
    for d in index:
        key = d["file"]
        deck = json.loads((root / "precons" / (key + ".jsonl")).read_bytes())
        assert deck["file"] == key and deck["type"] == d["type"]
        assert sorted({c for r in deck["commander"] for c in r["colorIdentity"]}) == d["colors"]
        counts = Counter()
        for card in deck["commander"] + deck["mainBoard"]:
            counts[card["oracle_id"]] += card["count"]
        assert sum(counts.values()) == d["total"] == 100
        quantities[key] = counts
    assert len({(k, o) for k, o, _ in candidates}) == len(candidates)
    for key, oid, qty in candidates:
        assert str(UUID(oid)) == oid and type(qty) is int and qty > 0
        assert quantities[key][oid] == qty
    inclusive = {d["file"] for d in index if "B" in d["colors"]}
    assert Counter(map(tuple, black)) == Counter(tuple(r) for r in candidates if r[0] in inclusive)

    def summarize(data, expected):
        hits = sorted({links[k] for k, _, _ in data if k in links})
        ids = {o for _, o, _ in data}
        assert (len(data), len(ids), len(hits)) == expected
        return dict(rows=len(data), candidate_ids=len(ids), unique_link_hits=hits)

    return dict(observations=len(index), unique_links=len(links), edition_ties=ties,
                no_single_link=missing, all=summarize(candidates, (83, 46, 59)),
                black=summarize(black, (40, 24, 29)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    # A multi-link observation must disqualify even a separate singleton link.
    sample = [dict(file=k, type="Commander Deck", pc=[dict(id=i) for i in ids])
              for k, ids in enumerate(["a", "ab", "c"])]
    sample.append(dict(file=3, type="MTGO Commander Deck", pc=[dict(id="c")]))
    assert partition(sample, "abc") == ({2: "c"}, ["a"], ["b"])
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
