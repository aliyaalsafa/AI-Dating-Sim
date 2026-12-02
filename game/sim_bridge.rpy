## Glue between Ren'Py and the pure-Python rules in game/sim/.
## Every helper replaces `gs` with a new state object, which keeps rollback and
## saves correct (see game/sim/state.py).

init -2 python:

    import sim
    from sim import achievements as sim_ach
    from sim import affection as sim_aff
    from sim import calendar as sim_cal
    from sim import clues as sim_clues
    from sim import endings as sim_end
    from sim import events as sim_ev
    from sim import favors as sim_fav
    from sim import gifts as sim_gifts
    from sim import romance as sim_rom
    from sim import state as sim_state
    from sim.rules import DEFAULT_RULES as RULES, SLOTS
    from sim.styles import STYLES

    SLOT_LABELS = {"morning": "Morning", "afternoon": "Afternoon", "evening": "Evening", "night": "Night"}
    STAGE_LABELS = {"none": "", "friends": "Friends", "lover": "Lover"}
    FACT_LABELS = {"likes": "Likes", "dislikes": "Dislikes", "place": "Favorite place",
                   "item": "Favorite thing", "symbol": "Symbol"}

    # Choice badges (CLAUDE.md §6.2). Glyphs verified present in DejaVu Sans.
    STYLE_BADGES = {
        "structured": ("☰", "#3f7cc4"),
        "honest":     ("◆", "#2e8b57"),
        "irreverent": ("☄", "#d9480f"),
        "concise":    ("▸", "#1f3a68"),
        "curious":    ("?", "#7b4dff"),
        "warm":       ("☀", "#e8a400"),
        "practical":  ("⚙", "#6b6b6b"),
        "pry":        ("◎", "#b0306a"),
    }

    def slot_label():
        return SLOT_LABELS[SLOTS[store.gs.slot]]

    def recap_totals():
        """{cid: (head-start change, new stage or None)} for tonight's recap."""
        totals = {}
        for cid, d, reason in store.gs.day_log:
            delta, stage = totals.get(cid, (0, None))
            if reason in ("friends", "lover"):
                stage = reason
            totals[cid] = (delta + d, stage)
        return dict((c, v) for c, v in totals.items() if v[0] or v[1])

    def cname(cid):
        return CAST_NAMES[cid]["name"]

    def notify_delta(cid, delta):
        if delta:
            sfx("affection_up" if delta > 0 else "affection_down")
            renpy.notify("%s  %s%d ♥" % (cname(cid), "+" if delta > 0 else "", delta))

    def choose(cid, base=0, style=None):
        """A tagged dialogue choice (CLAUDE.md §6.2, DECISIONS.md #75).

        During her questions (routes/common/romance.rpy) the answer scores
        points by her affinity for its style. Anywhere else it's flavor: only
        gifts, pair scenes, favors and deal-breakers move her head start.
        `base` is kept so existing scenes don't change; it isn't used.
        """
        if store.talk_cid != cid:
            store.last_delta = 0
            return
        pts = sim_aff.answer_points(CAST, cid, style, RULES)
        store.talk_points += pts
        store.last_delta = pts
        if pts > 0:
            sfx("affection_up")
            renpy.notify("%s liked that  +%d" % (cname(cid), pts))
        elif pts < 0:
            sfx("affection_down")
            renpy.notify("%s didn't like that  %d" % (cname(cid), pts))
        else:
            renpy.notify("%s: no reaction  +0" % cname(cid))

    def bump(cid, delta, reason=""):
        before = store.gs.chars[cid].affection
        store.gs = sim_aff.add_affection(store.gs, cid, delta, reason, RULES)
        store.last_delta = store.gs.chars[cid].affection - before
        notify_delta(cid, store.last_delta)

    def hit_dealbreaker(cid):
        before = store.gs.chars[cid].affection
        store.gs = sim_aff.dealbreaker(store.gs, CAST, cid, RULES)
        store.last_delta = store.gs.chars[cid].affection - before
        store.gs = sim_state.reveal(store.gs, cid, "dislikes")
        notify_delta(cid, store.last_delta)

    def has_flag(flag):
        return flag in store.gs.flags

    def set_flag(flag):
        store.gs = sim_state.set_flag(store.gs, flag)

    def reveal(cid, key):
        store.gs = sim_state.reveal(store.gs, cid, key)

    def post(text):
        """Add an @x_unfiltered post to the phone feed."""
        s = sim_state.evolve(store.gs)
        s.feed.append({"day": s.day, "text": text})
        store.gs = s

    def learn_fact(cid):
        """Reveal the next unknown fact about her (shown on the phone, asked in her date quiz)."""
        store.gs, key = sim_rom.learn_fact(store.gs, cid)
        if key:
            renpy.notify("Learned: %s's %s" % (cname(cid), FACT_LABELS[key].lower()))

    def earn(amount, why=""):
        s = sim_state.evolve(store.gs)
        s.money += amount
        store.gs = s
        sfx("achievement")
        renpy.notify("+$%d%s" % (amount, (" (%s)" % why) if why else ""))

    def lovers():
        return sim_rom.lovers(store.gs, CAST.keys())

    def shop_order():
        """Store stock alphabetically, so the list doesn't give away whose gift is whose."""
        def key(kv):
            name = kv[1]["name"].lower()
            for art in ("a ", "an ", "the "):
                if name.startswith(art):
                    name = name[len(art):]
            return name
        return sorted(SHOP.items(), key=key)

    def buy_gift(gid):
        store.gs = sim_gifts.buy(store.gs, SHOP, gid)
        renpy.notify("Bought: " + SHOP[gid]["name"])

    def grant(aid):
        if aid not in persistent.achievements:
            persistent.achievements.add(aid)
            achievement.grant(aid)
            sfx("achievement")
            renpy.notify("Achievement: " + ACHIEVEMENTS[aid]["name"])

    def check_achievements():
        """Grant every state-derived achievement that now holds (game/sim/achievements.py)."""
        for aid in sorted(sim_ach.earned(store.gs, CAST.keys(), persistent.endings_seen)):
            if aid in ACHIEVEMENTS:
                grant(aid)

    def endings_progress():
        return sim_ach.endings_progress(CAST.keys(), persistent.endings_seen)

    for _aid in ACHIEVEMENTS:
        achievement.register(_aid)

    def location_bg(lid):
        loc = LOCATIONS[lid]
        return placeholder_bg(loc["name"], loc["color"], loc.get("text_color", "#3a164099"))

default gs = None
default last_delta = 0
default persistent.show_style_icons = True
default persistent.achievements = set()
default persistent.endings_seen = set()

screen style_badge(ps):
    frame:
        background Transform(Frame("gui/theme/badge.png", 26, 22, 26, 22), matrixcolor=TintMatrix(STYLE_BADGES[ps][1]))
        padding (18, 4, 18, 7)
        yalign 0.5
        text "%s %s" % (STYLE_BADGES[ps][0], ps) size 24 color "#ffffff" bold True outlines [(2, "#00000040", 0, 1)]
