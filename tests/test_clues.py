"""Mystery: each pair scene gives away one major clue (game/sim/clues.py, DECISIONS.md #75)."""

import pytest

from sim import clues


@pytest.fixture
def mystery(data):
    return data["MYSTERY"]


def test_data_is_valid(mystery, cast):
    assert clues.validate_mystery(mystery, cast.keys()) == []


def test_each_clue_comes_from_one_pair_she_is_in(mystery, cast):
    for cid in cast:
        p = clues.pair_for_clue(mystery, cid)
        assert cid in p["chars"]
        speaker, line = p["slip"]
        assert speaker in p["chars"] and speaker != cid and line


def test_pair_scene_gives_its_clue_once(gs, mystery):
    s, cid = clues.give_pair_clue(gs, mystery, "grace_shen")
    assert cid == "grace" and clues.known_majors(s) == {"grace"}
    s2, again = clues.give_pair_clue(s, mystery, "grace_shen")
    assert again is None and s2 is s


def test_all_pairs_solve_it_without_romance(gs, mystery):
    s = gs
    for p in mystery["pairs"]:
        assert not clues.solved(s, mystery)
        s, _ = clues.give_pair_clue(s, mystery, p["id"])
    assert clues.solved(s, mystery)
    assert all(c.stage == "none" for c in s.chars.values())


def test_validation_catches_bad_data(mystery, cast):
    bad = dict(mystery, pairs=[dict(p) for p in mystery["pairs"]])
    bad["pairs"][0]["reveals"] = bad["pairs"][1]["reveals"]
    assert clues.validate_mystery(bad, cast.keys())
    bad = dict(mystery, pairs=[dict(p) for p in mystery["pairs"]])
    p = bad["pairs"][0]
    p["slip"] = (p["reveals"], "talking about myself")
    assert clues.validate_mystery(bad, cast.keys())


def test_truth_flag(gs):
    assert not clues.knows_truth(gs)
    gs.flags.add(clues.TRUTH_FLAG)
    assert clues.knows_truth(gs)
