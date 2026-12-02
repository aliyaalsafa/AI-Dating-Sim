"""Favors (one-task side quests that pay) and gifts (head start). DECISIONS.md #75."""

import pytest

from sim import favors, gifts
from sim.rules import DEFAULT_RULES as R


def test_every_girl_has_a_favor_aimed_at_someone_else(cast):
    targets = []
    for cid, c in cast.items():
        f = c["favor"]
        assert f["target"] in cast and f["target"] != cid, cid
        assert f["desc"] and f["action"] and f["done"], cid
        targets.append(f["target"])
    assert sorted(targets) == sorted(cast)       # each girl is the target of one favor


def test_favor_offer_and_lifecycle(gs, cast):
    assert favors.can_offer(gs, cast, "xenia")
    s = favors.offer(gs, "xenia")
    assert not favors.can_offer(s, cast, "xenia")
    assert favors.pending_for(s, cast, "claudia") == ["xenia"]
    assert favors.pending_for(s, cast, "grace") == []
    with pytest.raises(ValueError):
        favors.offer(s, "xenia")


def test_finishing_a_favor_pays_and_costs_the_target(gs, cast):
    s = favors.offer(gs, "xenia")
    s.chars["claudia"].affection = 10
    s = favors.complete(s, cast, "xenia")
    assert s.money == gs.money + R.favor_pay
    assert s.chars["xenia"].favor_status == "done"
    assert s.chars["claudia"].affection == 10 + cast["xenia"]["favor"]["target_delta"]
    assert "favor.xenia" in s.flags
    assert favors.pending_for(s, cast, "claudia") == []
    with pytest.raises(ValueError):
        favors.complete(s, cast, "xenia")


def test_money_budget(cast, data):
    """Start money covers about four special gifts; three favors cover the rest."""
    shop = data["SHOP"]
    cheapest = [min(shop[g]["price"] for g in cast[c]["gifts"]["loved"]) for c in cast]
    total = sum(cheapest)
    assert R.start_money < total <= R.start_money + 3 * R.favor_pay
    assert R.start_money >= sum(sorted(cheapest)[:4])


def test_each_girl_has_one_or_two_special_gifts(cast, data):
    owners = {}
    for cid, c in cast.items():
        loved = c["gifts"]["loved"]
        assert 1 <= len(loved) <= 2, cid
        for g in loved:
            assert g in data["SHOP"], g
            assert g not in owners, "%s is special to %s and %s" % (g, owners.get(g), cid)
            owners[g] = cid
        for kind in ("liked", "disliked"):
            for g in c["gifts"].get(kind, ()):
                assert g in data["SHOP"], g


def test_gift_reactions_change_the_head_start(gs, cast, data):
    shop = data["SHOP"]
    s = gs
    s.money = 1000
    s = gifts.buy(s, shop, "star_atlas")
    s = gifts.give(s, cast, "xenia", "star_atlas")
    assert s.chars["xenia"].affection == R.start_affection + R.gift_loved
    assert "xenia.right_gift" in s.flags
    assert gifts.reaction(cast, "xenia", "school_spirit_scarf") == "disliked"
    assert gifts.reaction(cast, "claudia", "rocket_model") == "neutral"


def test_one_gift_per_girl_per_day(gs, cast, data):
    s = gs
    s.money = 1000
    s = gifts.buy(gifts.buy(s, data["SHOP"], "bouquet"), data["SHOP"], "bouquet")
    s = gifts.give(s, cast, "kimi", "bouquet")
    assert not gifts.can_give(s, "kimi", "bouquet")
    assert gifts.can_give(s, "lola", "bouquet")


def test_cant_buy_without_money(gs, data):
    s = gs
    s.money = 5
    with pytest.raises(ValueError):
        gifts.buy(s, data["SHOP"], "star_atlas")
