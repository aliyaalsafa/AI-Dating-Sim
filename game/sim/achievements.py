"""State-derived achievements (CLAUDE.md §6.4).

`earned` looks at a game state plus the persistent set of endings seen and
returns every achievement id whose condition currently holds. The Ren'Py side
grants whatever is new. Achievements that depend on a single moment (giving a
gift) are still granted directly from the scene that causes them.
"""

from . import clues
from .endings import COMPLETE, EXILED, LIE, LIE_ADA, TRUE_FINAL, UNFINISHED, all_ending_ids, mono_id
from .state import GameState


def earned(state: GameState | None, cast_ids, endings_seen=()) -> set:
    cast_ids = list(cast_ids)
    seen = set(endings_seen)
    got = set()

    if state is not None:
        flags = state.flags
        chars = state.chars

        if cast_ids and all(f"met_{c}" in flags for c in cast_ids):
            got.add("all_met")
        if any(chars[c].stage in ("friends", "lover") for c in cast_ids):
            got.add("first_friend")
        if any(chars[c].stage == "lover" for c in cast_ids):
            got.add("first_lover")
        done = [c for c in cast_ids if chars[c].favor_status == "done"]
        if done:
            got.add("first_favor")
        if cast_ids and len(done) == len(cast_ids):
            got.add("all_favors")
        for c in done:
            got.add(f"favor_{c}")
        for c in cast_ids:
            if f"{c}.right_gift" in flags:
                got.add(f"right_gift_{c}")
        if any(chars[c].dealbreaker_hits > 0 for c in cast_ids):
            got.add("hit_a_nerve")
        if any(chars[c].romance_locked for c in cast_ids):
            got.add("friend_zoned")
        if clues.known_majors(state):
            got.add("first_clue")
        if clues.TRUTH_FLAG in flags:
            got.add("truth_known")

    if seen:
        got.add("first_ending")
    if UNFINISHED in seen:
        got.add("unfinished_ending")
    if COMPLETE in seen or TRUE_FINAL in seen:
        got.add("complete_ending")
    if EXILED in seen:
        got.add("exiled_ending")
    if LIE in seen or LIE_ADA in seen:
        got.add("lie_ending")
    if cast_ids and all(mono_id(c) in seen for c in cast_ids):
        got.add("all_mono")
    if cast_ids and set(all_ending_ids(cast_ids)) <= seen:
        got.add("completionist")

    return got


def endings_progress(cast_ids, endings_seen) -> tuple:
    """(seen, total) for the endings gallery header."""
    ids = all_ending_ids(cast_ids)
    return sum(1 for e in ids if e in set(endings_seen)), len(ids)
