import csv
import unittest

import check


class ContractTests(unittest.TestCase):
    def setUp(self):
        with (check.ROOT / "candidates.csv").open(encoding="utf-8-sig") as stream:
            self.rows = list(csv.DictReader(stream))

    def test_revision_set(self):
        self.assertEqual(set(check.pins(self.rows)), check.REPOS)

    def test_missing_or_duplicate(self):
        for rows in (self.rows[1:], self.rows + self.rows[:1]):
            with self.assertRaises(ValueError):
                check.pins(rows)

    def test_no_branch_references(self):
        self.rows[0]["Head"] = "main"
        with self.assertRaises(ValueError):
            check.pins(self.rows)

    def test_peer_message(self):
        path = "CanvasShortcutHook.Policy.cs"
        check.check("hopper-format", path, check.DRAWING.encode())
        with self.assertRaisesRegex(ValueError, "missing"):
            check.check("hopper-format", path, check.DRAWING.replace("v1", "v2").encode())

    def test_changed_hook(self):
        with self.assertRaisesRegex(ValueError, "differs"):
            check.check("hoppergroup", "CanvasShortcutHook.cs", check.KEY.encode())

    def test_both_sides_of_each_optional_signal(self):
        for signal, peers in (
            (check.TRANSACTION, {"HopperWire", "hoppercode"}),
            (check.LAYOUT_IDS, {"hopper-format", "hoppergroup"}),
        ):
            found = set()
            for name, paths in check.FILES.items():
                for path, values in paths.items():
                    if signal in values:
                        found.add(name)
                        with self.assertRaisesRegex(ValueError, "missing"):
                            check.check(name, path, " ".join(v for v in values if v != signal).encode())
            self.assertEqual(found, peers)
