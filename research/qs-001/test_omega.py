import json
import unittest
from deck_validate import HERE, control, challenger, validate, charms
from mana_accounting import Unit, payment, boundary, refresh
from modal_eligibility import event
from omega_compare import db, experiment, trial
from cut_ledger import ledger


class Controls(unittest.TestCase):
    def test_decks(self):
        for label, deck in [("v0.5", control), ("v0.6b", challenger)]:
            lines = (HERE / ("Omega-"+label+".txt")).read_text().splitlines()
            self.assertEqual([line[2:] for line in lines if line.startswith("1 ")], deck)
        self.assertEqual([validate(d, db)["omnath_reveals_in_99"]
                          for d in (control, challenger)], [21, 20])
        for bad in [control[:-1], control[:-1]+[control[1]], control[:1]+["Seedborn Muse"]+control[2:]]:
            with self.assertRaises(AssertionError):
                validate(bad, db)
        for pos, value in [(1, "banned"), (2, ["invalid"])]:
            changed = db[control[1]].copy()
            changed[pos] = value
            with self.assertRaises(AssertionError):
                validate(control, {**db, control[1]: changed})

    def test_basics_fail_double_green(self):
        for name in ["Seedborn Muse", "Nature's Will"]:
            self.assertIsNone(payment(list(map(Unit, "WUBRG")), db[name][4], "setup"))

    def test_restrictions(self):
        bank = boundary([Unit("R", "artifact")], True)
        self.assertIsNone(payment(bank, "{B}", "instant", True))
        self.assertEqual(payment(bank, "{G}", "artifact", True), [])
        self.assertEqual(bank, [Unit("B", "artifact", True)])
        self.assertEqual(refresh({"Command Tower", "Victory Chimes"}, "hit", "Nature's Will"),
                         {"Victory Chimes"})
        with self.assertRaises(ValueError):
            payment(bank, "{X}", "instant")

    def test_events(self):
        history = {}
        for *args, expected in json.loads((HERE/"modes.json").read_text())["cases"]:
            self.assertEqual(event(history, *args), expected)
        self.assertEqual(event({}, "Gala Greeters", 1, [2]), 1)
        self.assertEqual(event({}, "Phoenix Down", 1, [3]), 0)

    def test_removal(self):
        self.assertEqual(trial("Seedborn Muse", charms[:3], "removed")[:2], [0, 5])
        self.assertEqual(trial("Seedborn Muse", charms[:3], "normal")[:2], [3, 5])

    def test_replay(self):
        actual = experiment()
        self.assertEqual(actual, json.loads((HERE/"results.json").read_text()))
        self.assertEqual(list(ledger(actual)), json.loads((HERE/"ledger.json").read_text()))


if __name__ == "__main__":
    unittest.main()
