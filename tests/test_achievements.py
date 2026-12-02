"""State-derived achievements (game/sim/achievements.py)."""

from sim.achievements import earned, endings_progress
from sim.endings import all_ending_ids
from sim.state import evolve


def test_fresh_game_earns_nothing(gs, cast):
    assert earned(gs, cast.keys()) == set()


def test_no_state_still_counts_endings(cast):
    assert earned(None, cast.keys(), {"unfinished"}) == {"first_ending", "unfinished_ending"}


def test_all_met_needs_everyone(gs, cast):
    s = evolve(gs)
    s.flags |= {"met_" + c for c in list(cast)[:-1]}
    assert "all_met" not in earned(s, cast.keys())
    s.flags.add("met_" + list(cast)[-1])
    assert "all_met" in earned(s, cast.keys())


def test_favors(gs, cast):
    s = evolve(gs)
    s.chars["gemma"].favor_status = "done"
    got = earned(s, cast.keys())
    assert "first_favor" in got and "all_favors" not in got
    assert "favor_gemma" in got and "favor_grace" not in got
    for c in s.chars.values():
        c.favor_status = "done"
    assert "all_favors" in earned(s, cast.keys())


def test_right_gifts(gs, cast):
    s = evolve(gs)
    s.flags.add("lola.right_gift")
    got = earned(s, cast.keys())
    assert "right_gift_lola" in got and "right_gift_kimi" not in got


def test_stages_truth_and_bad_news(gs, cast):
    s = evolve(gs)
    s.chars["shen"].stage = "friends"
    got = earned(s, cast.keys())
    assert "first_friend" in got and "first_lover" not in got
    s.chars["xenia"].stage = "lover"
    s.chars["claudia"].dealbreaker_hits = 1
    s.chars["gemma"].romance_locked = True
    s.flags.add("truth.known")
    assert {"first_friend", "first_lover", "hit_a_nerve", "friend_zoned", "truth_known"} <= earned(s, cast.keys())


def test_ending_achievements(cast):
    got = earned(None, cast.keys(), {"mono_grace", "lie"})
    assert {"first_ending", "lie_ending"} <= got
    assert "all_mono" not in got and "completionist" not in got
    assert "all_mono" in earned(None, cast.keys(), {"mono_" + c for c in cast})
    assert "complete_ending" in earned(None, cast.keys(), {"complete"})
    assert "exiled_ending" in earned(None, cast.keys(), {"exiled"})
    assert "completionist" in earned(None, cast.keys(), set(all_ending_ids(cast.keys())))


def test_endings_progress_ignores_unknown_ids(cast):
    seen, total = endings_progress(cast.keys(), {"unfinished", "mono_grace", "not_an_ending"})
    assert (seen, total) == (2, 16)


def test_every_earnable_id_is_registered(data, gs, cast):
    s = evolve(gs)
    for c in cast:
        s.flags |= {"met_" + c, c + ".right_gift"}
        s.chars[c].favor_status = "done"
        s.chars[c].stage = "lover"
        s.chars[c].dealbreaker_hits = 2
        s.chars[c].romance_locked = True
    s.layers["clues"] = {"major": set(cast)}
    s.flags.add("truth.known")
    ids = earned(s, cast.keys(), set(all_ending_ids(cast.keys())))
    assert ids <= set(data["ACHIEVEMENTS"])
    assert len(ids) == len(data["ACHIEVEMENTS"]) - 3   # first_day, first_gift, loved_gift are granted by scenes
