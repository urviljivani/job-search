#!/usr/bin/env python3
"""Compute the agent's ATS score from a keyword coverage table.

The score is transparent on purpose: no applicant tracking system publishes a
single universal score, so this measures what keyword screens look for.

    70 x (must-have rows evidenced / must-have rows)
  + 20 x (nice-to-have rows evidenced / nice-to-have rows)
  + 10 if every format check passes

If the JD has no nice-to-haves, must-haves carry 90 points. If the JD yields
fewer than MIN_ROWS requirement rows, there is no basis for a score.

Input (JSON file or stdin):
{
  "rows": [
    {"requirement": "C++", "must": true,  "covered": "yes", "source": "E01-F3"},
    {"requirement": "Go",  "must": false, "covered": "no"}
  ],
  "format_checks": {"single_column": true, "standard_headings": true,
                    "contact_details": false, "page_limit": true}
}

Only "yes" counts as evidenced. "listed" (skills list only), "swap" (evidence
exists in a fact not used on this resume) and "no" do not.

Usage:
  python tools/ats_score.py coverage.json
  python tools/ats_score.py coverage.json --json
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass

MIN_ROWS = 3
COVERED_VALUES = {"yes", "listed", "swap", "no"}


@dataclass
class Score:
    total: int | None
    must_evidenced: int
    must_total: int
    nice_evidenced: int
    nice_total: int
    must_points: float
    nice_points: float
    format_points: int
    failed_checks: list[str]
    note: str = ""


def _covered(row: dict) -> str:
    value = str(row.get("covered", "no")).strip().lower()
    # Accept "yes (some note)" style values from review tables.
    head = value.split()[0].strip("(),:;") if value else "no"
    if head not in COVERED_VALUES:
        raise ValueError(f"row {row.get('requirement')!r}: covered must be one of {sorted(COVERED_VALUES)}, got {value!r}")
    return head


def score(table: dict) -> Score:
    rows = table.get("rows", [])
    checks = table.get("format_checks", {})
    must = [r for r in rows if r.get("must")]
    nice = [r for r in rows if not r.get("must")]
    must_yes = sum(1 for r in must if _covered(r) == "yes")
    nice_yes = sum(1 for r in nice if _covered(r) == "yes")
    failed = sorted(name for name, ok in checks.items() if not ok)
    format_points = 10 if checks and not failed else 0

    if len(rows) < MIN_ROWS or not must:
        return Score(None, must_yes, len(must), nice_yes, len(nice), 0.0, 0.0,
                     format_points, failed, note="JD too thin to score")

    if nice:
        must_points = 70 * must_yes / len(must)
        nice_points = 20 * nice_yes / len(nice)
    else:
        must_points = 90 * must_yes / len(must)
        nice_points = 0.0

    raw = must_points + nice_points + format_points
    total = int(raw + 0.5)  # round half up, matching the tracker
    return Score(total, must_yes, len(must), nice_yes, len(nice),
                 round(must_points, 1), round(nice_points, 1), format_points, failed)


def bar(total: int | None) -> str:
    """The tracker's 10-block bar, for terminal output."""
    if total is None:
        return ""
    filled = int(total / 10 + 0.5)
    return "█" * filled + "░" * (10 - filled)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", nargs="?", help="coverage JSON file (default: stdin)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args(argv)

    text = open(args.path, encoding="utf-8").read() if args.path else sys.stdin.read()
    result = score(json.loads(text))

    if args.json:
        print(json.dumps(asdict(result), indent=2))
        return 0

    if result.total is None:
        print(f"No score: {result.note}")
        return 0
    print(f"ATS score: {result.total} / 100  {bar(result.total)}")
    print(f"  Must-haves:    {result.must_evidenced} of {result.must_total} -> {result.must_points}")
    print(f"  Nice-to-haves: {result.nice_evidenced} of {result.nice_total} -> {result.nice_points}")
    checks = "pass" if result.format_points else "fail: " + ", ".join(result.failed_checks or ["no checks given"])
    print(f"  Format checks: {checks} -> {result.format_points}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
