import json
from pathlib import Path
import unittest

import neighborhood as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["loss"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_corner_and_missing(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["cells"][0]["rate"], 0.75)
        self.assertEqual(r["cells"][4]["support"], 5)
        self.assertEqual(r["actual_loss_ha"], 0.36)


if __name__ == "__main__":
    unittest.main()
