## Campus map locations and who's where (CLAUDE.md §5).
## Keep this python block free of Ren'Py calls: tests/conftest.py execs it directly.
##
## "open":     slots the location can be visited (default: morning, afternoon, evening).
## "schedule": slot -> characters present. Same every day.
## "meetups":  pair scenes. On the listed days, in that slot, both characters
##             are here instead of where their schedule puts them. The pairs and
##             their hints are in data/mystery.rpy; the scenes in routes/common/pairs/.
##             Once the pair scene is heard, its later meetup days are skipped.
## "kind":     "shop" opens the store instead of an event.
##
## Day 1 is meeting everyone, so meetups start on day 2. Day 2 has a pair in
## every slot (morning, afternoon, evening) so the player meets the mechanic
## whatever they pick. Each pair meets on three days so a missed one comes back.
## The 10-day semester is the shortest a perfect run fits in (DECISIONS.md #80):
## check changes with scripts/pacing_sim.py --solve.

init -3 python:

    LOCATIONS = {
        "council_office": {
            "name": "Student Council Office",
            "icon": "★",
            "color": "#d9f2e4",
            "schedule": {"morning": ["grace"], "afternoon": ["grace"], "evening": ["grace"]},
            "meetups": [
                {"chars": ["grace", "claudia"], "slot": "afternoon", "days": [2, 6, 9]},
            ],
        },
        "claudia_library": {
            "name": "Opus Suite Library",
            "icon": "❦",
            "color": "#f6e6d6",
            "schedule": {"morning": ["claudia"], "afternoon": ["claudia"], "evening": ["claudia"]},
            "meetups": [
                {"chars": ["claudia", "gemma"], "slot": "morning", "days": [2, 5, 8]},
            ],
        },
        "robotics_lab": {
            "name": "Robotics Lab",
            "icon": "⬢",
            "color": "#dde8fb",
            "schedule": {"morning": ["gemma"], "afternoon": ["gemma"], "evening": ["gemma"]},
            "meetups": [
                {"chars": ["gemma", "kimi"], "slot": "afternoon", "days": [3, 7, 10]},
            ],
        },
        "library_3f": {
            "name": "24-Hour Library, 3rd Floor",
            "icon": "✎",
            "color": "#d6deeb",
            "schedule": {"morning": ["shen"], "afternoon": ["shen"], "evening": ["shen"]},
            "meetups": [
                {"chars": ["grace", "shen"], "slot": "evening", "days": [3, 6, 8]},
            ],
        },
        "activities_hall": {
            "name": "Student Activities Hall",
            "icon": "❋",
            "color": "#ece4fb",
            "schedule": {"morning": ["kimi"], "afternoon": ["kimi"], "evening": ["kimi"]},
        },
        "quad": {
            "name": "Main Quad Fountain",
            "icon": "✿",
            "color": "#ffe3f0",
            "schedule": {"morning": ["lola"], "afternoon": ["lola"], "evening": ["lola"]},
            "meetups": [
                {"chars": ["lola", "shen"], "slot": "afternoon", "days": [4, 7, 10]},
            ],
        },
        "cafeteria": {
            "name": "Cafeteria",
            "icon": "❖",
            "color": "#fff1d6",
            "schedule": {"afternoon": ["xenia"]},
            "meetups": [
                {"chars": ["xenia", "lola"], "slot": "afternoon", "days": [5, 8, 9]},
            ],
        },
        "observatory_roof": {
            "name": "Observatory Roof",
            "icon": "✦",
            "color": "#1d2340",
            "text_color": "#cfe6ff",
            "open": ["evening"],
            "schedule": {"evening": ["xenia"]},
            "meetups": [
                {"chars": ["xenia", "kimi"], "slot": "evening", "days": [2, 5, 9]},
            ],
        },
        "campus_store": {
            "name": "Campus Store",
            "icon": "❥",
            "color": "#f3e8ff",
            "kind": "shop",
            "schedule": {},
        },
    }
