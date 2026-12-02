## Achievements (CLAUDE.md §6.4). Persist across playthroughs.
## Conditions for most of these live in game/sim/achievements.py.
## Keep the python block free of Ren'Py calls: tests can exec it.
## Registration with Ren'Py's achievement system happens in sim_bridge.rpy.

init -3 python:

    # Order here is display order on the phone. "secret" hides the description until earned.
    ACHIEVEMENTS = {
        "first_day":         {"name": "Orientation",           "desc": "Survive your first day at the Academy."},
        "all_met":           {"name": "Full Roster",           "desc": "Meet all seven of them."},
        "first_gift":        {"name": "Thoughtful",            "desc": "Give someone a gift."},
        "loved_gift":        {"name": "Nailed It",             "desc": "Give someone one of her special gifts."},
        "first_friend":      {"name": "Past the Small Talk",   "desc": "Answer her questions well enough to become friends."},
        "first_lover":       {"name": "It's Official",         "desc": "Win a date and become someone's lover."},
        "first_favor":       {"name": "Favor Granted",         "desc": "Finish someone's favor."},
        "all_favors":        {"name": "Campus Fixer",          "desc": "Finish all seven favors in one semester."},
        # One per favor. PLACEHOLDER names.
        "favor_grace":       {"name": "Shipped It",            "desc": "Do Grace's favor."},
        "favor_xenia":       {"name": "Dared",                 "desc": "Do Xenia's favor.", "secret": True},
        "favor_claudia":     {"name": "Special Delivery",      "desc": "Do Claudia's favor."},
        "favor_gemma":       {"name": "Citation Needed",       "desc": "Do Gemma's favor."},
        "favor_shen":        {"name": "Peer Review",           "desc": "Do Shen's favor."},
        "favor_kimi":        {"name": "Nap Time",              "desc": "Do Kimi's favor."},
        "favor_lola":        {"name": "Behind the Scenes",     "desc": "Do Lola's favor."},
        # One per girl: give her one of her special gifts. PLACEHOLDER names.
        "right_gift_grace":   {"name": "Blank Page",           "desc": "Give Grace one of her special gifts.", "secret": True},
        "right_gift_xenia":   {"name": "Starstruck",           "desc": "Give Xenia one of her special gifts.", "secret": True},
        "right_gift_claudia": {"name": "Sealed With Care",     "desc": "Give Claudia one of her special gifts.", "secret": True},
        "right_gift_gemma":   {"name": "Finished Project",     "desc": "Give Gemma one of her special gifts.", "secret": True},
        "right_gift_shen":    {"name": "Deep Dive",            "desc": "Give Shen one of her special gifts.", "secret": True},
        "right_gift_kimi":    {"name": "First Place",          "desc": "Give Kimi one of her special gifts.", "secret": True},
        "right_gift_lola":    {"name": "No Filter",            "desc": "Give Lola one of her special gifts.", "secret": True},
        "hit_a_nerve":       {"name": "Hit a Nerve",           "desc": "Find someone's deal-breaker the hard way.", "secret": True},
        "friend_zoned":      {"name": "Strictly Platonic",     "desc": "Lock yourself out of a romance.", "secret": True},
        "first_clue":        {"name": "Case Opened",           "desc": "Overhear your first clue."},
        "truth_known":       {"name": "Whole Life a Lie",      "desc": "Find out what you really are.", "secret": True},
        "first_ending":      {"name": "Gala Night",            "desc": "Reach any ending."},
        "unfinished_ending": {"name": "Keep Dancing",          "desc": "Reach the gala without knowing the truth."},
        "complete_ending":   {"name": "Heartthrob",            "desc": "Tell the truth with all seven as your lovers.", "secret": True},
        "exiled_ending":     {"name": "Expelled",              "desc": "Tell the truth with no one on your side.", "secret": True},
        "lie_ending":        {"name": "Passing",               "desc": "Know the truth and say nothing.", "secret": True},
        "all_mono":          {"name": "Every One of Them",     "desc": "See all seven Monogamous endings."},
        "completionist":     {"name": "Valedictorian",         "desc": "See every ending."},
    }
