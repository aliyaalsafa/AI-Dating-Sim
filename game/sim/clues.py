"""Mystery: the secret Turing test (CLAUDE.md §6.5, layer 1; DECISIONS.md #75).

- Each main girl holds one MAJOR clue.
- Each of the seven PAIR SCENES gives one of them away: while you listen in,
  one girl lets the other's secret slip. MYSTERY["pairs"][i]["reveals"] names
  whose clue it is. Every girl is in two pair scenes and her clue is revealed
  by exactly one of them.
- All clues found = the truth: the reveal scene plays and TRUTH_FLAG is set,
  which opens the gala's "tell them" choice. Romance isn't needed for it.

State lives in state.layers["clues"]; nothing here imports Ren'Py.
"""

from .state import GameState, evolve

STARTED_FLAG = "mystery.started"
TRUTH_FLAG = "truth.known"


def pairs(mystery: dict) -> list:
    return list(mystery.get("pairs", ()))


def pair_by_id(mystery: dict, pid: str) -> dict:
    return next(p for p in pairs(mystery) if p["id"] == pid)


def pairs_about(mystery: dict, cid: str) -> list:
    """Ids of the pair scenes she's in."""
    return [p["id"] for p in pairs(mystery) if cid in p["chars"]]


def pair_for_clue(mystery: dict, cid: str) -> dict:
    """The pair scene that gives away her clue."""
    return next(p for p in pairs(mystery) if p["reveals"] == cid)


def _layer(state: GameState) -> dict:
    return state.layers.setdefault("clues", {"major": set()})


def known_majors(state: GameState) -> set:
    return set(state.layers.get("clues", {}).get("major", set()))


def give_pair_clue(state: GameState, mystery: dict, pid: str):
    """Record the clue a pair scene gives away. Returns (state, cid or None if already known)."""
    cid = pair_by_id(mystery, pid)["reveals"]
    if cid in known_majors(state):
        return state, None
    s = evolve(state)
    _layer(s)["major"].add(cid)
    return s, cid


def solved(state: GameState, mystery: dict) -> bool:
    return set(mystery["order"]) <= known_majors(state)


def knows_truth(state: GameState) -> bool:
    return TRUTH_FLAG in state.flags


def validate_mystery(mystery: dict, cast_ids) -> list:
    """Problems with the MYSTERY data (empty list = fine)."""
    problems = []
    order = list(mystery.get("order", []))
    if sorted(order) != sorted(cast_ids):
        problems.append("order must list every main cast member once")
    ids, revealed = set(), []
    for p in pairs(mystery):
        pid = p.get("id", "?")
        if pid in ids:
            problems.append("duplicate pair %s" % pid)
        ids.add(pid)
        chars = p.get("chars", [])
        if len(chars) != 2 or chars[0] == chars[1] or any(c not in order for c in chars):
            problems.append("pair %s must name two different main girls" % pid)
            continue
        if p.get("reveals") not in chars:
            problems.append("pair %s must reveal the clue of one of its two girls" % pid)
        else:
            revealed.append(p["reveals"])
            slip = p.get("slip")
            if not slip or slip[0] not in chars or slip[0] == p["reveals"] or not slip[1]:
                problems.append("pair %s needs a slip line spoken by the other girl" % pid)
    for cid in order:
        if cid not in mystery.get("major", {}):
            problems.append("no major clue for %s" % cid)
        if revealed.count(cid) != 1:
            problems.append("%s's clue is revealed by %d pair scenes (should be 1)" % (cid, revealed.count(cid)))
        n = len(pairs_about(mystery, cid))
        if n != 2:
            problems.append("%s is in %d pair scenes (should be 2)" % (cid, n))
    return problems
