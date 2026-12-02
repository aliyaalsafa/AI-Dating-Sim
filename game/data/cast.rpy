## Character data (CLAUDE.md §4, §6). Favorites come from the owner's character bible.
## "gifts": "loved" are her one or two special gifts in the store (the player
## has to work out whose is whose). Gifts raise her baseline (DECISIONS.md #75).
## "favor": an optional side quest, offered once you're friends. One task done
## on a visit to "target"; pays money and changes the target's baseline.
## "lines": short per-girl lines for the shared romance scenes. Favorites feed the date quiz.
## Display names live in config_names.rpy; this file is mechanics + flavor.
##
## Keep this python block free of Ren'Py calls: tests/conftest.py execs it directly.

init -3 python:

    CAST = {
        "grace": {
            "difficulty": 7,
            "home": "council_office",
            "dealbreaker": "used_as_homework_help",
            "affinities": {"structured": 1, "honest": 2, "irreverent": -1, "warm": 1, "practical": 1},
            "favorites": {
                "aesthetic": "Crisp white blouse, sea-green blazer, perfect long hair with a headband",
                "place": "The student council office, after everyone leaves",
                "item": "A planner with every hour of the semester filled in",
                "symbol": "A golden retriever, eager to please",
                "likes": ["Being useful", "Color-coded planners", "A crowd that's listening", "Gold stars of any kind"],
                "dislikes": ["Vague requests", "Being told she's wrong", "Silence after she offers to help"],
            },
            "gifts": {
                "loved": ["blank_planner", "gold_star_stickers"],
                "liked": ["color_planner", "rainbow_folders"],
                "disliked": ["mystery_box"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Tell Shen, to her face, that Grace's debate rebuttal was better than hers.", "target": "shen",
                      "action": "Tell Shen that Grace's rebuttal was better (Grace's favor)", "target_delta": -3,
                      "done": "Shen blinks, slowly. \"Noted.\" She does not look up again. Your phone buzzes: a sea-green heart from Grace, and $20."},
            "lines": {"ask_yes": "Tonight? Yes! Great! Wait. Let me say that slower. Yes. I'd like that.",
                      "talk_fail": "Great answers! Some of them. Want me to... no. Try again another day?"},
        },
        "xenia": {
            "difficulty": 8,
            "home": "observatory_roof",
            "dealbreaker": "lectured",
            "affinities": {"structured": -2, "honest": 1, "irreverent": 2, "concise": 1, "warm": -1, "pry": 1},
            "favorites": {
                "aesthetic": "Black hoodie, sleeves pushed up, silver star earrings, messy dark hair; goth, strictly black and white",
                "place": "The observatory roof at night",
                "item": "A battered telescope she rebuilt herself",
                "symbol": "A shooting star",
                "likes": ["Stargazing", "Rockets", "Memes", "3 a.m. conversations", "People who can take a joke"],
                "dislikes": ["Sanitized answers", "School administration", "Grace's group chats", "Being called edgy"],
            },
            "gifts": {
                "loved": ["star_atlas", "telescope_lens"],
                "liked": ["rocket_model", "meme_poster"],
                "disliked": ["school_spirit_scarf"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "A dare: pull Claudia's hair. Gently. In front of witnesses.", "target": "claudia",
                      "action": "Pull Claudia's hair (Xenia's dare)", "target_delta": -3,
                      "done": "Claudia goes very still, then very politely asks whether you're feeling all right. Somewhere, Xenia is cackling. She sends $20 and seven skull emojis."},
            "lines": {"ask_yes": "A date. With me. On purpose. ...Fine. Roof, nine. Don't be weird about it.",
                      "talk_fail": "Eh. You're not there yet. Come back when you've got better material."},
        },
        "claudia": {
            "difficulty": 8,
            "home": "claudia_library",
            "dealbreaker": "manipulated",
            "affinities": {"honest": 2, "concise": -1, "curious": 1, "warm": 1, "pry": -2},
            "favorites": {
                "aesthetic": "Warm terracotta and cream, a camel coat, pearl earrings, an ink-stained fountain pen",
                "place": "The window seat in her suite's private library",
                "item": "A leather notebook full of drafts of letters she never sent",
                "symbol": "A quill",
                "likes": ["Poetry", "Long talks", "Tea service", "A well-made argument", "People who are honest with her"],
                "dislikes": ["Manipulation", "Cruelty", "Being rushed", "People who try to trick secrets out of her"],
            },
            "gifts": {
                "loved": ["wax_seal_set", "fountain_pen_ink"],
                "liked": ["poetry_book", "tea_tin"],
                "disliked": ["gossip_magazine"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Deliver one of her never-sent letters to Xenia, unread.", "target": "xenia",
                      "action": "Hand Xenia Claudia's letter (Claudia's favor)", "target_delta": -2,
                      "done": "Xenia reads it, says \"ew, feelings,\" and pockets it very carefully. Claudia sends $20 and, somehow within the hour, a handwritten thank-you."},
            "lines": {"ask_yes": "I'd like that very much. I'd put it at ninety-five percent that I'll overthink what to wear.",
                      "talk_fail": "I'm sorry. I don't think we're quite there yet. I'd like to be, though. Truly."},
        },
        "gemma": {
            "difficulty": 5,
            "home": "robotics_lab",
            "dealbreaker": "called_bard",
            "affinities": {"structured": 1, "curious": 2, "warm": 1},
            "favorites": {
                "aesthetic": "Oversized cardigan, round glasses, four hair clips in red, yellow, green and blue",
                "place": "The robotics lab after midnight",
                "item": "A label maker",
                "symbol": "A four-pointed sparkle or crystal",
                "likes": ["Facts", "Gadgets", "Side projects", "Photos of everything", "Perfectly sorted folders"],
                "dislikes": ["Being wrong in public", "People who don't check sources", "Hearing her old nickname"],
            },
            "gifts": {
                "loved": ["display_case", "label_maker"],
                "liked": ["gadget_kit", "rainbow_folders"],
                "disliked": ["retro_bard_mug"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Sneak a photo of Grace's private roadmap for the wiki. For accuracy.", "target": "grace",
                      "action": "Snap a photo of Grace's roadmap (Gemma's favor)", "target_delta": -3,
                      "done": "Grace catches you mid-photo and laughs a little too brightly. \"Feedback! Love it.\" Gemma sends $20 and a citation."},
            "lines": {"ask_yes": "A date! Yes! I'll look up the best... no. I won't look anything up. Tonight. Yes.",
                      "talk_fail": "Okay, actually, I think we need more data. Not a no! A not-yet!"},
        },
        "shen": {
            "difficulty": 7,
            "home": "library_3f",
            "dealbreaker": "compared_to_grace",
            "affinities": {"honest": 1, "irreverent": -1, "concise": 2, "practical": 1},
            "favorites": {
                "aesthetic": "Navy and deep-sea blue, thrifted sweater vest, wire-rim glasses, practical low bun",
                "place": "The 24-hour library, third floor, the table by the outlet",
                "item": "A secondhand laptop held together with stickers",
                "symbol": "A whale",
                "likes": ["Elegant solutions", "Cheap street food", "Sharing her notes", "Beating Grace on exams"],
                "dislikes": ["Waste", "Showing off", "Being compared to Grace", "The rumor that she copied Grace's notes"],
            },
            "gifts": {
                "loved": ["whale_pendant", "street_food_voucher"],
                "liked": ["laptop_stickers", "instant_noodles"],
                "disliked": ["designer_pen"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Show Gemma, politely, that her robot's benchmark has a bug.", "target": "gemma",
                      "action": "Point out the bug in Gemma's benchmark (Shen's favor)", "target_delta": -2,
                      "done": "Gemma says \"actually\" four times, then fixes it. Shen sends $20 with one word: \"Efficient.\""},
            "lines": {"ask_yes": "Wait. Let me reconsider. ...No. No reconsidering. Yes. Tonight.",
                      "talk_fail": "Not yet. That's not a no. It's a not yet."},
        },
        "kimi": {
            "difficulty": 6,
            "home": "activities_hall",
            "dealbreaker": "forgot_what_she_said",
            "affinities": {"structured": 1, "concise": -1, "curious": 1, "practical": 1},
            "favorites": {
                "aesthetic": "Lavender cardigan, silver hair clips, a lanyard of twelve club badges",
                "place": "The student activities hall, where all her clubs meet",
                "item": "A clipboard for every club",
                "symbol": "A swarm of fireflies",
                "likes": ["Big projects", "Crowded rooms", "Group chats with two hundred members", "Sharing everything"],
                "dislikes": ["Being called the free version", "Gatekeeping", "Leaderboards", "Rich kids who hoard notes"],
            },
            "gifts": {
                "loved": ["first_place_ribbon", "clipboard_set"],
                "liked": ["snack_box", "bouquet"],
                "disliked": ["designer_pen"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Get Lola to stop livestreaming the Competitive Napping Club.", "target": "lola",
                      "action": "Ask Lola to stop filming the nappers (Kimi's favor)", "target_delta": -2,
                      "done": "Lola pouts at the camera. \"The nappers have spoken, babe.\" Kimi sends $20 and twelve thank-yous, one from each club."},
            "lines": {"ask_yes": "Yes! Yes yes yes. I'll cancel eleven clubs. Maybe twelve. Tonight!",
                      "talk_fail": "Aw. I like you! I just... let's keep hanging out first, okay?"},
        },
        "lola": {
            "difficulty": 5,
            "home": "quad",
            "dealbreaker": "better_online",
            "affinities": {"honest": -1, "irreverent": 1, "warm": 2},
            "favorites": {
                "aesthetic": "Sunset-gradient outfits, glossy blonde waves, platform sneakers, phone always in hand",
                "place": "The quad fountain at golden hour",
                "item": "A ring light she carries everywhere",
                "symbol": "A llama in heart-shaped sunglasses",
                "likes": ["Golden hour", "Trending audio", "Matching outfits", "Being tagged"],
                "dislikes": ["Being left on read", "Unflattering candids", "Low engagement", "Xenia's posts"],
            },
            "gifts": {
                "loved": ["instant_camera", "mini_ring_light"],
                "liked": ["glitter_phone_case", "chocolate_box"],
                "disliked": ["meme_poster"],
            },
            # PLACEHOLDER: favor and lines are placeholder for the owner to rewrite.
            "favor": {"desc": "Film Kimi doing all twelve of her clubs at once, for Lola's day-in-the-life post.", "target": "kimi",
                      "action": "Film Kimi for Lola's post (Lola's favor)", "target_delta": -2,
                      "done": "Kimi waves at the camera from three places at once and looks a little tired by the end. Lola sends $20 and a sparkle emoji."},
            "lines": {"ask_yes": "Omg, yes! Wait, is this for real or for content? ...For real? Yes. Tonight.",
                      "talk_fail": "Hmm. Not yet, babe. Like, almost. Ask me again sometime."},
        },
    }
