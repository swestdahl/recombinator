"""One object per source. Each call represents a separate proposed stack occurrence."""
import json
from deck_validate import HERE, cards, charms

kinds = {"Phoenix Down": ("consumable", 2), "SOLDIER Military Program": ("persistent", 2),
         "Umaro, Raging Yeti": ("random", 3), "Gala Greeters": ("history", 3),
         "Seven of Nine": ("listener", 0), "Lwaxana Troi, Charming Guest": ("target", 0)}
kinds.update({name: ("spell", 3) for name in charms})


def event(state, name, turn, modes, commander=False, copied=False):
    kind, count = kinds[name]
    if copied or not modes or len(set(modes)) != len(modes):
        return 0
    if any(m not in range(1, count+1) for m in modes):
        return 0
    if len(modes) > 1 and not (kind == "persistent" and commander):
        return 0
    if kind == "random":
        return None  # unresolved player attribution
    if kind in ("history", "consumable"):
        key = (name, turn if kind == "history" else None)
        if key in state and (kind == "consumable" or state[key].intersection(modes)):
            return 0
        state.setdefault(key, set()).update(modes)
    return 1


if __name__ == "__main__":
    f = json.loads((HERE/"modes.json").read_text())
    assert all(cards()[n][0] == oid for n,oid in f["extra"].items())
    state = {}
    observed = []
    for *args, expected in f["cases"]:
        result = event(state, *args)
        assert result == expected, args
        observed.append(result)
    print(json.dumps(observed))
