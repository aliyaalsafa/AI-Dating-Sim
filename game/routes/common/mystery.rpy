## Mystery: the secret Turing test (CLAUDE.md §6.5): the hook and the clues
## that pair scenes give away (DECISIONS.md #75).
## Data: game/data/mystery.rpy. Rules: game/sim/clues.py.
## PLACEHOLDER: all dialogue in this file is placeholder for the owner to rewrite.

init python:

    def mystery_on():
        return RULES.clue_layer

    def mystery_progress():
        return len(sim_clues.known_majors(store.gs)), len(MYSTERY["order"])

default persistent.seen_case_tutorial = False
default case_new = False


## Day 1 evening: the second envelope starts the mystery.
label mystery_hook:
    if not mystery_on():
        return
    # PLACEHOLDER: mystery hook (in layer 2, Ada wrote this note)
    "There's a second envelope under the first one. Plain white. Typed, not written."
    "{i}Each of them holds one piece of why you're here. They won't tell you. Listen when they think you can't hear. — A friend{/i}"
    $ set_flag(sim_clues.STARTED_FLAG)
    "(A new tab has appeared on your phone: Case.)"
    return


## End of every pair scene (routes/common/pairs/): one girl lets the other's
## secret slip, and that girl's major clue is saved to the Case tab. Both girls
## warm to you (a head start), and you learn something about each.
label pair_done(pid):
    $ _pair = sim_clues.pair_by_id(MYSTERY, pid)
    python:
        for _c in _pair["chars"]:
            bump(_c, RULES.pair_bonus, "pair")
    if mystery_on():
        $ _speaker, _slip = _pair["slip"]
        $ renpy.say(CHAR[_speaker], _slip)
        $ gs, _new = sim_clues.give_pair_clue(gs, MYSTERY, pid)
        if _new:
            $ _name = MYSTERY["major"][_new]["name"]
            $ case_new = True
            $ sfx("phone")
            "(That stays with you. Saved to your phone's Case tab: {b}[_name]{/b}.)"
            if not persistent.seen_case_tutorial:
                $ persistent.seen_case_tutorial = True
                "(Every pair scene gives away one of their secrets. Find all seven and you'll know why you're really here.)"
                menu:
                    "Open the Case tab":
                        call screen phone(tab="case", called=True)
                    "Later":
                        pass
    python:
        for _c in _pair["chars"]:
            learn_fact(_c)
    if mystery_on() and sim_clues.solved(gs, MYSTERY) and not sim_clues.knows_truth(gs):
        call truth_reveal
        $ set_flag(sim_clues.TRUTH_FLAG)
    $ check_achievements()
    return
