## Gift giving (CLAUDE.md §6.3). Giving a gift is a free action when you
## visit someone: it doesn't use up the time slot. Gifts raise her head start
## (baseline); her special gifts ("loved" in cast.rpy) raise it most.

label offer_gift(cid):
    $ _cn = cname(cid)
    menu:
        "Give [_cn] a gift first?"
        "Give her a gift":
            call give_gift_flow(cid)
        "Not now":
            pass
    return


label give_gift_flow(cid):
    $ cn = cname(cid)
    call screen gift_picker(cid)
    $ gid = _return
    if gid not in SHOP:
        return

    if not sim_gifts.can_give(gs, cid, gid):
        "You've already given [cn] something today."
        return
    $ kind = sim_gifts.reaction(CAST, cid, gid)
    $ before = gs.chars[cid].affection
    $ gs = sim_gifts.give(gs, CAST, cid, gid, RULES)
    $ last_delta = gs.chars[cid].affection - before
    $ notify_delta(cid, last_delta)
    $ grant("first_gift")
    $ check_achievements()
    # PLACEHOLDER: per-character gift reactions
    if kind == "loved":
        $ grant("loved_gift")
        "[cn]'s whole face lights up. It's exactly her. (One of her special gifts.)"
    elif kind == "liked":
        "[cn] smiles. Good pick."
    elif kind == "disliked":
        "[cn] takes it politely, but... that one missed."
    else:
        "[cn] thanks you. It's a nice, if generic, gesture."
    return
