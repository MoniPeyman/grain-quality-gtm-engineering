import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from score import account_priority, next_step, rank_segments, segment_score  # noqa: E402

CASE = json.loads((ROOT / "data" / "case.json").read_text())


class ScoreTests(unittest.TestCase):
    def test_score_range(self):
        w = CASE["weights"]
        self.assertEqual(segment_score(dict.fromkeys(w, 1), w), 0)
        self.assertEqual(segment_score(dict.fromkeys(w, 5), w), 100)

    def test_zero_weights_rejected(self):
        with self.assertRaises(ValueError):
            segment_score(dict.fromkeys(CASE["weights"], 3), dict.fromkeys(CASE["weights"], 0))

    def test_top_segment(self):
        self.assertEqual(rank_segments(CASE)[0][0], "Co-working operators")

    def test_no_signal_is_held(self):
        a = {"signal_strength": 0, "contact_known": True, "sites": 3}
        self.assertTrue(next_step(a).startswith("Hold"))

    def test_site_count_is_capped(self):
        base = {"signal_strength": 1, "contact_known": False}
        self.assertEqual(account_priority({**base, "sites": 10}), account_priority({**base, "sites": 500}))

    def test_demo_uses_same_data(self):
        html = (ROOT / "demo" / "index.html").read_text()
        embedded = re.search(r'<script type="application/json" id="case">(.*?)</script>', html, re.S).group(1)
        self.assertEqual(json.loads(embedded), CASE)


if __name__ == "__main__":
    unittest.main()
