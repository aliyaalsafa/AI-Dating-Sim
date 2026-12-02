"""The semester is the shortest a perfect run fits in (DECISIONS.md #80)."""

import os
import sys

from sim.rules import DEFAULT_RULES as R

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import pacing_sim  # noqa: E402


def test_perfect_run_fits_exactly():
    assert pacing_sim.perfect_plan(R.semester_days) is not None
    assert pacing_sim.perfect_plan(R.semester_days - 1) is None


def test_no_spare_date_nights():
    """Friends on day 2 at the earliest, so dates run nights 3..last-1: one per girl."""
    assert R.semester_days - 3 == len(pacing_sim.IDS)


def test_meetups_fit_in_the_semester():
    for loc in pacing_sim.LOCS.values():
        for m in loc.get("meetups", ()):
            assert all(2 <= d <= R.semester_days for d in m["days"]), m
            assert len(m["days"]) == 3, m
