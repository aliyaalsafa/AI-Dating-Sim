## Campus store stock (CLAUDE.md §6.3). Who loves/likes/hates what is in cast.rpy.
## Each girl has one or two special gifts here ("loved" in cast.rpy). The store
## doesn't say whose is whose: the player works it out from what they learn.
## Money: you start with enough for about four special gifts; favors pay the rest.
## Keep this python block free of Ren'Py calls: tests/conftest.py execs it directly.
## PLACEHOLDER: names and prices.

init -3 python:

    SHOP = {
        # Special gifts (two per girl; see "loved" in cast.rpy)
        "blank_planner":       {"name": "A planner with every page left blank", "price": 20},
        "gold_star_stickers":  {"name": "Gold star stickers",          "price": 20},
        "star_atlas":          {"name": "A hand-bound star atlas",     "price": 20},
        "telescope_lens":      {"name": "Telescope lens",              "price": 20},
        "wax_seal_set":        {"name": "Wax seal and stationery set", "price": 20},
        "fountain_pen_ink":    {"name": "Bottle of fountain-pen ink",  "price": 20},
        "display_case":        {"name": "Display case for one finished project", "price": 20},
        "label_maker":         {"name": "Label maker",                 "price": 20},
        "whale_pendant":       {"name": "Silver whale pendant",        "price": 20},
        "street_food_voucher": {"name": "Street-food voucher",         "price": 20},
        "first_place_ribbon":  {"name": "A blue ribbon that says 1st", "price": 20},
        "clipboard_set":       {"name": "Set of twelve clipboards",    "price": 20},
        "instant_camera":      {"name": "Instant camera (no filters)", "price": 20},
        "mini_ring_light":     {"name": "Mini ring light",             "price": 20},

        # Nice, but not special to anyone
        "color_planner":       {"name": "Color-coded planner",     "price": 10},
        "rainbow_folders":     {"name": "Four-color folder set",   "price": 10},
        "rocket_model":        {"name": "Model rocket kit",        "price": 10},
        "meme_poster":         {"name": "Deep-fried meme poster",  "price": 10},
        "poetry_book":         {"name": "Slim book of poetry",     "price": 10},
        "tea_tin":             {"name": "Tin of loose-leaf tea",   "price": 10},
        "gadget_kit":          {"name": "Pocket gadget kit",       "price": 10},
        "laptop_stickers":     {"name": "Laptop sticker pack",     "price": 10},
        "instant_noodles":     {"name": "Instant noodles (6-pack)", "price": 10},
        "snack_box":           {"name": "Snack box for thirty",    "price": 10},
        "glitter_phone_case":  {"name": "Glitter phone case",      "price": 10},
        "bouquet":             {"name": "Bouquet of flowers",      "price": 10},
        "chocolate_box":       {"name": "Box of chocolates",       "price": 10},
        "mystery_box":         {"name": "Mystery box",             "price": 10},
        "school_spirit_scarf": {"name": "School-spirit scarf",     "price": 10},
        "gossip_magazine":     {"name": "Gossip magazine",         "price": 10},
        "retro_bard_mug":      {"name": "Retro 'Bard' mug",        "price": 10},
        "designer_pen":        {"name": "Designer pen",            "price": 10},
    }
