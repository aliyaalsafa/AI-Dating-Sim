## Romance beats shared by every girl (CLAUDE.md §6.1, DECISIONS.md #75).
##   visit 1  meet her (day 1, routes/common/meet.rpy)
##   visit 2  friend_talk: three of her <id>_topic_* conversations. Answers in
##            a style she likes score points (see `choose` in sim_bridge.rpy).
##            Head start + points >= what she needs -> friends: <id>_opens_up,
##            then she offers her favor.
##   visit 3  friends_visit: ask her out. The date is that night (night.rpy).
## Favors are done on a visit to their target (free_actions), like gifts.
## PLACEHOLDER: all dialogue in this file is placeholder for the owner to rewrite.

init python:

    def topic_labels(cid):
        """Her conversation topics (<id>_topic_*), in a stable order."""
        return sorted(l for l in renpy.get_all_labels() if l.startswith(cid + "_topic_"))

    def head_start(cid):
        return store.gs.chars[cid].affection

default talk_cid = None
default talk_points = 0


## Free actions on any visit, before the main conversation: favors aimed at
## her, then a gift. Neither uses up the time slot.
label free_actions(cid):
    $ _cn = cname(cid)
    $ _givers = sim_fav.pending_for(gs, CAST, cid)
    if _givers or (gs.inventory and gs.chars[cid].last_gift_day != gs.day):
        $ renpy.show((cid, "neutral"), at_list=[center])
        with dissolve
    while _givers:
        $ _g = _givers.pop(0)
        $ _act = CAST[_g]["favor"]["action"]
        menu:
            "[_act]":
                call do_favor(_g)
            "Not now":
                pass
    if gs.inventory and gs.chars[cid].last_gift_day != gs.day:
        call offer_gift(cid)
    return


label do_favor(giver):
    $ _fav = CAST[giver]["favor"]
    $ _target = _fav["target"]
    $ _before = gs.chars[_target].affection
    $ gs = sim_fav.complete(gs, CAST, giver, RULES)
    $ notify_delta(_target, gs.chars[_target].affection - _before)
    $ _line = _fav["done"]
    "[_line]"
    $ sfx("achievement")
    $ _gn = cname(giver)
    "(Favor done for [_gn]. +$[RULES.favor_pay].)"
    $ check_achievements()
    return


label favor_offer(cid):
    $ _cn = cname(cid)
    $ _desc = CAST[cid]["favor"]["desc"]
    $ renpy.show((cid, "neutral"), at_list=[center])
    # PLACEHOLDER
    $ renpy.say(CHAR[cid], "Hey. Can I ask you a favor? You don't have to.")
    "{b}[_cn]'s favor:{/b} [_desc]"
    menu:
        "\"Sure, I'll do it.\"":
            $ gs = sim_fav.offer(gs, cid)
            "(Favor accepted. You'll get the chance next time you talk to whoever it's about. It pays $[RULES.favor_pay].)"
        "\"Maybe another time.\"":
            $ renpy.say(CHAR[cid], "No pressure. The offer stands.")
    return


## Visit 2: her questions.
label friend_talk(cid):
    $ _cn = cname(cid)
    $ _need = sim_rom.friends_needed(CAST, cid, RULES)
    $ _base = head_start(cid)
    $ renpy.show((cid, "neutral"), at_list=[center])
    with dissolve
    # PLACEHOLDER
    "[_cn] is in a talkative mood. She wants to get to know you. Answer the way she'd like."
    "(She needs [_need] points to call you a friend. Your head start: [_base].)"
    $ talk_cid = cid
    $ talk_points = 0
    $ _topics = topic_labels(cid)
    $ _start = sim_state.count(gs, cid + ".hangouts")
    $ _qi = 0
    while _qi < RULES.talk_questions and _topics:
        call expression _topics[(_start + _qi) % len(_topics)]
        $ _qi += 1
    $ gs = sim_state.incr(gs, cid + ".hangouts", _qi)
    $ talk_cid = None
    $ gs, _passed = sim_rom.resolve_talk(gs, CAST, cid, talk_points, RULES)
    $ _total = _base + talk_points
    "(Head start [_base] + answers [talk_points] = [_total] of [_need].)"
    if _passed:
        $ sfx("achievement")
        call expression cid + "_opens_up"
        "(You and [_cn] are friends now. Visit her again on another day to ask her out.)"
        if sim_fav.can_offer(gs, CAST, cid):
            call favor_offer(cid)
    else:
        $ _line = CAST[cid]["lines"]["talk_fail"]
        $ renpy.say(CHAR[cid], _line)
        "(Try again another day. A gift she loves, or overhearing her with someone, gives you a head start.)"
    $ renpy.hide(cid)
    with dissolve
    $ check_achievements()
    return


## Visit 3 and after, while you're friends: ask her out (one date a night).
label friends_visit(cid, ev):
    $ _cn = cname(cid)
    $ renpy.show((cid, "neutral"), at_list=[center])
    if sim_fav.can_offer(gs, CAST, cid):
        call favor_offer(cid)
    $ _booked = sim_rom.booked_date(gs)
    if _booked == cid:
        "You're already seeing [_cn] tonight. She pretends to be very busy so she doesn't look excited."
    elif sim_rom.can_ask_out(gs, cid, RULES):
        menu:
            "Ask [_cn] out tonight":
                call ask_out(cid)
                return
            "Just hang out":
                pass
    elif _booked:
        $ _bn = cname(_booked)
        "You'd ask [_cn] out, but you already have plans tonight with [_bn]."
    elif gs.day >= RULES.semester_days:
        "Tonight is the gala. Whatever you ask her, ask it there."
    if ev is not None:
        call play_event(ev)
    else:
        "You and [_cn] talk for a while."
        $ learn_fact(cid)
    $ renpy.hide(cid)
    with dissolve
    return


label ask_out(cid):
    $ _cn = cname(cid)
    $ gs = sim_rom.ask_out(gs, cid, RULES)
    $ renpy.show((cid, "neutral"), at_list=[center])
    with dissolve
    # PLACEHOLDER
    "You ask [_cn] if she's free tonight."
    $ _line = CAST[cid]["lines"]["ask_yes"]
    $ renpy.say(CHAR[cid], _line)
    $ _need = sim_rom.lover_needed(CAST, cid, RULES)
    $ _base = head_start(cid)
    "(Date tonight. She'll quiz you on how well you know her: she needs [_need] points, and your head start is [_base]. Each right answer is worth [RULES.quiz_right].)"
    $ renpy.hide(cid)
    with dissolve
    return
