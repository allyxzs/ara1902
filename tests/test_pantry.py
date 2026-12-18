import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from pantry_keeper.core import check_pantry, demo_request
from pantry_keeper.grafico import grafico_svg
from pantry_keeper.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestPantry(unittest.TestCase):
    def test_demo_flags(self):
        res = check_pantry(demo_request())
        self.assertEqual(res["total_items"], 10)
        self.assertEqual(res["expired"], 1)          # yogurt 2026-12-15
        self.assertEqual(res["expiring"], 3)         # milk 2d, pasta 6d, coffee 7d
        self.assertEqual(res["low"], 3)              # beans, flour, canned tomato
        self.assertEqual(res["items"][0]["name"], "yogurt")  # most urgent first
        # at risk: yogurt 12 + milk 11 + pasta 14 + coffee 20
        self.assertEqual(res["value_at_risk"], 57.0)

    def test_shopping_deficits(self):
        res = check_pantry(demo_request())
        shop = {s["name"]: s for s in res["shopping"]}
        self.assertEqual(shop["beans"]["buy_qty"], 1)
        self.assertEqual(shop["flour"]["buy_qty"], 200)
        self.assertEqual(shop["canned tomato"]["buy_qty"], 1)
        self.assertEqual(shop["yogurt"]["buy_qty"], 2)   # expired: replace at min
        self.assertEqual(shop["yogurt"]["reason"], "expired")
        self.assertNotIn("rice", shop)

    def test_boundary_and_no_date(self):
        res = check_pantry({"today": "2026-12-18", "items": [
            {"name": "a", "qty": 1, "min_qty": 1, "expires": "2026-12-25"},
            {"name": "b", "qty": 1, "min_qty": 1, "expires": "2026-12-26"},
            {"name": "c", "qty": 1, "min_qty": 1},
        ]})
        by = {i["name"]: i for i in res["items"]}
        self.assertEqual(by["a"]["status"], "expiring")  # exactly 7 days
        self.assertEqual(by["b"]["status"], "ok")
        self.assertIsNone(by["c"]["days_to_expiry"])

    def test_errors(self):
        with self.assertRaises(ValueError):
            check_pantry({"items": []})
        with self.assertRaises(ValueError):
            check_pantry({"today": "18/12/2026", "items": [{"name": "x", "qty": 1}]})
        with self.assertRaises(ValueError):
            check_pantry({"items": [{"name": "x", "qty": -1}]})

    def test_example_matches_demo_and_grafico(self):
        with open(os.path.join(ROOT, "exemplo", "despensa.json"), encoding="utf-8") as fh:
            self.assertEqual(check_pantry(json.load(fh)), check_pantry(demo_request()))
        res = check_pantry(demo_request())
        self.assertEqual(grafico_svg(res), grafico_svg(res))


class TestTrilingual(unittest.TestCase):
    def test_selector_and_storage(self):
        for frag in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "ara1902-lang", '"en":{', '"pt":{', '"es":{']:
            self.assertIn(frag, PAGE)

    def test_keys_in_all_languages(self):
        seg = PAGE.split("const I18N=")[1].split(";\nlet lang")[0]
        for key in ['title', 'subtitle', 'hero', 'shopping', 'expired', 'expiring', 'ok', 'low', 'items', 'expiringcount', 'lowcount', 'atrisk', 'days', 'buy', 'value', 'tryit', 'tryhint', 'run', 'err', 'limits']:
            self.assertEqual(seg.count('"' + key + '":'), 3, key)

    def test_readmes_linked(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(link, txt, f + " missing " + link)


if __name__ == "__main__":
    unittest.main()
