"""Tunable numbers for every system, in one place.

Ren'Py code can build a custom Rules(...) and pass it through, so balancing
never means editing logic. Values here were tuned with scripts/pacing_sim.py
(see DECISIONS.md).

Romance (CLAUDE.md §6.1, DECISIONS.md #75):
  visit 1  meet her (day 1, a set scene)
  visit 2  she asks three questions; answers in a style she likes score points.
           baseline + points >= friends_needed  ->  friends
  visit 3  ask her out; the date is that night. Her quiz scores points.
           baseline + points >= lover_needed    ->  lover
Her "baseline" (CharState.affection) is a head start: gifts and hearing her
pair scenes raise it, favors aimed at her and deal-breakers lower it.
"""

from dataclasses import dataclass

# Morning/afternoon/evening are for the campus map; night is for dates only.
SLOTS = ("morning", "afternoon", "evening", "night")
DAY_SLOTS = SLOTS[:3]
NIGHT = 3

STAGES = ("none", "friends", "lover")


@dataclass(frozen=True)
class Rules:
    semester_days: int = 14            # the gala is the evening (and night) of this day
    gala_slot: int = 2                 # index into SLOTS; 2 = evening of the last day
    start_affection: int = 0           # baseline at the start
    max_affection: int = 100

    # Visit 2: three questions. Points per answer, by her affinity for its style.
    talk_questions: int = 3
    answer_liked: int = 10             # a style she likes (affinity > 0)
    answer_neutral: int = 0
    answer_disliked: int = -5          # a style she dislikes (affinity < 0)
    # Points needed = base + per_difficulty * her difficulty (5..8)
    friends_base: int = 5
    friends_per_difficulty: int = 2    # 15 (difficulty 5) .. 21 (difficulty 8)

    # Visit 3 -> night date: a quiz about her.
    quiz_len: int = 3
    quiz_right: int = 10
    lover_base: int = 0
    lover_per_difficulty: int = 3      # 15 (difficulty 5) .. 24 (difficulty 8)

    # Baseline changes
    pair_bonus: int = 5                # each girl in a pair scene you overhear
    gift_loved: int = 10               # one of her special gifts
    gift_liked: int = 4
    gift_neutral: int = 0
    gift_disliked: int = -5

    # Deal-breakers
    dealbreaker_drop: int = 10
    dealbreaker_lock_hits: int = 2     # nth offense locks her romance

    # Money: the start buys about four special gifts; favors pay for the rest.
    start_money: int = 80
    favor_pay: int = 20

    # Mystery
    clue_layer: bool = True

    # Gala endings (lovers among the main cast, when you tell the truth)
    good_truth_min: int = 4
    bad_truth_min: int = 2


DEFAULT_RULES = Rules()
