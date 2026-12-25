"""Candidate coverage audit, not a card-level stock or Dilemma verdict.
Run python3 research/qs-001/coverage.py PATH_TO_QS_DATA_002_SNAPSHOT
Use mtg-fingerprint e3c6891a251d6ede95608f2a00171efa3f2ea196,
research/qs-data-002/snapshot. Keep all edition ties out of unique counts.
Black refers to deck color identity. No name-only joins or zero imputation.
"""
import json
import sys
from collections import Counter
from pathlib import Path
from uuid import UUID


def rows(path):
    with (Path(sys.argv[1]) / (path + ".jsonl")).open(encoding="utf8") as f:
        return [json.loads(line) for line in f]


index = rows("index/precons")
decks = {d["file"]: d for d in index}
assert len(index) == len(decks) == 208
all_rows = rows("generators/all")
black = rows("generators/black")
assert Counter(map(tuple, black)) == Counter(
    tuple(r) for r in all_rows if "B" in decks[r[0]]["colors"])
for key, oid, qty in all_rows:
    assert str(UUID(oid)) == oid and qty > 0 and key in decks

stock = {f"PC-001.{i:03}" for i in range(1, 179)}
links = {}
for key, d in decks.items():
    if d["type"] == "Commander Deck" and len(d["pc"] or []) == 1:
        links[key] = d["pc"][0]["id"]
assert set(links.values()) <= stock
counts = Counter(links.values())
unique = {k for k, v in links.items() if counts[v] == 1}


def summarize(data):
    hits = {k for k, _, _ in data if k in unique}
    return dict(rows=len(data), candidate_ids=len({r[1] for r in data}),
                unique_link_hits=sorted(links[k] for k in hits))


report = dict(unique_links=len(unique), edition_ties=sorted(
    k for k in counts if counts[k] > 1),
    no_single_link=sorted(stock - set(counts)),
    all=summarize(all_rows), black=summarize(black))
print(json.dumps(report, indent=2))
