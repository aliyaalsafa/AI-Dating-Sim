"""Head start (baseline), answer scoring and deal-breakers (game/sim/affection.py)."""

from sim import affection
from sim.rules import DEFAULT_RULES as R


def test_answer_points_follow_her_style(cast):
    assert affection.answer_points(cast, "grace", "honest") == R.answer_liked
    assert affection.answer_points(cast, "grace", "irreverent") == R.answer_disliked
    assert affection.answer_points(cast, "grace", "concise") == R.answer_neutral
    assert affection.answer_points(cast, "grace", None) == R.answer_neutral


def test_every_girl_has_liked_styles(cast):
    for cid in cast:
        assert any(v > 0 for v in cast[cid]["affinities"].values()), cid


def test_add_affection_clamps_and_logs(gs):
    s = affection.add_affection(gs, "grace", -50, "test")
    assert s.chars["grace"].affection == 0
    s = affection.add_affection(s, "grace", 500, "test")
    assert s.chars["grace"].affection == R.max_affection
    assert s.day_log[-1][0] == "grace"


def test_start_head_start(gs):
    assert all(c.affection == R.start_affection for c in gs.chars.values())


def test_dealbreaker_drops_then_locks(gs, cast):
    s = affection.add_affection(gs, "shen", 30)
    s = affection.dealbreaker(s, cast, "shen")
    assert s.chars["shen"].affection == 30 - R.dealbreaker_drop
    assert not s.chars["shen"].romance_locked
    assert "shen.compared_to_grace" in s.flags
    s = affection.dealbreaker(s, cast, "shen")
    assert s.chars["shen"].romance_locked
