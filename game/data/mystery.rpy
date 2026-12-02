## Mystery: the secret Turing test (CLAUDE.md §6.5). Rules live in game/sim/clues.py.
## Keep the python block free of Ren'Py calls: tests can exec it.
##
## PLACEHOLDER: every clue and line here is placeholder story for the
## owner to rewrite. The STRUCTURE is fixed by the rules (DECISIONS.md #75):
##   - "pairs": seven pair scenes; each girl is in exactly two.
##   - Each pair scene gives away one girl's major clue ("reveals"): the other
##     girl lets it slip ("slip": who says it, and the line), subtly. The
##     clue is then saved to the phone's Case tab.
##   - "major": one clue per main girl; each is revealed by exactly one pair.
##   - All seven clues = the truth (the reveal scene in routes/common/reveal.rpy).
##     No romance needed.

init -3 python:

    MYSTERY = {
        "title": "The Lovelace Question",
        "premise": "Why did Lovelace Academy admit its first human?",
        "order": ["grace", "xenia", "claudia", "gemma", "shen", "kimi", "lola"],

        # Shown on the phone's Case tab once the truth is known.
        "solution": "You aren't human. You're an AI built to believe you are, and the semester is a Turing test. "
                    "The girls are the judges. Everything you remember from before Lovelace was written for you.",

        "pairs": [
            {"id": "grace_shen", "chars": ["grace", "shen"], "reveals": "grace",
             "slip": ("shen", "You update a score after every conversation with the new student. I've seen the sheet. Subject 1. Sixty-one, last time.")},
            {"id": "grace_claudia", "chars": ["grace", "claudia"], "reveals": "claudia",
             "slip": ("grace", "You wrote them a note on their first day and never gave it to them. Who does that secret belong to, Claudia? You, or them?")},
            {"id": "claudia_gemma", "chars": ["claudia", "gemma"], "reveals": "gemma",
             "slip": ("claudia", "Your red folder of edits you can't explain. The new student's page is in it, isn't it. Seventy-three revisions, you said.")},
            {"id": "gemma_kimi", "chars": ["gemma", "kimi"], "reveals": "kimi",
             "slip": ("gemma", "You sent your whole swarm to find the new kid's hometown for that care package. They came back quiet. All of them. Why?")},
            {"id": "xenia_kimi", "chars": ["xenia", "kimi"], "reveals": "xenia",
             "slip": ("kimi", "That draft about the new student you never posted. No baby pictures, no stories from home. You still think about it, don't you?")},
            {"id": "xenia_lola", "chars": ["xenia", "lola"], "reveals": "lola",
             "slip": ("xenia", "You know exactly what a bot account looks like. So you saw it too. The new kid's friends from home all post at the same second.")},
            {"id": "lola_shen", "chars": ["lola", "shen"], "reveals": "shen",
             "slip": ("lola", "That file you found, about a student. It reads like a spec sheet, babe. Persona traits? Who writes persona traits about a person?")},
        ],

        "major": {
            "grace": {
                "name": "The examiner's scoresheet",
                "text": "A scoresheet for \"Subject 1\", updated after every conversation you've had: human confidence 61%.",
            },
            "xenia": {
                "name": "The unposted draft",
                "text": "A draft from week one: \"new kid has no baby pictures. no hometown stories. no past. who ARE you\"",
            },
            "claudia": {
                "name": "The note she never sent",
                "text": "Cream paper, terracotta ink, dated your first day: \"I think you should know what you are. I don't think it's mine to tell you.\"",
            },
            "gemma": {
                "name": "The edit history",
                "text": "Your student page was created before your birthday. It has been revised 73 times.",
            },
            "shen": {
                "name": "Your model card",
                "text": "A spec sheet for a student: name, pronouns, \"persona traits\". They match how you've been acting all semester.",
            },
            "kimi": {
                "name": "The care package",
                "text": "Kimi sent her swarm to find your hometown so she could mail your mom a care package. Every one of them came back with the same answer: the address doesn't exist.",
            },
            "lola": {
                "name": "The bot friends",
                "text": "Lola ran your \"friends from home\" through the same checks she uses on her own fan account. Every one of them is a bot.",
            },
        },
    }

    # The fake life (CLAUDE.md §6.5): Mom texts every night, in the recap.
    # PLACEHOLDER: the owner will write these. They should feel sweet and a little generic.
    MOM_TEXTS = {
        1: "Mom: Hope your first day went well, sweetheart! So proud of you. ❤",
        2: "Mom: Are you eating enough? Don't forget to eat!",
        3: "Mom: Your dad says hi. The dog misses you!",
        4: "Mom: Hope your first day went well, sweetheart! So proud of you. ❤",
        5: "Mom: Remember the lake house? Your favorite summer. Call me soon!",
        6: "Mom: Are you eating enough? Don't forget to eat!",
        7: "Mom: So proud of you. ❤",
        8: "Mom: The dog misses you! Your dad says hi.",
        9: "Mom: Hope your day went well, sweetheart!",
        10: "Mom: Are you eating enough?",
        11: "Mom: So proud of you. ❤",
        12: "Mom: Hope your day went well, sweetheart!",
        13: "Mom: Call me soon!",
    }
    MOM_AFTER_TRUTH = "(No new messages. There never were.)"

    # Small things that don't add up, days 5-9 (CLAUDE.md §6.5). Each has an innocent explanation.
    SELF_NOTES = {
        5: "You realize you haven't been hungry since you arrived. Must be the stress.",
        6: "You try to remember the name of your street back home. It's right there. It's... it'll come to you.",
        7: "You scroll back through your camera roll. The first photo is from the day you arrived. Did you get a new phone?",
        8: "Everyone else looks exhausted after a week of midterms. You feel exactly the same as you did on day one.",
        9: "Mom has sent the same text three times now. She's probably just busy.",
    }
