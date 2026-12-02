"""Favors: optional side quests that pay money (CLAUDE.md §6.3, DECISIONS.md #75).

A girl offers her favor once you're friends. Each favor is one task done on a
visit to someone else (its "target"): Xenia dares you to pull Claudia's hair,
so the next time you talk to Claudia you can do it. Finishing pays favor_pay
right away and changes the target's baseline by the favor's "target_delta"
(often a small loss, so you may need a gift to make up for it).

The starting money buys about four special gifts; you need at least three
favors to afford gifts for everyone. Each finished favor is an achievement.
"""

from .affection import add_affection
from .rules import DEFAULT_RULES, Rules
from .state import GameState, evolve


def can_offer(state: GameState, cast: dict, char_id: str) -> bool:
    return bool(cast[char_id].get("favor")) and state.chars[char_id].favor_status == "not_offered"


def offer(state: GameState, char_id: str) -> GameState:
    s = evolve(state)
    c = s.chars[char_id]
    if c.favor_status != "not_offered":
        raise ValueError(f"{char_id}'s favor is already {c.favor_status}")
    c.favor_status = "active"
    c.favor_started_day = s.day
    return s


def target(cast: dict, giver: str) -> str:
    return cast[giver]["favor"]["target"]


def pending_for(state: GameState, cast: dict, target_id: str) -> list:
    """Givers whose active favor you can finish on a visit to target_id."""
    return [g for g, c in state.chars.items()
            if c.favor_status == "active" and cast[g].get("favor", {}).get("target") == target_id]


def complete(state: GameState, cast: dict, giver: str, rules: Rules = DEFAULT_RULES) -> GameState:
    """Do the task: pay out and apply the target's baseline change."""
    s = evolve(state)
    c = s.chars[giver]
    if c.favor_status != "active":
        raise ValueError(f"{giver}'s favor is not active")
    c.favor_status = "done"
    s.money += rules.favor_pay
    s.flags.add(f"favor.{giver}")
    fav = cast[giver]["favor"]
    delta = fav.get("target_delta", 0)
    if delta:
        s = add_affection(s, fav["target"], delta, f"favor_{giver}", rules)
    return s


def done(state: GameState, cast_ids) -> list:
    return [c for c in cast_ids if state.chars[c].favor_status == "done"]
