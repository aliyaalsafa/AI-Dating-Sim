"""Romance: stranger -> friends -> lover (CLAUDE.md §6.1, DECISIONS.md #75).

- Visit 1: meet her (day 1).
- Visit 2: three questions. baseline + points >= friends_needed -> friends.
  Miss and you can try again another day.
- Visit 3: ask her out. One date per night: the first girl you ask gets it.
- That night: a quiz about her. baseline + points >= lover_needed -> lover.
  Miss and you can ask again another day.

You see each girl for one main conversation a day (`visited_today`).
Facts the quiz asks about are learned from her scenes and pair scenes; they
show on the phone.
"""

import random

from .affection import add_affection
from .rules import DEFAULT_RULES, Rules
from .state import GameState, evolve

# Order in which scenes reveal facts.
FACT_KEYS = ("likes", "place", "item", "dislikes", "symbol")

QUESTION_TEXT = {
    "likes": "Which of these does {name} like?",
    "dislikes": "Which of these does {name} dislike?",
    "place": "Where is {name}'s favorite place?",
    "item": "What is {name}'s favorite thing?",
    "symbol": "Which symbol is most like {name}?",
}


def met(state: GameState, cid: str) -> bool:
    return f"met_{cid}" in state.flags


# --- thresholds -----------------------------------------------------------

def friends_needed(cast: dict, cid: str, rules: Rules = DEFAULT_RULES) -> int:
    return rules.friends_base + rules.friends_per_difficulty * cast[cid]["difficulty"]


def lover_needed(cast: dict, cid: str, rules: Rules = DEFAULT_RULES) -> int:
    return rules.lover_base + rules.lover_per_difficulty * cast[cid]["difficulty"]


def points_to_go(state: GameState, cast: dict, cid: str, rules: Rules = DEFAULT_RULES) -> int | None:
    """Points she still needs from answers at her next step (None once she's your lover)."""
    c = state.chars[cid]
    if c.stage == "lover":
        return None
    need = friends_needed(cast, cid, rules) if c.stage == "none" else lover_needed(cast, cid, rules)
    return max(0, need - c.affection)


# --- one main conversation per girl per day ---------------------------------

def visit_key(cid: str) -> str:
    return "visit_" + cid


def visited_today(state: GameState, cid: str) -> bool:
    return visit_key(cid) in state.seen_today


def mark_visited(state: GameState, cid: str) -> GameState:
    s = evolve(state)
    s.seen_today.add(visit_key(cid))
    return s


# --- visit 2: her questions ---------------------------------------------------

def can_talk(state: GameState, cid: str) -> bool:
    c = state.chars[cid]
    return met(state, cid) and c.stage == "none" and not c.romance_locked


def resolve_talk(state: GameState, cast: dict, cid: str, points: int,
                 rules: Rules = DEFAULT_RULES):
    """Score her questions. Returns (state, passed)."""
    s = evolve(state)
    s.counters[f"{cid}.talks"] = s.counters.get(f"{cid}.talks", 0) + 1
    passed = s.chars[cid].affection + points >= friends_needed(cast, cid, rules)
    if passed:
        s.chars[cid].stage = "friends"
        s.flags.add(f"{cid}.friends")
        s.day_log.append((cid, 0, "friends"))
    return s, passed


# --- visit 3: ask her out; the date is tonight --------------------------------

def booked_date(state: GameState) -> str | None:
    """Who you're seeing tonight, if anyone."""
    d = state.layers.get("date")
    return d["cid"] if d and d["day"] == state.day else None


def can_ask_out(state: GameState, cid: str, rules: Rules = DEFAULT_RULES) -> bool:
    """She's a friend, nobody's booked tonight, and tonight isn't the gala."""
    c = state.chars[cid]
    return (c.stage == "friends" and not c.romance_locked and booked_date(state) is None
            and state.day < rules.semester_days)


def ask_out(state: GameState, cid: str, rules: Rules = DEFAULT_RULES) -> GameState:
    if not can_ask_out(state, cid, rules):
        raise ValueError(f"can't ask {cid} out now")
    s = evolve(state)
    s.layers["date"] = {"cid": cid, "day": s.day}
    return s


def next_fact(state: GameState, cid: str):
    known = state.chars[cid].known
    return next((k for k in FACT_KEYS if k not in known), None)


def learn_fact(state: GameState, cid: str):
    """Reveal the next unknown fact about her. Returns (state, key or None)."""
    key = next_fact(state, cid)
    if key is None:
        return state, None
    s = evolve(state)
    s.chars[cid].known.add(key)
    return s, key


def _fact_values(cast: dict, cid: str, key: str) -> list:
    v = cast[cid]["favorites"][key]
    return list(v) if isinstance(v, (list, tuple)) else [v]


def build_quiz(cast: dict, cid: str, name: str, known=(), seed: int = 0,
               rules: Rules = DEFAULT_RULES) -> list:
    """Questions about her, facts the player has learned first.

    Each question is {"key", "prompt", "options", "answer"}; distractors come
    from the other characters, so a guess is a real guess.
    """
    rng = random.Random(seed)
    learned = [k for k in FACT_KEYS if k in known]
    unknown = [k for k in FACT_KEYS if k not in known]
    rng.shuffle(learned)
    rng.shuffle(unknown)
    keys = (learned + unknown)[:rules.quiz_len]
    quiz = []
    for key in keys:
        answer = rng.choice(_fact_values(cast, cid, key))
        mine = set(_fact_values(cast, cid, key))
        pool = sorted({v for other in cast if other != cid
                       for v in _fact_values(cast, other, key)
                       if v not in mine and name not in v})  # no "Grace's X" in Grace's quiz
        options = rng.sample(pool, min(2, len(pool))) + [answer]
        rng.shuffle(options)
        quiz.append({"key": key, "prompt": QUESTION_TEXT[key].format(name=name),
                     "options": options, "answer": answer})
    return quiz


def resolve_date(state: GameState, cast: dict, cid: str, correct: int,
                 rules: Rules = DEFAULT_RULES):
    """Score the date quiz and end tonight's date. Returns (state, passed)."""
    s = evolve(state)
    s.chars[cid].dates += 1
    s.layers.pop("date", None)
    passed = s.chars[cid].affection + correct * rules.quiz_right >= lover_needed(cast, cid, rules)
    if passed:
        s.chars[cid].stage = "lover"
        s.flags.add(f"{cid}.lover")
        s.day_log.append((cid, 0, "lover"))
    return s, passed


def lovers(state: GameState, cast_ids) -> list:
    return [c for c in cast_ids if c in state.chars and state.chars[c].stage == "lover"]


def friends(state: GameState, cast_ids) -> list:
    return [c for c in cast_ids if c in state.chars and state.chars[c].stage == "friends"]
