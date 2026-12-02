## Entry point and main loop (CLAUDE.md §5).
##
## Morning, afternoon, evening: a scripted ("forced") scene if one is due,
## otherwise the campus map. Night: dates only (routes/common/night.rpy).
## The day ends with the phone recap. The last day's evening is the gala.

label start:
    $ gs = sim_state.new_game(CAST.keys(), RULES)
    jump day_loop


label day_loop:
    show screen hud

    while not sim_cal.is_gala_day(gs, RULES):

        $ fev = sim_ev.pick_forced(EVENTS, gs)

        if fev is not None:
            $ gs = sim_ev.mark_seen(gs, fev)
            $ scene_music(fev.get("location"), fev)
            call expression fev["label"] pass (*fev.get("args", []))

        elif sim_cal.is_night(gs):
            call night_phase

        else:
            if gs.day == 2 and gs.slot == 0 and not has_flag("tut_day2"):
                $ set_flag("tut_day2")
                # PLACEHOLDER: day 2 orientation line
                "(Day 2. Campus is yours now. Spend time with whoever you like.)"
                "(When two girls are in the same place, the map marks them {b}Together{/b}. Go listen in: whatever you overhear gets saved to the Case tab on your phone.)"
            # The store takes no time: shop, then pick where to actually go.
            $ loc = None
            while loc is None:
                call screen campus_map
                $ loc = _return
                if LOCATIONS[loc].get("kind") == "shop":
                    $ scene_music(loc)
                    scene expression "bg " + loc
                    call screen gift_shop
                    $ loc = None

            scene expression "bg " + loc
            with dissolve
            call visit_location(loc)

        $ check_achievements()

        if sim_cal.is_last_slot(gs):
            call screen day_recap
            if gs.day == 1:
                $ grant("first_day")

        $ gs = sim_cal.advance(gs, RULES)
        if gs.slot == 0:
            $ sfx("new_day")

    jump gala


## One visit to a map location.
##   - A pair scene plays if both girls are here and it's unheard.
##   - Otherwise pick whom to talk to (if more than one). Free actions first
##     (favors aimed at her, a gift), then one main conversation with her a
##     day, by her stage (routes/common/romance.rpy):
##       stranger -> her questions; friends -> ask her out; lover -> hang out.
label visit_location(loc):
    $ ev = sim_ev.pick_event(EVENTS, gs, LOCATIONS, loc)
    if ev is not None and ev["kind"] == "pair":
        $ scene_music(loc, ev)
        call play_event(ev)
        return

    $ here = sim_ev.present(LOCATIONS, loc, gs)
    if not here:
        if ev is not None:
            $ scene_music(loc, ev)
            call play_event(ev)
        else:
            $ scene_music(loc)
            "Nobody's around. You enjoy a quiet moment to yourself."
        return

    $ who = here[0]
    if len(here) > 1:
        $ who = renpy.display_menu([("Talk to %s" % cname(c), c) for c in here])

    $ ev = sim_ev.pick_event(EVENTS, gs, LOCATIONS, loc, focus=who)
    $ scene_music(loc, ev)
    $ _cn = cname(who)

    call free_actions(who)

    if sim_rom.visited_today(gs, who):
        "[_cn] waves, but you've already spent time together today. Maybe tomorrow."
        return
    $ gs = sim_rom.mark_visited(gs, who)

    if sim_rom.can_talk(gs, who):
        call friend_talk(who)
    elif gs.chars[who].stage == "friends" and not gs.chars[who].romance_locked:
        call friends_visit(who, ev)
    elif ev is not None:
        call play_event(ev)
    else:
        "You and [_cn] talk for a while."
        $ learn_fact(who)
    return


## Plays an event, then the bookkeeping every event shares.
label play_event(ev):
    $ gs = sim_ev.mark_seen(gs, ev)
    call expression ev["label"] pass (*ev.get("args", []))
    if ev["kind"] == "hangout":
        $ learn_fact(ev["route"])
    return
