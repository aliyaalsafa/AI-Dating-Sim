"""Romance: stranger -> friends -> lover (game/sim/romance.py, DECISIONS.md #75)."""

import pytest

from sim import affection, calendar, romance
from sim.rules import DEFAULT_RULES as R


def met(gs, cid):
    gs.flags.add("met_" + cid)
    return gs


def test_thresholds_scale_with_difficulty(cast):
    assert romance.friends_needed(cast, "gemma") == R.friends_base + R.friends_per_difficulty * 5
    assert romance.lover_needed(cast, "xenia") == R.lover_base + R.lover_per_difficulty * 8
    assert romance.friends_needed(cast, "xenia") > romance.friends_needed(cast, "gemma")


@pytest.mark.parametrize("cid", ["gemma", "grace", "xenia"])
def test_every_girl_is_reachable_with_no_head_start(gs, cast, cid):
    """Perfect answers alone are always enough (three visits minimum)."""
    assert R.talk_questions * R.answer_liked >= romance.friends_needed(cast, cid)
    assert R.quiz_len * R.quiz_right >= romance.lover_needed(cast, cid)


def test_talking_needs_meeting_and_a_stranger(gs, cast):
    assert not romance.can_talk(gs, "grace")
    s = met(gs, "grace")
    assert romance.can_talk(s, "grace")
    s.chars["grace"].romance_locked = True
    assert not romance.can_talk(s, "grace")


def test_talk_pass_makes_friends(gs, cast):
    s = met(gs, "gemma")
    s, passed = romance.resolve_talk(s, cast, "gemma", romance.friends_needed(cast, "gemma"))
    assert passed and s.chars["gemma"].stage == "friends"
    assert "gemma.friends" in s.flags


def test_talk_fail_keeps_her_a_stranger(gs, cast):
    s = met(gs, "gemma")
    s, passed = romance.resolve_talk(s, cast, "gemma", romance.friends_needed(cast, "gemma") - 1)
    assert not passed and s.chars["gemma"].stage == "none"
    assert romance.can_talk(s, "gemma")      # try again another day


def test_head_start_lowers_points_needed(gs, cast):
    s = met(gs, "xenia")
    s = affection.add_affection(s, "xenia", 15)
    need = romance.friends_needed(cast, "xenia")
    assert romance.points_to_go(s, cast, "xenia") == need - 15
    s, passed = romance.resolve_talk(s, cast, "xenia", need - 15)
    assert passed


def test_one_date_a_night_first_asked_wins(gs, cast):
    s = met(met(gs, "grace"), "shen")
    for c in ("grace", "shen"):
        s.chars[c].stage = "friends"
    assert romance.can_ask_out(s, "grace") and romance.can_ask_out(s, "shen")
    s = romance.ask_out(s, "grace")
    assert romance.booked_date(s) == "grace"
    assert not romance.can_ask_out(s, "shen")
    with pytest.raises(ValueError):
        romance.ask_out(s, "shen")


def test_booking_lasts_one_day(gs, cast):
    s = met(gs, "grace")
    s.chars["grace"].stage = "friends"
    s = romance.ask_out(s, "grace")
    for _ in range(4):
        s = calendar.advance(s)
    assert romance.booked_date(s) is None


def test_no_dates_on_gala_day(gs):
    s = met(gs, "grace")
    s.chars["grace"].stage = "friends"
    s.day = R.semester_days
    assert not romance.can_ask_out(s, "grace")


def test_strangers_and_lovers_cant_be_asked_out(gs):
    s = met(gs, "grace")
    assert not romance.can_ask_out(s, "grace")
    s.chars["grace"].stage = "lover"
    assert not romance.can_ask_out(s, "grace")


def test_date_win_makes_her_a_lover(gs, cast):
    s = met(gs, "lola")
    s.chars["lola"].stage = "friends"
    s = romance.ask_out(s, "lola")
    right = -(-romance.lover_needed(cast, "lola") // R.quiz_right)
    s, passed = romance.resolve_date(s, cast, "lola", right)
    assert passed and s.chars["lola"].stage == "lover"
    assert romance.booked_date(s) is None
    assert romance.lovers(s, cast) == ["lola"]


def test_date_loss_keeps_her_a_friend(gs, cast):
    s = met(gs, "xenia")
    s.chars["xenia"].stage = "friends"
    s = romance.ask_out(s, "xenia")
    s, passed = romance.resolve_date(s, cast, "xenia", 0)
    assert not passed and s.chars["xenia"].stage == "friends"
    assert s.chars["xenia"].dates == 1
    assert romance.can_ask_out(s, "xenia")


def test_one_conversation_a_day(gs):
    s = romance.mark_visited(gs, "kimi")
    assert romance.visited_today(s, "kimi") and not romance.visited_today(s, "lola")
    for _ in range(4):
        s = calendar.advance(s)
    assert not romance.visited_today(s, "kimi")


def test_quiz_asks_known_facts_first(cast):
    quiz = romance.build_quiz(cast, "grace", "Grace", known={"place", "item"}, seed=3)
    assert len(quiz) == R.quiz_len
    assert {q["key"] for q in quiz[:2]} == {"place", "item"}
    for q in quiz:
        assert q["answer"] in q["options"] and len(set(q["options"])) == len(q["options"])


def test_learn_fact_goes_in_order(gs):
    s, key = romance.learn_fact(gs, "shen")
    assert key == romance.FACT_KEYS[0]
    for _ in romance.FACT_KEYS:
        s, key = romance.learn_fact(s, "shen")
    assert key is None


def test_quiz_distractors_never_name_her(cast):
    for cid in cast:
        name = cast[cid].get("name", cid.title())
        for seed in range(30):
            for q in romance.build_quiz(cast, cid, name, seed=seed):
                assert all(name not in o for o in q["options"] if o != q["answer"])
