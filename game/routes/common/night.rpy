## Night: dates only (CLAUDE.md §5, DECISIONS.md #75).
## Ask a friend out during the day (routes/common/romance.rpy) and the date
## plays tonight at her favorite place: <id>_bonus_date (the first time), then
## a quiz about her. Head start + right answers >= what she needs and
## <id>_confession plays: she's your lover. Otherwise, ask again another day.
## The quiz stands in for the date minigame until that's designed.
## PLACEHOLDER: all dialogue in this file is placeholder for the owner to rewrite.

label night_phase:
    $ _who = sim_rom.booked_date(gs)
    if _who is None:
        scene bg dorm
        with dissolve
        # PLACEHOLDER
        "Night falls. No date tonight, so you turn in early."
        return
    call night_date(_who)
    return


label night_date(cid):
    $ _cn = cname(cid)
    $ _home = CAST[cid]["home"]
    $ scene_music(_home)
    scene expression "bg " + _home
    with fade
    if gs.chars[cid].dates == 0:
        call expression cid + "_bonus_date"
    else:
        $ renpy.show((cid, "neutral"), at_list=[center])
        with dissolve
        # PLACEHOLDER
        "[_cn] agreed to a second try. She's pretending she isn't nervous. So are you."
    call date_quiz(cid)
    if _return:
        $ sfx("achievement")
        call expression cid + "_confession"
        $ _cn = cname(cid)
        "(You and [_cn] are lovers now.)"
        $ check_achievements()
    else:
        $ renpy.show((cid, "neutral"), at_list=[center])
        # PLACEHOLDER
        "[_cn] laughs it off, but you can tell she hoped you'd know her better by now."
        "(Learn more about her, or give her a gift she loves, then ask her out again another day.)"
    $ renpy.hide(cid)
    with dissolve
    return


## Returns True if she becomes your lover.
label date_quiz(cid):
    $ _cn = cname(cid)
    $ _quiz = sim_rom.build_quiz(CAST, cid, _cn, gs.chars[cid].known, seed=gs.day * 31 + len(cid), rules=RULES)
    $ _correct = 0
    $ _qi = 0
    $ _base = head_start(cid)
    $ _need = sim_rom.lover_needed(CAST, cid, RULES)
    $ renpy.show((cid, "neutral"), at_list=[center])
    # PLACEHOLDER
    $ renpy.say(CHAR[cid], "Okay. Pop quiz. How well do you actually know me?")
    while _qi < len(_quiz):
        $ _q = _quiz[_qi]
        $ narrator(_q["prompt"], interact=False)
        $ _pick = renpy.display_menu([(o, o) for o in _q["options"]])
        if _pick == _q["answer"]:
            $ _correct += 1
            "She grins. Right."
        else:
            $ _ans = _q["answer"]
            "She winces. It's \"[_ans]\"."
        $ _qi += 1
    $ gs, _passed = sim_rom.resolve_date(gs, CAST, cid, _correct, RULES)
    $ _total = _base + _correct * RULES.quiz_right
    "([_correct] of [RULES.quiz_len] right. Head start [_base] + answers = [_total] of [_need].)"
    return _passed
