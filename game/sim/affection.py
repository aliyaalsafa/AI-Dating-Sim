"""Baseline affection, answer scoring and deal-breakers (CLAUDE.md §6.1–6.2).

A girl's `affection` is her baseline: the head start you bring into her
visit-2 questions and her date quiz. Gifts and pair scenes raise it; favors
aimed at her and deal-breakers lower it. Points earned by answering are not
stored; each attempt is scored fresh (see romance.py).
"""

import math

from .rules import DEFAULT_RULES, Rules
from .state import GameState, evolve
from .styles import affinity


def round_half_up(x: float) -> int:
    return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))


def answer_points(cast: dict, char_id: str, style: str | None, rules: Rules = DEFAULT_RULES) -> int:
    """Points an answer earns in her questions: liked style, neutral, or disliked."""
    a = affinity(cast, char_id, style)
    if a > 0:
        return rules.answer_liked
    if a < 0:
        return rules.answer_disliked
    return rules.answer_neutral


def add_affection(state: GameState, char_id: str, delta: int, reason: str = "",
                  rules: Rules = DEFAULT_RULES) -> GameState:
    """Change her baseline by delta, clamped to 0..max, and log it for the recap."""
    s = evolve(state)
    c = s.chars[char_id]
    before = c.affection
    c.affection = max(0, min(rules.max_affection, before + delta))
    actual = c.affection - before
    if actual or delta:
        s.day_log.append((char_id, actual, reason))
    return s


def dealbreaker(state: GameState, cast: dict, char_id: str, rules: Rules = DEFAULT_RULES) -> GameState:
    """Player hit this character's deal-breaker. A repeat offense locks her romance."""
    flag = cast[char_id]["dealbreaker"]
    s = evolve(state)
    c = s.chars[char_id]
    c.dealbreaker_hits += 1
    s.flags.add(f"{char_id}.{flag}")
    if c.dealbreaker_hits >= rules.dealbreaker_lock_hits:
        c.romance_locked = True
        s.flags.add(f"{char_id}.romance_locked")
    return add_affection(s, char_id, -rules.dealbreaker_drop, flag, rules)
