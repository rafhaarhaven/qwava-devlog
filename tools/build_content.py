#!/usr/bin/env python3
"""Build the Qwava content files from the Google sheet CSV exports.

Usage: python3 build_content.py CSV_DIR OUT_DIR LIVE_DIR

CSV_DIR holds the seven sheet exports: decks, deck_filters, deck_labels,
questions, follow_ups, messages, decksfav (each NAME.csv). An eighth export,
who_questions, is optional: with it the who_questions files are built too,
without it everything else is built exactly as before.
OUT_DIR receives the English files and their de_ and es_ twins, in the exact
format the apps load (json, 1 space indent, UTF-8, trailing newline).
The es_ (Spanish) twins are built only when the questions sheet has a
question_es column; until then the build is English and German as before.
LIVE_DIR is the folder with the current live files (Qwava/Qwava in the iOS
repo). It is read only: the checks compare against it and read
person_matching.json from it.

Optional columns (January 2027), each used only when the sheet has it: the match
columns in deck_filters build person_matching.json, person_closeness joins
deck_filters.json, and keywords, keywords_de, keywords_es in decks give every deck
a keywords list in its language. Without them the build is exactly as before.

The checks run first. Any blocker stops the build and nothing is written.
Warnings are printed and the build goes ahead.
After the build it reports what changed compared to the live files.
Nothing in CSV_DIR or LIVE_DIR is ever changed.
"""
import csv
import json
import os
import re
import statistics
import sys


def read_csv(csv_dir, name):
    with open(os.path.join(csv_dir, name + ".csv"), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_json(out_dir, name, data):
    with open(os.path.join(out_dir, name + ".json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


DECK_KEYS = ["deck_key", "number", "title", "subtitle", "description", "explanation", "image_base",
             "title_color", "subtitle_color", "credits_color", "description_color", "explanation_color",
             "explanation_spot_color", "explanation_background_color", "card_background_color",
             "card_outline_color", "credits_primary", "credits_secondary"]
FAV_KEYS = ["deck_key", "number", "title", "subtitle", "description", "explanation", "image_base",
            "credits_primary", "credits_secondary", "title_color", "subtitle_color", "description_color",
            "credits_color", "card_background_color", "card_outline_color"]
FILTER_KEYS = ["deck_key", "deck_name", "audience", "closeness", "category", "depth_default",
               "number", "recommend", "quiet_days"]
QUESTION_KEYS = ["deck_key", "deck_name", "question_id", "question", "note", "depth", "vibe",
                 "widget_eligible", "closeness", "group_only"]
FOLLOW_UP_KEYS = ["tier", "deck_key", "question_id", "followup_id", "text", "depth", "vibe"]
MESSAGE_KEYS = ["message_id", "recency", "closeness", "component", "text"]
WHO_KEYS = ["who_id", "deck_key", "text", "shape", "requires"]


def has_csv(csv_dir, name):
    return os.path.exists(os.path.join(csv_dir, name + ".csv"))


def pick(row, keys):
    return {k: row[k] for k in keys}


ALL_LANGS = [("de", "German"), ("es", "Spanish")]  # (column suffix and file prefix, name)


def langs_in(csv_dir):
    """German always; Spanish once the questions sheet has its column."""
    with open(os.path.join(csv_dir, "questions.csv"), encoding="utf-8-sig", newline="") as f:
        header = next(csv.reader(f))
    return [(code, name) for code, name in ALL_LANGS if code == "de" or "question_" + code in header]


def localized(row, keys, text_map):
    """Same row with the translated columns swapped in. text_map: json key -> csv column."""
    out = pick(row, keys)
    for key, col in text_map.items():
        out[key] = row[col]
    return out


def build_decks(rows, keys, code):
    """Every field with a matching NAME_xx column in the sheet takes its translated text from there."""
    return [localized(r, keys, {k: k + "_" + code for k in keys if k + "_" + code in r}) for r in rows]


def split_list(cell):
    """A pipe separated cell as a list, without empty parts."""
    return [p.strip() for p in cell.split("|") if p.strip()]


def deck_entries(rows, code=None):
    """The deck file of one language (code None is English). When the decks sheet has a
    keywords column, every deck also gets its keywords of that language as a list."""
    out = [pick(r, DECK_KEYS) for r in rows] if code is None else build_decks(rows, DECK_KEYS, code)
    if rows and "keywords" in rows[0]:
        col = "keywords" if code is None else "keywords_" + code
        for entry, r in zip(out, rows):
            entry["keywords"] = split_list(r.get(col, ""))
    return out


# person_matching.json, built from the match columns of deck_filters (since January 2027).
# The option keys and their order are the ones the apps know; a new chip is added here first.
MATCH_SECTIONS = [  # (section in the json, column in deck_filters, options in file order)
    ("interests", "match_interests", ["sports", "food", "movies", "music", "books", "travel", "games",
                                      "style", "going_out", "tech", "startups"]),
    ("how_met", "match_how_met", ["close_family", "extended_family", "childhood", "school", "university",
                                  "work", "through_friends", "hobby", "neighbors", "online", "traveling",
                                  "networking"]),
    ("proximity", "match_distance", ["same_city", "nearby", "same_country", "abroad"]),
    ("rhythm", "match_rhythm", ["every_week", "every_month", "now_and_then"]),
]
MATCH_VERSION = 4  # 3 was the last file written by hand


def has_match_columns(filters):
    return bool(filters) and "match_how_met" in filters[0]


def build_matching(filters):
    """Which decks each person setting unlocks, in deck order, plus the general pool."""
    out = {"version": MATCH_VERSION}
    for section, col, options in MATCH_SECTIONS:
        out[section] = {o: [r["deck_key"] for r in filters if o in split_list(r.get(col, ""))] for o in options}
    out["general"] = [r["deck_key"] for r in filters if r.get("general", "").strip() == "yes"]
    return out


def filter_keys(filters):
    """person_closeness joins the deck filter file once the sheet has the column."""
    return FILTER_KEYS + (["person_closeness"] if filters and "person_closeness" in filters[0] else [])


def build_labels(rows, code=None):
    """One entry per deck in deck_order, with its tags; a row with no tag gives an empty list.
    code None is English; otherwise the label comes from label_<code>."""
    out, index = [], {}
    for r in rows:
        key = r["deck_key"]
        if key not in index:
            index[key] = len(out)
            out.append({"_ref": r["_ref"], "deck_key": key, "label_color": r["label_color"],
                        "label_text_color": r["label_text_color"], "highlight_tags": []})
        if not r["tag"]:
            continue
        tag = {"tag": r["tag"], "priority": int(r["priority"]),
               "label": r["label"] if code is None else r["label_" + code]}
        if r["locale"]:
            tag["locale"] = r["locale"]
        out[index[key]]["highlight_tags"].append(tag)
    return out


def build(csv_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    langs = langs_in(csv_dir)
    decks = read_csv(csv_dir, "decks")
    fav = read_csv(csv_dir, "decksfav")
    labels = read_csv(csv_dir, "deck_labels")
    questions = read_csv(csv_dir, "questions")
    follow_ups = read_csv(csv_dir, "follow_ups")
    messages = read_csv(csv_dir, "messages")

    filters = read_csv(csv_dir, "deck_filters")
    write_json(out_dir, "decks", deck_entries(decks))
    write_json(out_dir, "decksfav", [pick(r, FAV_KEYS) for r in fav])
    write_json(out_dir, "deck_filters", [pick(r, filter_keys(filters)) for r in filters])
    if has_match_columns(filters):
        write_json(out_dir, "person_matching", build_matching(filters))
    write_json(out_dir, "deck_labels", build_labels(labels))
    write_json(out_dir, "questions", [pick(r, QUESTION_KEYS) for r in questions])
    write_json(out_dir, "follow_ups", [pick(r, FOLLOW_UP_KEYS) for r in follow_ups])
    write_json(out_dir, "messages", [pick(r, MESSAGE_KEYS) for r in messages])
    who = read_csv(csv_dir, "who_questions") if has_csv(csv_dir, "who_questions") else None
    if who is not None:
        write_json(out_dir, "who_questions", [pick(r, WHO_KEYS) for r in who])

    for code, _ in langs:
        p = code + "_"
        names = {r["deck_key"]: r["title_" + code] for r in decks}
        write_json(out_dir, p + "decks", deck_entries(decks, code))
        write_json(out_dir, p + "decksfav", build_decks(fav, FAV_KEYS, code))
        write_json(out_dir, p + "deck_labels", build_labels(labels, code))
        qs = []
        for r in questions:
            q = localized(r, QUESTION_KEYS, {"question": "question_" + code})
            q["deck_name"] = names.get(r["deck_key"], r["deck_name"])
            qs.append(q)
        write_json(out_dir, p + "questions", qs)
        write_json(out_dir, p + "follow_ups",
                   [localized(r, FOLLOW_UP_KEYS, {"text": "text_" + code}) for r in follow_ups])
        write_json(out_dir, p + "messages",
                   [localized(r, MESSAGE_KEYS, {"text": "text_" + code}) for r in messages])
        if who is not None:
            write_json(out_dir, p + "who_questions",
                       [localized(r, WHO_KEYS, {"text": "text_" + code}) for r in who])


# ---------------------------------------------------------------- checks

ALLOWED = {
    "depth": {"light", "medium", "deep"},
    "vibe": {"fun", "serious"},
    "widget_eligible": {"TRUE", "FALSE"},
    "q_closeness": {"", "just_met", "kind_of_familiar", "close_friends"},
    "group_only": {"", "TRUE"},
    "tier": {"question", "question_2", "universal", "later"},
    "audience": {"couple", "small_group", "large_group"},
    "closeness": {"just_met", "kind_of_familiar", "close_friends"},
    "category": {"who_you_are", "people_and_relationships", "life_and_habits", "life_stories",
                 "growth_and_struggle", "tastes_and_passions", "work_and_ambition", "culture_and_places"},
    "recommend": {"", "never", "quiet", "birthday"},
    "recency": {"long_ago", "few_weeks", "ongoing", "same_day"},
    "msg_closeness": {"acquaintance", "familiar", "close"},
    "component": {"intro", "greeting", "softener", "app_line", "catchup_cta"},
    # who questions: see WHO_QUESTION_RULES.md, add a new value there first
    "shape": {"last", "first", "still", "would", "trigger", "only", "gave"},
    "requires": {"", "siblings", "children", "partner", "pet", "plays_sport"},
}
COLOR = re.compile(r"^#[0-9A-Fa-f]{6}$")
DASH = re.compile(r"[-–—]")
WIDGET_MAX = 78
WHO_MAX = 86


def read_live(live_dir, name):
    path = os.path.join(live_dir, name + ".json")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check(csv_dir, live_dir):
    blockers, warnings = [], []
    B, W = blockers.append, warnings.append
    codes = [code for code, _ in langs_in(csv_dir)]
    names = dict(ALL_LANGS)

    decks = read_csv(csv_dir, "decks")
    filters = read_csv(csv_dir, "deck_filters")
    labels = read_csv(csv_dir, "deck_labels")
    questions = read_csv(csv_dir, "questions")
    follow_ups = read_csv(csv_dir, "follow_ups")
    messages = read_csv(csv_dir, "messages")
    fav = read_csv(csv_dir, "decksfav")

    def dupes(rows, key, sheet):
        seen = set()
        for r in rows:
            if r[key] in seen:
                B(f"{sheet}: duplicate {key} '{r[key]}'")
            seen.add(r[key])

    def required(rows, cols, sheet, idcol):
        for r in rows:
            for c in cols:
                if not r[c].strip():
                    B(f"{sheet}: '{r[idcol] or '?'}' has no {c}")

    def allowed(value, kind, where):
        for v in (value.split("|") if kind in ("audience", "closeness", "category", "depth_default") else [value]):
            group = "depth" if kind == "depth_default" else kind
            if v not in ALLOWED[group]:
                B(f"{where}: '{v}' is not an allowed {kind}")

    # decks
    dupes(decks, "deck_key", "decks")
    required(decks, ["deck_key", "number", "title", "subtitle", "description", "image_base"]
             + [f + "_" + c for c in codes for f in ("title", "subtitle", "description")], "decks", "deck_key")
    for r in decks:
        for c in r:
            if c.endswith("_color") and not COLOR.match(r[c]):
                B(f"decks: '{r['deck_key']}' {c} '{r[c]}' is not a colour like #A1B2C3")
    for r in fav:
        for c in r:
            if c.endswith("_color") and not COLOR.match(r[c]):
                W(f"decksfav: {c} '{r[c]}' is not a colour like #A1B2C3")
    keys = [r["deck_key"] for r in decks]
    deck_set = set(keys)

    # deck_filters
    dupes(filters, "deck_key", "deck_filters")
    for r in filters:
        where = f"deck_filters '{r['deck_key']}'"
        for kind in ("audience", "closeness", "category", "depth_default", "recommend"):
            allowed(r[kind], kind, where)
        if r["recommend"] == "quiet" and not r["quiet_days"].isdigit():
            B(f"{where}: recommend is quiet but quiet_days is not a number")
    if has_match_columns(filters):
        for r in filters:
            where = f"deck_filters '{r['deck_key']}'"
            for _, col, options in MATCH_SECTIONS:
                for v in split_list(r.get(col, "")):
                    if v not in options:
                        B(f"{where}: '{v}' is not an allowed {col}")
            if r.get("general", "").strip() not in ("", "yes"):
                B(f"{where}: general is '{r['general']}', it can only be yes or empty")
            only = split_list(r.get("person_closeness", ""))
            for v in only:
                if v not in ALLOWED["closeness"]:
                    B(f"{where}: '{v}' is not an allowed person_closeness")
                elif v not in r["closeness"].split("|"):
                    W(f"{where}: person_closeness '{v}' is not among the deck's own closeness levels")
            matched = any(split_list(r.get(col, "")) for _, col, _ in MATCH_SECTIONS) or r.get("general", "").strip()
            if r["recommend"] == "never" and matched:
                W(f"{where}: recommend is never, so its match columns and general have no effect")

    # keywords (optional columns in decks): six per deck and language, shown on the deck back
    if decks and "keywords" in decks[0]:
        kw_cols = [("keywords", "English", "")] + [("keywords_" + c, names[c], "_" + c) for c in codes]
        for col, lang, suffix in kw_cols:
            if col not in decks[0]:
                B(f"decks: the {col} column is missing")
                continue
            used = {}
            for r in decks:
                for k in split_list(r[col]):
                    used.setdefault(k.lower(), []).append(r["deck_key"])
            for k, where_used in used.items():
                if len(where_used) > 6:
                    W(f"decks: {lang} keyword '{k}' is on {len(where_used)} decks, a family has six at most")
            for r in decks:
                where = f"decks '{r['deck_key']}'"
                words = split_list(r[col])
                if not words:
                    if split_list(r["keywords"]):
                        B(f"{where}: has English keywords but none in {lang}")
                    else:
                        W(f"{where}: no keywords")
                    continue
                if DASH.search(r[col]):
                    B(f"{where}: dash in {col}: {r[col]}")
                if len(words) != 6:
                    W(f"{where}: {len(words)} {lang} keywords, not six")
                if len({k.lower() for k in words}) != len(words):
                    W(f"{where}: a {lang} keyword appears twice")
                text = " ".join(r.get(f + suffix, "") for f in ("title", "subtitle", "description", "explanation")).lower()
                for k in words:
                    if len(k) > 16:
                        W(f"{where}: {lang} keyword '{k}' has {len(k)} characters, over 16")
                    own = len(used[k.lower()]) == 1
                    if own and all(re.search(r"(?<![^\W\d_])" + re.escape(t), text) for t in k.lower().split()):
                        W(f"{where}: {lang} keyword '{k}' is already in the deck's own copy")

    # deck_labels
    seen_tags = set()
    for r in labels:
        where = f"deck_labels '{r['deck_key']}'"
        if not COLOR.match(r["label_color"]) or not COLOR.match(r["label_text_color"]):
            B(f"{where}: label colour '{r['label_color']}' / '{r['label_text_color']}' is not like #A1B2C3")
        if r["tag"]:
            if not r["priority"].isdigit():
                B(f"{where}: tag '{r['tag']}' has no number as priority")
            for c in [None] + codes:
                col = "label" if c is None else "label_" + c
                if not r[col].strip():
                    B(f"{where}: tag '{r['tag']}' is missing its label in {'English' if c is None else names[c]}")
            if (r["deck_key"], r["tag"]) in seen_tags:
                B(f"{where}: tag '{r['tag']}' appears twice")
            seen_tags.add((r["deck_key"], r["tag"]))

    # every deck in all three sheets, nothing extra
    for sheet, rows in (("deck_filters", filters), ("deck_labels", labels)):
        present = {r["deck_key"] for r in rows}
        for k in deck_set - present:
            B(f"{sheet}: deck '{k}' is in decks but missing here")
        for k in present - deck_set:
            B(f"{sheet}: deck '{k}' is not in decks")

    # questions
    dupes(questions, "question_id", "questions")
    required(questions, ["deck_key", "question_id", "question"] + ["question_" + c for c in codes],
             "questions", "question_id")
    for r in questions:
        where = f"questions '{r['question_id']}'"
        if r["deck_key"] not in deck_set:
            B(f"{where}: deck '{r['deck_key']}' does not exist")
        allowed(r["depth"], "depth", where)
        allowed(r["vibe"], "vibe", where)
        allowed(r["widget_eligible"], "widget_eligible", where)
        allowed(r["closeness"], "q_closeness", where)
        allowed(r["group_only"], "group_only", where)
        for c in ["question"] + ["question_" + c for c in codes]:
            if DASH.search(r[c]):
                B(f"{where}: dash in {c}: {r[c]}")
        if r["widget_eligible"] == "TRUE" and len(r["question"]) > WIDGET_MAX:
            W(f"{where}: widget question is {len(r['question'])} characters, over {WIDGET_MAX}")
        for c in codes:
            if r[c + "_status"] != "done":
                W(f"{where}: {names[c]} status is '{r[c + '_status'] or 'empty'}', not done")

    # follow ups
    dupes(follow_ups, "followup_id", "follow_ups")
    required(follow_ups, ["tier", "followup_id", "text"] + ["text_" + c for c in codes], "follow_ups", "followup_id")
    qids = {r["question_id"] for r in questions}
    tiers = set()
    for r in follow_ups:
        where = f"follow_ups '{r['followup_id']}'"
        if not r["followup_id"].startswith("fu_"):
            B(f"{where}: id does not start with fu_")
        allowed(r["tier"], "tier", where)
        allowed(r["depth"], "depth", where)
        allowed(r["vibe"], "vibe", where)
        if r["tier"] in ("question", "question_2"):
            if r["question_id"] not in qids:
                B(f"{where}: question '{r['question_id']}' does not exist")
            if r["deck_key"] not in deck_set:
                B(f"{where}: deck '{r['deck_key']}' does not exist")
            tiers.add((r["question_id"], r["tier"]))
        for c in ["text"] + ["text_" + c for c in codes]:
            if DASH.search(r[c]):
                B(f"{where}: dash in {c}: {r[c]}")
        for c in codes:
            if r[c + "_status"] != "done":
                W(f"{where}: {names[c]} status is '{r[c + '_status'] or 'empty'}', not done")
    for q in sorted(qids):
        missing = [t for t in ("question", "question_2") if (q, t) not in tiers]
        if missing:
            W(f"questions '{q}': no follow up of tier {' and '.join(missing)}")

    # messages
    dupes(messages, "message_id", "messages")
    required(messages, ["message_id", "text"] + ["text_" + c for c in codes], "messages", "message_id")
    for r in messages:
        where = f"messages '{r['message_id']}'"
        allowed(r["recency"], "recency", where)
        allowed(r["closeness"], "msg_closeness", where)
        allowed(r["component"], "component", where)
        for c in codes:
            if DASH.search(r["text_" + c]):
                B(f"{where}: dash in text_{c}: {r['text_' + c]}")
        if DASH.search(r["text"]):
            W(f"{where}: dash in text: {r['text']}")

    # who questions (optional sheet)
    if has_csv(csv_dir, "who_questions"):
        who = read_csv(csv_dir, "who_questions")
        dupes(who, "who_id", "who_questions")
        cols = ["text"] + ["text_" + c for c in codes]
        required(who, ["who_id", "deck_key", "shape"] + cols, "who_questions", "who_id")
        for c in cols:
            seen = {}
            for r in who:
                text = r[c].strip().lower()
                if text and text in seen:
                    B(f"who_questions '{r['who_id']}': same {c} as '{seen[text]}'")
                seen.setdefault(text, r["who_id"])
        for r in who:
            where = f"who_questions '{r['who_id']}'"
            if r["deck_key"] not in deck_set:
                B(f"{where}: deck '{r['deck_key']}' does not exist")
            if not re.fullmatch(r"who_" + re.escape(r["deck_key"]) + r"_\d{2,}", r["who_id"]):
                B(f"{where}: id is not who_{r['deck_key']}_ plus a number")
            allowed(r["shape"], "shape", where)
            allowed(r["requires"], "requires", where)
            for c in cols:
                if DASH.search(r[c]):
                    B(f"{where}: dash in {c}: {r[c]}")
                if r[c].strip() and (r[c] != r[c].strip() or not r[c].endswith("?") or r[c].count("?") != 1):
                    B(f"{where}: {c} does not end with one question mark: {r[c]}")
                if c == "text_es" and r[c].strip() and (r[c].count("¿") != 1):
                    B(f"{where}: {c} needs one opening ¿: {r[c]}")
                if len(r[c]) > WHO_MAX:
                    W(f"{where}: {c} is {len(r[c])} characters, over {WHO_MAX}")
            for c in codes:
                if r[c + "_status"] != "done":
                    W(f"{where}: {names[c]} status is '{r[c + '_status'] or 'empty'}', not done")
    elif read_live(live_dir, "who_questions") is not None:
        W("who_questions.csv is missing: the who_questions files are not built this time")

    # new questions against the averages
    live = read_live(live_dir, "questions") or []
    live_ids = {q["question_id"] for q in live}
    avgs = {"en": statistics.mean(len(r["question"]) for r in questions)}
    for c in codes:
        avgs[c] = statistics.mean(len(r["question_" + c]) for r in questions)
    for r in questions:
        if r["question_id"] in live_ids:
            continue
        if len(r["question"]) > avgs["en"]:
            W(f"questions '{r['question_id']}' (new): {len(r['question'])} characters, over the English average {avgs['en']:.1f}")
        for c in codes:
            n = len(r["question_" + c])
            if n > avgs[c]:
                W(f"questions '{r['question_id']}' (new): {names[c]} {n} characters, over the {names[c]} average {avgs[c]:.1f}")

    # person matching only points at real decks (with the match columns it is built from deck_filters)
    matching = None if has_match_columns(filters) else read_live(live_dir, "person_matching")
    if has_match_columns(filters):
        for r in filters:
            if r["deck_key"] not in deck_set:
                B(f"deck_filters: deck '{r['deck_key']}' is not in decks")
    elif matching:
        for group, table in matching.items():
            if isinstance(table, dict):
                for option, deck_list in table.items():
                    for k in deck_list:
                        if k not in deck_set:
                            B(f"person_matching.json: {group} '{option}' points to deck '{k}', which does not exist")
            elif isinstance(table, list):
                for k in table:
                    if isinstance(k, str) and k not in deck_set:
                        B(f"person_matching.json: {group} points to deck '{k}', which does not exist")
    else:
        W("person_matching.json not found in the live folder, not checked")

    return blockers, warnings, avgs


# ---------------------------------------------------------------- change report

REPORT_FILES = [  # (file, id field, what to call it)
    ("decks", "deck_key", "deck"),
    ("decksfav", "deck_key", "favorites deck"),
    ("deck_filters", "deck_key", "deck filter"),
    ("deck_labels", "deck_key", "deck label"),
    ("questions", "question_id", "question"),
    ("follow_ups", "followup_id", "follow up"),
    ("messages", "message_id", "message"),
    ("who_questions", "who_id", "who question"),
]
LANGS = [("", "English")] + [(code + "_", name) for code, name in ALL_LANGS]


def short(value, limit=120):
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    return text if len(text) <= limit else text[:limit] + "…"


def changes(out_dir, live_dir):
    """Compare the new files with the live ones. Returns (summary lines, detail lines)."""
    summary, details = [], []
    for name, idkey, label in REPORT_FILES:
        langs = LANGS if name != "deck_filters" else LANGS[:1]
        new_ids, gone_ids, edited_ids, order_changed = set(), set(), set(), False
        for prefix, lang in langs:
            new = read_live(out_dir, prefix + name) or []
            if read_live(out_dir, prefix + name) is None:
                continue
            old = read_live(live_dir, prefix + name)
            if old is None:
                details.append(f"{prefix}{name}.json: no live file to compare with")
                continue
            new_map = {r[idkey]: r for r in new}
            old_map = {r[idkey]: r for r in old}
            for i in new_map.keys() - old_map.keys():
                if prefix == "":
                    new_ids.add(i)
            for i in old_map.keys() - new_map.keys():
                if prefix == "":
                    gone_ids.add(i)
            for i in new_map.keys() & old_map.keys():
                a, b = old_map[i], new_map[i]
                # a field that is new in the file and still empty is no edit
                if {k: v for k, v in a.items() if v != ""} == {k: v for k, v in b.items() if v != ""}:
                    continue
                edited_ids.add(i)
                for field in dict.fromkeys(list(a) + list(b)):
                    if field == "highlight_tags" and a.get(field) != b.get(field):
                        ta = {t["tag"]: t for t in a.get(field, [])}
                        tb = {t["tag"]: t for t in b.get(field, [])}
                        for t in dict.fromkeys(list(ta) + list(tb)):
                            if t not in ta:
                                details.append(f"{label} '{i}' ({lang}): tag '{t}' is new: {short(tb[t])}")
                            elif t not in tb:
                                details.append(f"{label} '{i}' ({lang}): tag '{t}' is removed")
                            elif ta[t] != tb[t]:
                                for k in dict.fromkeys(list(ta[t]) + list(tb[t])):
                                    if ta[t].get(k) != tb[t].get(k):
                                        details.append(f"{label} '{i}' ({lang}): tag '{t}' {k}: "
                                                       f"{short(ta[t].get(k, ''))}  →  {short(tb[t].get(k, ''))}")
                        continue
                    if a.get(field, "") != b.get(field, ""):
                        details.append(f"{label} '{i}' edited ({lang}), {field}: "
                                       f"{short(a.get(field, ''))}  →  {short(b.get(field, ''))}")
            common_old = [r[idkey] for r in old if r[idkey] in new_map]
            common_new = [r[idkey] for r in new if r[idkey] in old_map]
            if common_old != common_new:
                order_changed = True
        for i in sorted(new_ids):
            details.append(f"{label} '{i}' is new")
        for i in sorted(gone_ids):
            details.append(f"{label} '{i}' is removed")
        if order_changed:
            details.append(f"{name}: the order changed")
        if new_ids or gone_ids or edited_ids or order_changed:
            summary.append(f"{name}: {len(new_ids)} new, {len(gone_ids)} removed, {len(edited_ids)} edited"
                           + (", order changed" if order_changed else ""))
    return summary, details


def matching_changes(out_dir, live_dir):
    """What the built person_matching.json changes against the live one, in plain lines."""
    new, old = read_live(out_dir, "person_matching"), read_live(live_dir, "person_matching")
    if new is None:
        return []
    if old is None:
        return ["person_matching.json: no live file to compare with"]
    lines, reordered = [], False
    for section, _, options in MATCH_SECTIONS:
        if section not in old:
            filled = {o: d for o, d in new[section].items() if d}
            lines.append(f"person_matching {section}: new section" + (f", {short(filled)}" if filled else ", still empty"))
            continue
        for o in dict.fromkeys(list(old[section]) + options):
            a, b = old[section].get(o, []), new[section].get(o, [])
            for k in [k for k in b if k not in a]:
                lines.append(f"person_matching {section} '{o}': deck '{k}' is new")
            for k in [k for k in a if k not in b]:
                lines.append(f"person_matching {section} '{o}': deck '{k}' is removed")
            reordered = reordered or (set(a) == set(b) and a != b)
    a, b = old.get("general", []), new["general"]
    for k in [k for k in b if k not in a]:
        lines.append(f"person_matching general: deck '{k}' is new")
    for k in [k for k in a if k not in b]:
        lines.append(f"person_matching general: deck '{k}' is removed")
    reordered = reordered or (set(a) == set(b) and a != b)
    if reordered:
        lines.append("person_matching: same decks, but in deck order now, so which deck shows on which day can shift")
    if old.get("version") != new["version"]:
        lines.append(f"person_matching version: {old.get('version')}  →  {new['version']}")
    return lines


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    csv_dir, out_dir, live_dir = sys.argv[1:]
    blockers, warnings, avgs = check(csv_dir, live_dir)
    names = dict([("en", "English")] + ALL_LANGS)
    print("Question averages: " + ", ".join(f"{names[c]} {a:.1f}" for c, a in avgs.items()) + " characters")
    print(f"\nBlockers: {len(blockers)}")
    for b in blockers:
        print("  " + b)
    print(f"\nWarnings: {len(warnings)}")
    for w in warnings:
        print("  " + w)
    if blockers:
        sys.exit("\nNot built: fix the blockers in the sheets and export again.")
    build(csv_dir, out_dir)
    print(f"\nBuilt into {out_dir}")
    summary, details = changes(out_dir, live_dir)
    matching_lines = matching_changes(out_dir, live_dir)
    if matching_lines:
        summary.append(f"person_matching: built from deck_filters, {len(matching_lines)} lines below")
        details += matching_lines
    print("\nChanges compared to the live files:")
    if not summary:
        print("  none, the new files are identical to the live ones")
    for line in summary:
        print("  " + line)
    if details:
        print("\nDetails:")
        for line in details:
            print("  " + line)
