"""python3 -B research/qs-001/edition_pairs.py SNAPSHOT
REC a40c0472b6c995ffb9329147210b6ebb76970694, FP e3c6891a251d6ede95608f2a00171efa3f2ea196
research/qs-data-002/snapshot. PR #8 e2fd9ab9574c5fd990a12ca9f0ea44163abd28dc:
retain ambiguous links. Compare inventory counts without selecting an edition.
Next verify specific printings and modes. No inference of Dilemma eligibility.
"""
import gzip
import hashlib
import json
import sys
if not __debug__:
    raise RuntimeError("Assertions required")
from collections import Counter
from pathlib import Path
from coverage import partition, PINS

root = Path(sys.argv[1])

def checked(p, digest):
    data = p.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    return data

stock = Path(__file__).resolve().parents[1] / "v2/pc-001-fp-evid-stock-v3.json.gz"
decks = json.loads(gzip.decompress(checked(stock, "8455c156febaa5504ab883cc63601bab7b8ab3de811f49c529b5ed4569ad2321")))["decks"]
index, rows, black = [list(map(json.loads, checked(root / (k+".jsonl"), PINS[k]).splitlines()))
                      for k in ("index/precons","generators/all","generators/black")]
sums = json.loads(checked(root/"precons/checksums.json", "4ff2abe8dc4be44301849415225d15009e7d4a8af0cd95097a3156162ea51909"))
pool = {}
for d in decks:
    c = Counter()
    for e in d["entries"]:
        c[e["name"]] += e["quantity"]
    assert sum(c.values()) == 100
    pool[d["id"]] = c
links, tied, missing = partition(index, pool)
assert (len(pool),len(links),len(tied),len(missing)) == (178,166,8,4)
fake = [{"type":"Commander Deck","file":str(i),"pc":[{"id":x} for x in ids]}
        for i,ids in enumerate(["A","AB"])]
assert partition(fake,["A","B"]) == ({},["A"],["B"])
pairs = {}
faces = {}
for d in index:
    key = d["file"]
    refs = [r["id"] for r in d["pc"] or []]
    face = key in ("OddsAndEnds_SLD","RainingCatsAndDogs_SLD")
    if not (face or set(refs).intersection(tied) or key.endswith("_FIC")):
        continue
    file = key+".jsonl"
    deck = json.loads(checked(root/"precons"/file, sums[file][1]))
    assert deck["file"] == key and deck["type"] == "Commander Deck"
    cards = deck["commander"] + deck["mainBoard"]
    names, ids = Counter(), Counter()
    for r in cards:
        names[r["name"]] += r["count"]
        ids[r["oracle_id"]] += r["count"]
    assert sum(names.values()) == 100
    if face:
        label = links[key]
        faces[label] = [dict(r) for r in cards if r["name"] not in pool[label]]
        projected = names.copy()
        for r in faces[label]:
            left, right = r["name"].split(" // ")
            assert left == right or (left,right) == ("Virtue of Persistence","Locthwain Scorn")
            projected[left] += projected.pop(r["name"])
        assert projected == pool[label]
        continue
    match, = [i for i,c in pool.items() if c == names]
    assert match in tied + missing and (not refs or match in refs)
    hits = sorted((o,q) for k,o,q in rows if k == key)
    assert all(ids[o] == q for o,q in hits)
    assert ((key in {k for k,o,q in black}) == (bool(hits) and "B" in d["colors"]))
    pairs.setdefault(match,[]).append((key, ids, hits, d["colors"]))
assert set(pairs) == set(tied + missing)
out = {}
for k, pair in pairs.items():
    a,b = pair
    assert a[1:] == b[1:]
    out[k] = dict(files=[a[0],b[0]], candidates=a[2], colors=a[3])
expected = {"PC-001.035":1,"PC-001.036":2}
observed = {k:len(v["candidates"]) for k,v in out.items() if v["candidates"]}
assert observed == expected
assert {k:len(v) for k,v in faces.items()} == {"PC-001.165":1,"PC-001.166":5}
print(json.dumps(dict(expected=expected,observed=observed,pairs=out,face_evidence=faces),sort_keys=True))
