## Event registry (CLAUDE.md §5). Schema: see game/sim/events.py.
## Keep this python block free of Ren'Py calls: tests/conftest.py execs it directly.
##
## "args" are passed to the label: `call expression ev["label"] pass (*ev["args"])`.
## Extra keys the engine ignores but tests check:
##   "introduces": characters this scene introduces (days 1-3 must cover everyone)
##   "route":      which route the event belongs to
##
## Night dates are not map events: the night menu (routes/common/night.rpy)
## offers them, then plays <id>_bonus_date, the quiz, and <id>_confession.

init -3 python:

    EVENTS = []

    # ---------------------------------------------------------------------
    # Common route: prologue and days 1-3 (routes/common/)
    # ---------------------------------------------------------------------
    EVENTS += [
        {"id": "day01_prologue", "label": "day01_prologue", "kind": "story", "forced": True,
         "day_max": 1, "slots": ["morning"], "introduces": ["grace"]},
        # Explore campus: meet everyone else (takes no time; ends when all are met).
        {"id": "day01_explore", "label": "day01_explore", "kind": "story", "forced": True,
         "day_max": 1, "slots": ["afternoon"],
         "introduces": ["claudia", "gemma", "xenia", "lola", "kimi", "shen"]},
        {"id": "day01_dorm", "label": "day01_dorm", "kind": "story", "forced": True,
         "day_max": 1, "slots": ["evening"]},
        {"id": "day03_leaderboard", "label": "day03_leaderboard", "kind": "group", "forced": True,
         "day_min": 3, "day_max": 3, "slots": ["morning"]},
    ]

    # ---------------------------------------------------------------------
    # Character routes (routes/<id>/). The romance beats (DECISIONS.md #75)
    # are driven by her stage in script.rpy, not by events:
    #   visit 2  her questions: three of her <id>_topic_* conversations
    #            (routes/common/romance.rpy). Pass -> friends: <id>_opens_up,
    #            then she offers her favor.
    #   visit 3  ask her out; the date is that night: <id>_bonus_date, the
    #            quiz, and on a win <id>_confession (she's your lover).
    # Hangouts are what you do with her after that (one a day; each teaches
    # you a fact about her).
    # ---------------------------------------------------------------------
    ROUTES = {
        "grace": {"hangouts": ["council_office"], "home": "council_office"},
        "xenia": {"hangouts": ["cafeteria", "observatory_roof"], "home": "observatory_roof"},
        "claudia": {"hangouts": ["claudia_library"], "home": "claudia_library"},
        "gemma": {"hangouts": ["robotics_lab"], "home": "robotics_lab"},
        "shen": {"hangouts": ["library_3f"], "home": "library_3f"},
        "kimi": {"hangouts": ["activities_hall"], "home": "activities_hall"},
        "lola": {"hangouts": ["quad"], "home": "quad"},
    }

    for _cid, _r in ROUTES.items():
        for _loc in _r["hangouts"]:
            EVENTS.append({"id": "%s_hangout_%s" % (_cid, _loc), "label": "%s_hangout" % _cid,
                           "kind": "hangout", "route": _cid, "location": _loc, "chars": [_cid]})

    # ---------------------------------------------------------------------
    # Pair scenes (routes/common/pairs/). Each plays once, when both girls
    # are at the location (see "meetups" in data/locations.rpy). Ids match
    # MYSTERY["pairs"] in data/mystery.rpy.
    # ---------------------------------------------------------------------
    PAIR_SCENES = [
        ("grace_claudia", "council_office", ["grace", "claudia"]),
        ("grace_shen", "library_3f", ["grace", "shen"]),
        ("claudia_gemma", "claudia_library", ["claudia", "gemma"]),
        ("gemma_kimi", "robotics_lab", ["gemma", "kimi"]),
        ("xenia_kimi", "observatory_roof", ["xenia", "kimi"]),
        ("xenia_lola", "cafeteria", ["xenia", "lola"]),
        ("lola_shen", "quad", ["lola", "shen"]),
    ]
    # No pair scenes until you've met everyone (all are met on day 1).
    for _pid, _loc, _chars in PAIR_SCENES:
        EVENTS.append({"id": "pair_" + _pid, "label": "pair_" + _pid, "kind": "pair",
                       "location": _loc, "chars": list(_chars), "pair": _pid,
                       "requires_flags": ["met_" + c for c in ROUTES]})
