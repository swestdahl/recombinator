"""Offline research acceptance. Generated outputs are rebuilt only in scratch space."""

from collections import Counter
from pathlib import Path
import csv, gzip, hashlib, json, re, shutil, subprocess, sys, tempfile

root = Path(__file__).resolve().parents[1]
v = root / "research/v2"
gp = root / "research/gp-001"


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def phase(name):
    return read(v / f"pc-001-phase2-{name}.json")


def parts(name):
    for part in phase(name)["parts"]:
        p = v / part["path"]
        assert sha(p) == part["sha256"], p
        yield from read(p)


def original():
    for name, digest in [
        (
            "index.html",
            "b0528e89904504c6cc291f9fa7acd5ad089bd83755c451f5159f48cb82cd2897",
        ),
        (
            "deck-recombinator.html",
            "895c33f4bac5a8b98fe9499db05d7559466542728c28904c368be784258f569e",
        ),
    ]:
        p = root / name
        assert sha(p) == digest, p
        html = p.read_text()
        data = json.loads(
            re.search(r"<script[^>]+dataset[^>]*>(.*?)</script>", html, re.S)[1]
        )
        if name == "index.html":
            assert [
                len(data[k]) for k in ["architectures", "pairNotes", "commanders"]
            ] == [25, 168, 111]
            assert sum(len(d["tags"]) for d in data["commanders"]) == 292
        if shutil.which("node"):
            js = html.split("<script>")[-1].split("</script>")[0]
            subprocess.run(["node", "--check"], input=js, text=True, check=True)
            score = re.search(r"function score\(.*?\}", js)[0]
            subprocess.run(
                ["node", "-"],
                input=score
                + '\nfor (let j=0;j<3;j++) if(score({tags:[0,1].slice(0,j)},0,1)!==j) throw Error("score")',
                text=True,
                check=True,
            )
        else:
            print("SKIP JavaScript runtime for", name)
    for name, blob in [
        ("ontology-draft-01", "fa83fd2decddf6dd4f63322b168d53870c36ff96"),
        (
            "fi-001-rec-001-next-phase-plan-01",
            "5460bcd67c8ba68a34d4fa1ab7205447a61808c1",
        ),
    ]:
        b = (v / (name + ".md")).read_bytes()
        assert hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest() == blob


def stock():
    ids = {f"PC-001.{i:03}" for i in range(1, 179)}
    for name, h in [
        (
            "inventory-v1",
            "f73a17afec14dba32c9c959bf3c26f5d7c39a5aa556ca8f9dd753f1e006b56a2",
        ),
        (
            "resolutions-v2",
            "a2e78091f64b3ebe001859652745c6e1403ad9989697d8bfc960aea89fa4c3dc",
        ),
        (
            "source-manifest-v1",
            "38a6a82673e661b27aabe5fe8d64e888174a4845ef9d4f23db126435937f8678",
        ),
    ]:
        assert sha(v / f"pc-001-phase2-{name}.json") == h
    inv = list(parts("inventory-v1"))
    assert len(inv) == 178 and {x["deck_id"] for x in inv} == ids
    assert (
        Counter(x["publisher_status"] for x in inv) == phase("inventory-v1")["coverage"]
    )
    resolutions = list(parts("resolutions-v2"))
    assert Counter(x["status"] for x in resolutions) == phase("resolutions-v2")["sum"]
    comparisons = phase("publisher-comparisons-v3")["original_comparisons"]
    assert (
        len(comparisons) == 21
        and sum(x["status"].startswith("direct_publisher_match") for x in comparisons)
        == 12
    )
    assert {x["deck_id"] for x in comparisons if "gap" in x["status"]} == {
        x["deck_id"] for x in phase("exceptions-v3")["publisher"]
    }
    info = read(v / "pc-001-fp-evid-stock-v3-integrity.json")
    packed = v / "pc-001-fp-evid-stock-v3.json.gz"
    raw = gzip.decompress(packed.read_bytes())
    assert (
        sha(packed) == info["gzip_sha256"]
        and hashlib.sha256(raw).hexdigest() == info["raw_sha256"]
    )
    decks = json.loads(raw)["decks"]
    assert len(decks) == 178 and {d["id"] for d in decks} == ids
    fixtures = {x["deck_id"]: x["fixture"] for x in inv}
    for d in decks:
        assert all(
            fixtures[d["id"]][k] == d["fixture"][k]
            for k in ("path", "git_blob", "sha256")
        )
        assert all(
            type(x["quantity"]) == int and x["quantity"] > 0 for x in d["entries"]
        )
        assert sum(x["quantity"] for x in d["entries"]) == 100
    assert sum(len(d["entries"]) for d in decks) == 15007
    byid = {d["id"]: d for d in decks}
    assert Counter(
        x["quantity_delta"] for x in byid["PC-001.014"]["stock_overlay"]
    ) == {-1: 6, 1: 6}
    assert byid["PC-001.016"]["stock_overlay"] == [
        dict(name="Wastes", quantity_delta=1)
    ]
    assert (
        sum(
            x["quantity"]
            for x in byid["PC-001.168"]["entries"]
            if x["name"] == "Mossfire Valley"
        )
        == 2
    )
    assert (
        sum(
            x["quantity"]
            for x in byid["PC-001.015"]["entries"]
            if x["name"] == "Mountain"
        )
        == 22
    )
    ledger = read(v / "pc-001-closure/closing-ledger-v1.json")
    assert (
        ledger["distinct_finding_ids"] == 718
        and ledger["substantive_audits_remaining"] == 170
    )
    for a in ledger["phase2"]["audits"].values():
        assert sha(root / a["audit"]) == a["audit_sha256"]
    for i, count in enumerate((19, 40, 59, 79), 1):
        d = phase(("commander-masters" if i < 3 else "engine") + f"-supplement-v{i}")
        assert len(d["findings"]) == count
        if i > 1:
            prior = d["previous_supplement"]
            assert sha(root / prior["path"]) == prior["sha256"]
    pro = read(v / "br-001c/provisional.json")
    assert len(pro) == 4 and all(
        x["id"].startswith("PC-001-P.") and x["id"] not in ids for x in pro
    )
    assert [sum(e[0] for e in d["entries"]) for d in pro] == [100, 100, 101, 100]
    print("Stock 178 x 100, provisional 4 separately")


def checkpoint():
    cases = read(gp / "checkpoint-2026-12-25.json")["results"]
    assert len({(r["charge"], r["reserve"]) for r in cases}) == len(cases) == 9
    for r in cases:
        charge, mana = r["charge"], r["reserve"]
        trace = []
        for i in range(12):
            mana += 2
            cost = 2 + i % 2
            if mana < cost:
                break
            mana -= cost
            charge += 1
            if charge == 3:
                charge = 0
                mana += 2
            trace.append(mana)
        assert [mana, charge, trace, len(trace)] == [
            r[k] for k in ("m", "c", "trace", "completed")
        ]


def run(directory, *args):
    subprocess.run([sys.executable, "-B", *args], cwd=directory, check=True)


def replay(tmp):
    br = tmp / "v2"
    shutil.copytree(v, br)
    for tool in ("br-001.py", "br-001-pairs.py"):
        run(br, tool)
    for p in v.glob("br-001*.csv"):
        assert p.read_bytes() == (br / p.name).read_bytes()
    for folder, tool in [
        ("br-001b", "build.py"),
        ("br-001c", "harden.py"),
        ("br-002", "build.py"),
    ]:
        run(br / folder, tool, "--check")
        run(br / folder, "-m", "unittest")
    price = tmp / "price"
    shutil.copytree(gp / "price-001", price)
    for p in gp.glob("*.json"):
        shutil.copy(p, price)
    run(price, "replay.py")
    run(price, "sensitivity.py")
    assert read(price / "sensitivity.json") == read(gp / "price-001/sensitivity.json")
    run(
        price,
        "-m",
        "unittest",
        *[
            "checks.Checks.test_" + n
            for n in ("missing", "specific", "totals", "wipe", "members", "exports")
        ],
    )
    print("SKIP original AAA PDF check unless supplied separately")


def formats():
    counts = Counter()
    for p in (root / "research").rglob("*"):
        if not p.is_file():
            continue
        if p.suffix == ".json":
            read(p)
        elif p.suffix == ".jsonl":
            for line in p.open():
                json.loads(line)
        elif p.suffix == ".csv":
            with p.open(newline="") as f:
                rows = csv.reader(f, strict=True)
                width = len(next(rows))
                assert all(len(r) == width for r in rows), p
        elif p.suffix == ".py":
            compile(p.read_bytes(), str(p), "exec")
        else:
            continue
        counts[p.suffix] += 1
    print(counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions")
    import acceptance_checks
    acceptance_checks.verify()
    for script in ("crypt_windows.py", "../qs-001/test_omega.py"):
        subprocess.run([sys.executable, "-B", gp / script], check=True, stdout=subprocess.DEVNULL)
    for script in ("macabre-control.js", "selective-exile-control.js"):
        subprocess.run(["node", gp / script], check=True, stdout=subprocess.DEVNULL)
    original()
    formats()
    stock()
    checkpoint()
    with tempfile.TemporaryDirectory() as d:
        replay(Path(d))
    print("Offline checks passed")
