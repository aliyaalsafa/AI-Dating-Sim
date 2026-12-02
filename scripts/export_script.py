#!/usr/bin/env python3
"""Export the game's dialogue as readable scripts, one file per girl plus shared scenes.

Reads the .rpy scene files and data files and writes Markdown to docs/script/:
  README.md      index
  <girl>.md      her first meeting, questions, opening up, favor, date,
                 confession, gala greeting and ending
  pairs.md       the seven pair scenes, each with the clue it gives away
  common.md      prologue, days 1 and 3, the reveal, the gala and the endings

Nothing is lost by editing the scripts, but they are an export: the game
reads only the .rpy files. Re-run after changing dialogue:

    python3 scripts/export_script.py
"""

import os
import re
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, "game")
OUT = os.path.join(ROOT, "docs", "script")

GIRLS = ["grace", "xenia", "claudia", "gemma", "shen", "kimi", "lola"]


# --- data -------------------------------------------------------------------

def load_data(files):
    ns = {}
    for rel in files:
        text = open(os.path.join(GAME, rel), encoding="utf-8").read()
        for m in re.finditer(r"^init[^\n]*python[^\n]*:\n((?:[ \t]+[^\n]*\n|\n)+)", text, re.M):
            exec(textwrap.dedent(m.group(1)), ns)
    return ns


D = load_data(["config_names.rpy", "data/cast.rpy", "data/mystery.rpy", "data/gifts.rpy"])
NAMES = {cid: v["name"] for cid, v in D["CAST_NAMES"].items()}
NAMES.update({cid: v["name"] for cid, v in D["CAMEO_NAMES"].items()})
NAMES.update({"mc": "You", "mom": "Mom"})
SUBS = {
    "player_name": "[your name]", "GALA_NAME": D["GALA_NAME"], "SCHOOL_NAME": D["SCHOOL_NAME"],
    "XENIA_HANDLE": D["XENIA_HANDLE"], "_cn": "[her name]", "_need": "[points needed]",
    "_base": "[head start]", "talk_points": "[points]", "_total": "[total]", "_desc": "[favor]",
    "_bn": "[the other girl]", "_ans": "[right answer]", "_correct": "[number right]",
}
sys.path.insert(0, GAME)
from sim.rules import DEFAULT_RULES  # noqa: E402
for _f in ("semester_days", "favor_pay", "quiz_right", "quiz_len"):
    SUBS["RULES." + _f] = str(getattr(DEFAULT_RULES, _f))


# --- .rpy parsing -------------------------------------------------------------

def read_labels():
    """{label: (relpath, header comment, [body lines])} for every top-level label."""
    labels = {}
    for dirpath, _dirs, files in os.walk(os.path.join(GAME, "routes")):
        for f in sorted(files):
            if not f.endswith(".rpy"):
                continue
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, ROOT)
            lines = open(path, encoding="utf-8").read().split("\n")
            header = []
            for ln in lines:
                if ln.startswith("##"):
                    header.append(ln.lstrip("#").strip())
                elif ln.strip():
                    break
            current = None
            for ln in lines:
                m = re.match(r"^label (\w+)", ln)
                if m:
                    current = m.group(1)
                    labels[current] = (rel, header, [])
                elif current and (ln.startswith(" ") or not ln.strip()):
                    labels[current][2].append(ln)
                elif ln.strip():
                    current = None
    return labels


def clean(text):
    """Ren'Py string -> readable text."""
    text = text.replace('\\"', '"').replace("\\n", " ")
    text = re.sub(r"\{i\}(.*?)\{/i\}", r"*\1*", text)
    text = re.sub(r"\{b\}(.*?)\{/b\}", r"**\1**", text)
    text = re.sub(r"\{[^}]*\}", "", text)

    def sub(m):
        key = m.group(1)
        if key in SUBS:
            return SUBS[key]
        if key.startswith("pn."):
            return "[" + key[3:] + "]"
        return "[" + key + "]"
    return re.sub(r"\[([\w.]+)\]", sub, text)


CONDITIONS = [
    (r'gs\.chars\["(\w+)"\]\.stage == "lover"', lambda m: f"{NAMES[m.group(1)]} is your lover"),
    (r'gs\.chars\["(\w+)"\]\.stage == "friends"', lambda m: f"you and {NAMES[m.group(1)]} are friends"),
    (r'not gs\.chars\["(\w+)"\]\.romance_locked', lambda m: f"{NAMES[m.group(1)]}'s romance isn't locked"),
    (r'gs\.chars\["(\w+)"\]\.romance_locked', lambda m: f"{NAMES[m.group(1)]}'s romance is locked"),
    (r'not has_flag\("met_(\w+)"\)', lambda m: f"you haven't met {NAMES[m.group(1)]}"),
    (r'has_flag\("met_(\w+)"\)', lambda m: f"you've already met {NAMES[m.group(1)]}"),
    (r'has_flag\("([^"]+)"\)', lambda m: f"flag {m.group(1)}"),
    (r'sim_fav\.can_offer\(.*?\)', "she has a favor to offer"),
    (r'sim_rom\.can_ask_out\(.*?\)', "you can ask her out tonight"),
    (r'sim_ev\.present\(.*?\)', "someone's here"),
    (r'kind == "(\w+)"', lambda m: f"she {m.group(1).replace('loved', 'loves').replace('liked', 'likes').replace('disliked', 'dislikes')} the gift"),
    (r'gs\.day >= RULES\.semester_days', "it's gala day"),
    (r'_booked == cid', "you're already seeing her tonight"),
    (r'^_booked$', "you already have a date with someone else"),
    (r'sim_clues\.knows_truth\(gs\)', "you know the truth"),
    (r'not sim_gifts\.can_give\(.*?\)', "she already got a gift today"),
    (r'not mystery_on\(\)', "the mystery hasn't started"),
    (r'ev is not None', "a scene with her is ready"),
    (r'_who is None', "no date tonight"),
    (r'_tmp == sim_end\.TELL', "you tell them the truth"),
    (r'^_return$', "you pass the quiz"),
    (r'^_passed$', "your answers are enough"),
    (r'^_new$', "someone new is here"),
    (r'^_coda$', "a coda scene applies (Ada unlocked)"),
    (r'gid not in SHOP', "you chose Never mind"),
    (r'LOCATIONS\[_loc\]\.get\("kind"\) == "shop"', "you picked the store"),
]


def condition(cond):
    cond = cond.rstrip(":").strip()
    for pat, rep in CONDITIONS:
        cond = re.sub(pat, rep, cond)
    return cond


SAY = re.compile(r'^(\w+)(?: [\w]+)*\s+"(.*)"(?:\s+with \w+)?\s*$')
NARR = re.compile(r'^"(.*)"(?:\s+with \w+)?\s*$')
OPTION = re.compile(r'^"(.*)"\s*(?:\(prompt="(\w+)"\))?\s*(?:if .*)?:\s*$')
RENPY_SAY = re.compile(r'renpy\.say\(CHAR\[(\w+)\],\s*"(.*)"\)')
SKIP = re.compile(r"^(show|hide|with|play|stop|return|pause|window|queue|voice|define|default|\$ (?!post|hit_dealbreaker|renpy\.say))")


def render(body, base_indent=4):
    """Body lines of a label -> Markdown lines.

    Top-level lines are paragraphs; anything inside a menu or an if becomes a
    nested list, so branches stay readable.
    """
    out = []
    stack = []          # indents of open blocks (menu / option / if)
    menu_indent = []    # indents of open menus

    def depth():
        return len(stack)

    def emit(text, kind="line"):
        d = depth()
        if d == 0:
            out.append(text)
            out.append("")
        else:
            out.append("  " * (d - 1) + "- " + text)

    for raw in body:
        if not raw.strip():
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        while stack and indent <= stack[-1]:
            popped = stack.pop()
            if menu_indent and popped == menu_indent[-1]:
                menu_indent.pop()
            if not stack and out and out[-1] != "":
                out.append("")
        if line.startswith("#"):
            note = line.lstrip("#").strip()
            if note.upper().startswith("PLACEHOLDER") and ":" in note:
                emit("> *Note: " + note.split(":", 1)[1].strip() + "*")
            continue
        if line == "menu:" or re.match(r"^menu\s*\w*:$", line):
            emit("**Choice:**")
            stack.append(indent)
            menu_indent.append(indent)
            continue
        if menu_indent and indent > menu_indent[-1] and (m := OPTION.match(line)):
            style = f"  `{m.group(2)}`" if m.group(2) else ""
            emit("▸ " + clean(m.group(1)) + style)
            stack.append(indent)
            continue
        if menu_indent and indent > menu_indent[-1] and NARR.match(line) is None and line.endswith(":") and line.startswith('"'):
            continue
        if m := re.match(r"^(if|elif) (.*):$", line):
            emit(f"*[{'If' if m.group(1) == 'if' else 'Or if'} {condition(m.group(2))}]*")
            stack.append(indent)
            continue
        if line == "else:":
            emit("*[Otherwise]*")
            stack.append(indent)
            continue
        if line.startswith("while "):
            stack.append(indent)
            continue
        if m := re.match(r"^scene bg (\w+)", line):
            emit(f"*[{D_LOC.get(m.group(1), m.group(1))}]*")
            continue
        if line.startswith("scene "):
            continue
        if line.startswith("$ post("):
            m = re.search(r'post\((.*)\)\s*$', line)
            text = m.group(1).strip()
            text = re.sub(r'^"(.*)"(?:\s*%.*)?$', r"\1", text).replace("%s", "[them]")
            emit(f"📱 **{D['XENIA_HANDLE']} posts:** {clean(text)}")
            continue
        if m := re.match(r'^\$ hit_dealbreaker\("(\w+)"\)', line):
            emit(f"*(Deal-breaker: {NAMES[m.group(1)]} −10 head start)*")
            continue
        if m := RENPY_SAY.search(line):
            emit(f"**[{m.group(1)}]:** {clean(m.group(2))}")
            continue
        if SKIP.match(line) or line.startswith("$") or line.startswith("call ") or line.startswith("jump ") or line == "pass":
            continue
        if m := NARR.match(line):
            emit(clean(m.group(1)))
            continue
        if m := SAY.match(line):
            who = m.group(1)
            if who in NAMES:
                emit(f"**{NAMES[who]}:** {clean(m.group(2))}")
                continue
        emit("`" + line + "`")   # anything unrecognized, shown as-is
    while out and out[-1] == "":
        out.pop()
    return out


D_LOC = {}


def load_locations():
    ns = load_data(["data/locations.rpy"])
    D_LOC.update({lid: loc["name"] for lid, loc in ns["LOCATIONS"].items()})
    D_LOC.update({"gates": "Academy Gates", "dorm": "Your dorm room", "ballroom": "The Founders' Gala"})


# --- documents ----------------------------------------------------------------

LABELS = {}


def section(title, label, note=None, start_marker=None, level=2):
    if label not in LABELS:
        return []
    rel, header, body = LABELS[label]
    if start_marker:
        for i, ln in enumerate(body):
            if start_marker in ln:
                body = body[i:]
                break
    lines = [f"{'#' * level} {title}", "", f"<sub>`{label}` in [{os.path.basename(rel)}](../../{rel})</sub>", ""]
    if note:
        lines += [f"*{note}*", ""]
    return lines + render(body) + [""]


def topic_title(label, cid):
    return label[len(cid) + len("_topic_"):].replace("_", " ").capitalize()


def girl_doc(cid):
    name = NAMES[cid]
    full = D["CAST_NAMES"][cid]["full"]
    cast = D["CAST"][cid]
    fav = cast.get("favorites", {})
    out = [f"# {full}", ""]
    out += ["Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; "
            "in her questions, styles she likes score points.", ""]
    aff = cast.get("affinities", {})
    likes = ", ".join(f"`{s}`" for s, v in aff.items() if v > 0)
    hates = ", ".join(f"`{s}`" for s, v in aff.items() if v < 0)
    out += [f"**Answer styles she likes:** {likes or 'none'}  ", f"**Styles she dislikes:** {hates or 'none'}", ""]
    out += ["---", ""]

    if cid == "grace":
        out += section("1. First meeting and campus tour (day 1)", "day01_prologue",
                       start_marker="Grace's introduction")
    else:
        out += section("1. First meeting (day 1)", "meet_" + cid)

    out += ["## 2. Her questions (visit 2) and hangouts", "",
            "*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*", ""]
    if cid + "_hangout" in LABELS:
        body = [ln for ln in LABELS[cid + "_hangout"][2]
                if re.match(r'^\s+\w+(?: \w+)* ".*"\s*$', ln) or re.match(r'^\s+".*"\s*$', ln)]
        if body:
            out += ["**Hangout greeting:**", ""] + render(body) + [""]
    topics = sorted(l for l in LABELS if l.startswith(cid + "_topic_"))
    for t in topics:
        out += section("Topic: " + topic_title(t, cid), t, level=3)

    out += section("3. She opens up (you're friends)", cid + "_opens_up")

    lines = cast.get("lines", {})
    fav_data = cast.get("favor", {})
    out += ["## 4. Favor and short lines", "",
            f"**She asks:** {clean(fav_data.get('desc', ''))}", "",
            f"**Menu option when you see {NAMES.get(fav_data.get('target'), '?')}:** {clean(fav_data.get('action', ''))}", "",
            f"**When you do it:** {clean(fav_data.get('done', ''))}", "",
            f"**When you ask her out:** \"{clean(lines.get('ask_yes', ''))}\"", "",
            f"**If her questions go badly:** \"{clean(lines.get('talk_fail', ''))}\"", ""]

    out += section("5. First date (night of visit 3)", cid + "_bonus_date",
                   note="Plays before her quiz on your first date.")
    out += ["*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*", ""]
    if fav:
        out += ["| Fact | Answer |", "|---|---|"]
        for key, label in (("likes", "Likes"), ("dislikes", "Dislikes"), ("place", "Favorite place"),
                           ("item", "Favorite thing"), ("symbol", "Symbol")):
            val = fav.get(key) if key in fav else cast.get(key)
            if isinstance(val, (list, tuple)):
                val = "; ".join(val)
            if val:
                out.append(f"| {label} | {clean(str(val))} |")
        out.append("")
    out += section("6. Confession (you pass the quiz)", cid + "_confession")
    out += section("7. Gala greeting", "gala_greeting_" + cid)
    out += section("8. Monogamous ending (she's your only lover)", "ending_mono_" + cid)

    pairs = [p for p in D["MYSTERY"]["pairs"] if cid in p["chars"]]
    out += ["## Pair scenes she's in", ""]
    for p in pairs:
        other = [c for c in p["chars"] if c != cid][0]
        out.append(f"- [{NAMES[p['chars'][0]]} + {NAMES[p['chars'][1]]}](pairs.md#{p['id'].replace('_', '-')}) "
                   f"(with {NAMES[other]})")
    out.append("")
    return out


def pairs_doc():
    out = ["# Pair scenes", "",
           "When two girls meet up, you overhear them. Each scene ends with one girl letting the other's "
           "major clue slip; it's saved to the phone's Case tab. All seven clues reveal the truth.", ""]
    for p in D["MYSTERY"]["pairs"]:
        a, b = (NAMES[c] for c in p["chars"])
        out += [f'<a id="{p["id"].replace("_", "-")}"></a>', ""]
        out += section(f"{a} + {b}", "pair_" + p["id"])
        speaker, line = p["slip"]
        clue = D["MYSTERY"]["major"][p["reveals"]]
        clue_name = clue.get("name", "") if isinstance(clue, dict) else ""
        clue_text = clue.get("text", "") if isinstance(clue, dict) else str(clue)
        out += ["**The slip (ends the scene):**", "", f"**{NAMES[speaker]}:** {clean(line)}", "",
                f"**Clue saved:** {NAMES[p['reveals']]}'s, *{clean(clue_name)}*. {clean(clue_text)}", "", "---", ""]
    return out


def common_doc():
    out = ["# Shared scenes", "", "Scenes every player sees, in story order.", ""]
    out += section("Prologue (day 1)", "day01_prologue", note="Grace's first meeting and tour are also in grace.md.")
    out += section("Exploring on your own (day 1 afternoon)", "day01_explore")
    out += section("Day 1 night", "day01_dorm")
    out += section("The mystery begins (day 2)", "mystery_hook")
    out += section("Leaderboard (day 3 morning)", "day03_leaderboard")
    out += section("The reveal (all seven clues)", "truth_reveal")
    out += section("Founders' Gala", "gala")
    for label, title in (("ending_complete", "Ending: Complete (tell them, 7 lovers)"),
                         ("ending_good_truth", "Ending: Good Truth (tell them, 4–6 lovers)"),
                         ("ending_bad_truth", "Ending: Bad Truth (tell them, 2–3 lovers)"),
                         ("ending_exiled", "Ending: Exiled (tell them, 0 lovers)"),
                         ("ending_lie", "Ending: The Lie (know, say nothing)"),
                         ("ending_unfinished", "Ending: Unfinished (never found the secret)"),
                         ("ending_true_final", "Ending: True Final (stub, needs Ada)"),
                         ("ending_lie_ada", "Ending: The Lie, with her (stub, needs Ada)"),
                         ("ending_unfinished_two", "Ending: Unfinished II (stub, needs Ada)")):
        out += section(title, label)
    out += ["## Mom's texts (nightly recap)", ""]
    for day, text in sorted(D["MOM_TEXTS"].items()):
        out.append(f"- **Night {day}:** {clean(text)}")
    out += ["", f"- **After the truth:** {clean(D['MOM_AFTER_TRUTH'])}", "", "## Things that don't add up (nightly recap)", ""]
    for day, text in sorted(D["SELF_NOTES"].items()):
        out.append(f"- **Night {day}:** {clean(text)}")
    out += ["", "## Shared romance lines", ""]
    for label, title in (("friend_talk", "Her questions (wrapper)"), ("favor_offer", "Favor offer"),
                         ("friends_visit", "Visiting a friend"), ("ask_out", "Asking her out"),
                         ("night_phase", "Night"), ("night_date", "Date night"), ("date_quiz", "Date quiz"),
                         ("give_gift_flow", "Giving a gift")):
        out += section(title, label, level=3)
    return out


def main():
    global LABELS
    load_locations()
    LABELS = read_labels()
    os.makedirs(OUT, exist_ok=True)
    words = {}
    docs = {cid: girl_doc(cid) for cid in GIRLS}
    docs["pairs"] = pairs_doc()
    docs["common"] = common_doc()
    for name, lines in docs.items():
        text = "\n".join(lines).rstrip() + "\n"
        open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8").write(text)
        words[name] = len(text.split())
    index = ["# Lovelace Academy: dialogue scripts", "",
             "Exported from the game by `scripts/export_script.py`. Every line is placeholder for the owner "
             "to rewrite. The game reads only the `.rpy` files; each section links to its source file and label.", "",
             "| Script | Words |", "|---|---|"]
    for cid in GIRLS:
        index.append(f"| [{D['CAST_NAMES'][cid]['full']}]({cid}.md) | {words[cid]:,} |")
    index += [f"| [Pair scenes](pairs.md) | {words['pairs']:,} |", f"| [Shared scenes](common.md) | {words['common']:,} |", ""]
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(index))
    print("\n".join(f"{k}: {v} words" for k, v in words.items()))


if __name__ == "__main__":
    sys.exit(main())
