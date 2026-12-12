import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from ats_score import bar, score  # noqa: E402

ALL_PASS = {"single_column": True, "standard_headings": True, "contact_details": True, "page_limit": True}
NO_CONTACT = dict(ALL_PASS, contact_details=False)


def rows(must_yes, must_no, nice_yes, nice_no):
    out = []
    out += [{"requirement": f"m{i}", "must": True, "covered": "yes"} for i in range(must_yes)]
    out += [{"requirement": f"mn{i}", "must": True, "covered": "no"} for i in range(must_no)]
    out += [{"requirement": f"n{i}", "must": False, "covered": "yes"} for i in range(nice_yes)]
    out += [{"requirement": f"nn{i}", "must": False, "covered": "no"} for i in range(nice_no)]
    return out


class ScoreTests(unittest.TestCase):
    def test_all_must_most_nice_missing_contact(self):
        # 8/8 must, 5/6 nice, contact details missing: 70 + 16.67 + 0 = 86.67 -> 87
        s = score({"rows": rows(8, 0, 5, 1), "format_checks": NO_CONTACT})
        self.assertEqual(s.total, 87)
        self.assertEqual(s.failed_checks, ["contact_details"])

    def test_half_point_rounds_up(self):
        # 9/12 must, 0/6 nice: 52.5 -> 53
        s = score({"rows": rows(9, 3, 0, 6), "format_checks": NO_CONTACT})
        self.assertEqual(s.total, 53)

    def test_partial_coverage(self):
        # 5/9 must, 1/5 nice: 38.89 + 4 = 42.89 -> 43
        s = score({"rows": rows(5, 4, 1, 4), "format_checks": NO_CONTACT})
        self.assertEqual(s.total, 43)

    def test_no_nice_to_haves_gives_must_90_points(self):
        s = score({"rows": rows(3, 1, 0, 0), "format_checks": ALL_PASS})
        self.assertEqual(s.total, 78)  # 90 * 3/4 = 67.5 + 10 = 77.5 -> 78

    def test_only_yes_counts(self):
        table = {"rows": [
            {"requirement": "a", "must": True, "covered": "yes"},
            {"requirement": "b", "must": True, "covered": "listed"},
            {"requirement": "c", "must": True, "covered": "swap"},
            {"requirement": "d", "must": True, "covered": "yes (via experience)"},
        ], "format_checks": ALL_PASS}
        s = score(table)
        self.assertEqual(s.must_evidenced, 2)

    def test_thin_jd_has_no_score(self):
        s = score({"rows": rows(1, 1, 0, 0), "format_checks": ALL_PASS})
        self.assertIsNone(s.total)
        self.assertEqual(s.note, "JD too thin to score")

    def test_bad_covered_value_raises(self):
        with self.assertRaises(ValueError):
            score({"rows": [{"requirement": "x", "must": True, "covered": "maybe"}] * 3})

    def test_bar(self):
        self.assertEqual(bar(87), "█████████░")
        self.assertEqual(bar(43), "████░░░░░░")
        self.assertEqual(bar(None), "")

    def test_cli(self):
        table = {"rows": rows(8, 0, 5, 1), "format_checks": NO_CONTACT}
        out = subprocess.run([sys.executable, str(ROOT / "tools" / "ats_score.py"), "--json"],
                             input=json.dumps(table), capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(out.stdout)["total"], 87)


if __name__ == "__main__":
    unittest.main()
