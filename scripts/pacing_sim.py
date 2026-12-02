#!/usr/bin/env python3
"""Pacing simulation (CLAUDE.md §8 R1, DECISIONS.md #63, #75).

Plays whole semesters with a scripted player against the real rules
(game/sim), the real schedule and event registry (game/data), and an
approximation of each scene:

  her questions (visit 2) : three answers; each is in a style she likes with
                            the player's skill, otherwise neutral or disliked
  ask her out (visit 3)   : books tonight's date (one date a night)
  night date              : quiz; a known fact is answered right, an unknown
                            one is a 1-in-3 guess
  pair scene              : head start for both girls, a fact about each, and
                            one major clue
  favors                  : done on a visit to the target (pays, costs the
                            target a little)
  gifts                   : bought and given before a conversation

Players:
  perfect  - best answers, knows whose gift is whose, plans around meetups
  good     - best answers about 75% of the time, usually picks the right gift
  casual   - random answers and gifts; visits whoever is around

Usage:  .venv/bin/python scripts/pacing_sim.py [--runs N] [--player perfect|good|casual|all] [--log] [--solve]

--solve searches every possible schedule for the shortest semester in which a
perfect run (every talk and quiz passed) gets all 7 lovers and every pair scene.
"""

import argparse
import os
import random
import re
import statistics
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "game"))

from sim import affection, calendar, clues, events, favors, gifts, romance  # noqa: E402
from sim.endings import TELL, evaluate_ending  # noqa: E402
from sim.rules import DEFAULT_RULES, NIGHT, SLOTS  # noqa: E402
from sim.state import evolve, new_game  # noqa: E402

DATA_FILES = ["data/cast.rpy", "data/locations.rpy", "data/events.rpy", "data/gifts.rpy", "data/mystery.rpy"]


def load_data():
    ns = {}
    for rel in DATA_FILES:
        text = open(os.path.join(ROOT, "game", rel), encoding="utf-8").read()
        for m in re.finditer(r"^init[^\n]*python[^\n]*:\n((?:[ \t]+[^\n]*\n|\n)+)", text, re.M):
            exec(textwrap.dedent(m.group(1)), ns)
    return ns


D = load_data()
CAST, LOCS, EVENTS, SHOP, MYSTERY = D["CAST"], D["LOCATIONS"], D["EVENTS"], D["SHOP"], D["MYSTERY"]
IDS = list(CAST)
SKILL = {"perfect": 0.95, "good": 0.75, "casual": 0.35}
GIFT_SENSE = {"perfect": 1.0, "good": 0.7, "casual": 0.0}


class Player:
    def __init__(self, kind, rng, rules):
        self.kind, self.rng, self.rules = kind, rng, rules

    def answer(self):
        """Points for one of her questions."""
        if self.rng.random() < SKILL[self.kind]:
            return self.rules.answer_liked
        return self.rules.answer_disliked if self.rng.random() < 0.4 else self.rules.answer_neutral


def meet_everyone(s):
    s = evolve(s)
    s.flags |= {f"met_{c}" for c in IDS} | {clues.STARTED_FLAG}
    return s


def later_meetup(s, pair_chars):
    return any(d > s.day for loc in LOCS.values() for m in loc.get("meetups", ())
               if sorted(m["chars"]) == sorted(pair_chars) for d in m["days"])


def visit_options(s, p):
    """(score, location, who, what) for every useful thing to do this slot."""
    opts = []
    for lid, loc in LOCS.items():
        if loc.get("kind") == "shop" or not events.is_open(LOCS, lid, s):
            continue
        ev = events.pick_event(EVENTS, s, LOCS, lid)
        if ev and ev["kind"] == "pair":
            careful = p.kind == "perfect" and later_meetup(s, ev["chars"])
            opts.append((6.5 if careful else 10, lid, None, ev))
            continue
        for who in events.present(LOCS, lid, s):
            if romance.visited_today(s, who):
                continue
            if romance.can_talk(s, who):
                opts.append((8, lid, who, "talk"))
            elif romance.can_ask_out(s, who, p.rules):
                opts.append((9, lid, who, "ask"))
            elif favors.pending_for(s, CAST, who):
                opts.append((3, lid, who, "hang"))
            else:
                opts.append((1, lid, who, "hang"))
    return opts


def free_actions(p, s, who):
    """Favors aimed at her, then a gift."""
    r = p.rules
    for g in favors.pending_for(s, CAST, who):
        s = favors.complete(s, CAST, g, r)
    c = s.chars[who]
    if c.stage == "lover" or c.last_gift_day == s.day:
        return s
    if p.rng.random() < GIFT_SENSE[p.kind]:
        if f"{who}.right_gift" not in s.flags:
            choices = [g for g in CAST[who]["gifts"]["loved"] if SHOP[g]["price"] <= s.money]
            if choices:
                s = gifts.buy(s, SHOP, choices[0])
                s = gifts.give(s, CAST, who, choices[0], r)
    elif p.kind == "casual" and p.rng.random() < 0.3:
        g = p.rng.choice(sorted(SHOP))
        if SHOP[g]["price"] <= s.money:
            s = gifts.buy(s, SHOP, g)
            s = gifts.give(s, CAST, who, g, r)
    return s


def accept_favor(s, who):
    return favors.offer(s, who) if favors.can_offer(s, CAST, who) else s


def do(p, s, who, what):
    r = p.rules
    if isinstance(what, dict):                       # pair scene
        s = events.mark_seen(s, what)
        for c in what["chars"]:
            s = affection.add_affection(s, c, r.pair_bonus, "pair", r)
            s, _ = romance.learn_fact(s, c)
        s, _ = clues.give_pair_clue(s, MYSTERY, what["pair"])
        return s
    s = free_actions(p, s, who)
    s = romance.mark_visited(s, who)
    if what == "talk":
        pts = sum(p.answer() for _ in range(r.talk_questions))
        s, passed = romance.resolve_talk(s, CAST, who, pts, r)
        if passed:
            s, _ = romance.learn_fact(s, who)        # she opens up
            s = accept_favor(s, who)
    elif what == "ask":
        s = accept_favor(s, who)
        s = romance.ask_out(s, who, r)
    else:
        s, _ = romance.learn_fact(s, who)
    return s


def night(p, s):
    who = romance.booked_date(s)
    if who is None:
        return s
    quiz = romance.build_quiz(CAST, who, who, s.chars[who].known, seed=s.day, rules=p.rules)
    correct = sum(1 if q["key"] in s.chars[who].known else (p.rng.random() < 1 / 3) for q in quiz)
    s, _ = romance.resolve_date(s, CAST, who, correct, p.rules)
    return s


def run(kind, seed, rules=DEFAULT_RULES, log=False):
    rng = random.Random(seed)
    p = Player(kind, rng, rules)
    s = meet_everyone(new_game(IDS, rules))
    used = {"pair": 0, "talk": 0, "ask": 0, "hang": 0, "idle": 0}
    while not calendar.is_gala_day(s, rules):
        scripted = s.day == 1 or (s.day == 3 and s.slot == 0)
        if s.slot == NIGHT:
            s = night(p, s)
        elif not scripted:
            opts = visit_options(s, p)
            if not opts:
                used["idle"] += 1
            else:
                if kind == "casual":
                    _, lid, who, what = rng.choice(opts)
                else:
                    best = max(o[0] for o in opts)
                    _, lid, who, what = rng.choice([o for o in opts if o[0] == best])
                s = do(p, s, who, what)
                used["pair" if isinstance(what, dict) else what] += 1
                if log:
                    label = what["id"] if isinstance(what, dict) else what
                    print(f"d{s.day:<2} {SLOTS[s.slot]:9} {lid:16} {who or '-':8} {label:20} "
                          f"${s.money:<3} lovers={len(romance.lovers(s, IDS))} clues={len(clues.known_majors(s))}")
        if clues.solved(s, MYSTERY) and clues.TRUTH_FLAG not in s.flags:
            s = evolve(s)
            s.flags.add(clues.TRUTH_FLAG)
        s = calendar.advance(s, rules)
    return s, used


def summarize(kind, runs, rules=DEFAULT_RULES):
    rows, endings = [], {}
    for i in range(runs):
        s, used = run(kind, i, rules)
        rows.append({"lovers": len(romance.lovers(s, IDS)), "clues": len(clues.known_majors(s)),
                     "truth": clues.TRUTH_FLAG in s.flags, "favors": len(favors.done(s, IDS)),
                     "money": s.money, "used": used})
        e = evaluate_ending(s, TELL, IDS, rules)
        endings[e] = endings.get(e, 0) + 1
    mean = lambda k: statistics.mean(r[k] for r in rows)  # noqa: E731
    print(f"\n=== {kind} player, {runs} runs ===")
    print(f"lovers at gala: mean {mean('lovers'):.1f}, min {min(r['lovers'] for r in rows)}, "
          f"max {max(r['lovers'] for r in rows)}; all 7 in {sum(r['lovers'] == 7 for r in rows)}/{runs}")
    print(f"clues: mean {mean('clues'):.1f} of {len(MYSTERY['order'])}; truth in {sum(r['truth'] for r in rows)}/{runs}")
    print(f"truth + all 7 lovers: {sum(r['truth'] and r['lovers'] == 7 for r in rows)}/{runs}")
    print(f"favors done: mean {mean('favors'):.1f}; money left: mean {mean('money'):.0f}")
    used = {k: statistics.mean(r["used"][k] for r in rows) for k in rows[0]["used"]}
    print("day slots used: " + ", ".join(f"{k} {v:.1f}" for k, v in used.items()))
    print("endings if you tell:", dict(sorted(endings.items(), key=lambda kv: -kv[1])))


# ---------------------------------------------------------------------------
# Exhaustive check: the shortest semester a perfect run fits in (DECISIONS.md #80).
# "Perfect" = every talk and every quiz passes. Day 1 and day 3 morning are scripted.

def _present(locs, day, slot, heard):
    """{location: ("pair", pair_id) | ("girls", [ids])} for one slot."""
    pairs, moved, out = {}, set(), {}
    usable = [(lid, loc) for lid, loc in locs.items()
              if loc.get("kind") != "shop" and slot in loc.get("open", SLOTS)]
    for lid, loc in usable:
        for m in loc.get("meetups", ()):
            pid = events.meetup_pair_id(m)
            if m["slot"] == slot and day in m["days"] and pid not in heard:
                pairs[lid] = pid
                moved |= set(m["chars"])
    for lid, loc in usable:
        if lid in pairs:
            out[lid] = ("pair", pairs[lid])
        else:
            girls = [c for c in loc.get("schedule", {}).get(slot, ()) if c not in moved]
            if girls:
                out[lid] = ("girls", girls)
    return out


def perfect_plan(days, locs=None, ids=None):
    """A slot-by-slot plan for 7 lovers + every pair scene in `days` days, or None."""
    from functools import lru_cache
    locs = locs or LOCS
    ids = list(ids or IDS)
    n_pairs = sum(len(loc.get("meetups", ())) for loc in locs.values())
    gala_slot = DEFAULT_RULES.gala_slot

    def scripted(d, si):
        return d == 1 or (d == 3 and si == 0)

    def slots_left(day, si):
        return sum(1 for d in range(day, days + 1) for k in range(NIGHT)
                   if (d, k) >= (day, si) and not (d == days and k >= gala_slot) and not scripted(d, k))

    @lru_cache(maxsize=None)
    def go(day, si, heard, friends, lovers, booked, visited):
        if day == days and si >= gala_slot:
            return () if len(heard) == n_pairs and len(lovers) == len(ids) else None
        if si == NIGHT:
            return go(day + 1, 0, heard, friends, lovers | ({booked} if booked else set()), None, frozenset())
        need_ask = len(ids) - len(lovers) - (1 if booked else 0)
        need = (n_pairs - len(heard)) + (len(ids) - len(friends)) + need_ask
        if need > slots_left(day, si) or need_ask > len(range(day, days)) - (1 if booked else 0):
            return None
        nxt = (day, si + 1)
        if scripted(day, si):
            return go(*nxt, heard, friends, lovers, booked, visited)
        opts = []
        for kind, x in _present(locs, day, SLOTS[si], heard).values():
            if kind == "pair":
                opts.append(("pair " + x, heard | {x}, friends, booked, visited))
                continue
            for g in x:
                if g in visited:
                    continue
                if g not in friends:
                    opts.append(("talk " + g, heard, friends | {g}, booked, visited | {g}))
                elif g not in lovers and booked is None and day < days:
                    opts.append(("ask " + g, heard, friends, g, visited | {g}))
        opts.append(("-", heard, friends, booked, visited))
        for label, h, f, b, v in opts:
            rest = go(*nxt, h, f, lovers, b, v)
            if rest is not None:
                return ((day, SLOTS[si], label),) + rest
        return None

    return go(1, 0, frozenset(), frozenset(), frozenset(), None, frozenset())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--player", default="all")
    ap.add_argument("--log", action="store_true", help="print one perfect run slot by slot")
    ap.add_argument("--solve", action="store_true", help="find the shortest semester a perfect run fits in")
    a = ap.parse_args()
    if a.solve:
        for days in range(5, 15):
            plan = perfect_plan(days)
            print(f"{days} days: {'possible' if plan else 'impossible'}")
            if plan:
                for d, slot, label in plan:
                    print(f"  day {d:<2} {slot:9} {label}")
                return
        return
    if a.log:
        run("perfect", 0, log=True)
        return
    budget = calendar.playable_slots()
    print(f"Semester: {DEFAULT_RULES.semester_days} days, {budget['day']} day slots, {budget['night']} nights "
          f"(minus day 1 and day 3 morning, which are scripted)")
    for kind in (["perfect", "good", "casual"] if a.player == "all" else [a.player]):
        summarize(kind, a.runs)


if __name__ == "__main__":
    main()
