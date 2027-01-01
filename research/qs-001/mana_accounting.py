"""Unit-level mana for ordinary colored and generic costs only."""
import re
from typing import NamedTuple


class Unit(NamedTuple):
    color: str
    only: str = ""
    retained: bool = False


def boundary(pool, omnath):
    return [Unit("B", u.only, True) for u in pool] if omnath else []


def payment(pool, cost, purpose, orrery=False):
    parts = re.findall(r"\{([WUBRG]|[0-9]+)\}", cost)
    if not parts or cost != "".join("{"+p+"}" for p in parts):
        raise ValueError(cost)
    needs = [p for p in parts if not p.isdigit()]
    needs += ["*"]*sum(int(p) for p in parts if p.isdigit())
    left = list(pool)
    for p in needs:
        i = next((i for i,u in enumerate(left) if u.only in ("", purpose)
                  and (p == "*" or orrery or u.color == p)), None)
        if i is None:
            return None
        left.pop(i)
    return left


def refresh(tapped, window, permanent):
    if window == "opponent":
        return set() if permanent == "Seedborn Muse" else tapped - {
            "Bender's Waterskin", "Victory Chimes"}
    if window == "hit" and permanent == "Nature's Will":
        return tapped - (set("WUBRG") | {"Command Tower"})
    if window == "own":
        return set()
    return tapped.copy()


if __name__ == "__main__":
    bank = boundary([Unit("U", "artifact"), Unit("G")], True)
    assert bank == [Unit("B", "artifact", True), Unit("B", "", True)]
    assert not boundary(bank, False)
    assert payment(bank, "{U}", "instant") is None
    assert payment(bank, "{U}{G}", "instant", True) is None
    assert payment(bank, "{U}{G}", "artifact", True) == []
    assert refresh({"W","Victory Chimes"}, "opponent", "") == {"W"}
    assert refresh({"W","Victory Chimes"}, "hit", "Nature's Will") == {"Victory Chimes"}
    assert not refresh({"W"}, "opponent", "Seedborn Muse")
    print("8 mana controls passed")
